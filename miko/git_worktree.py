"""Git Worktree lifecycle manager for Miko (Personal Agent Studio).

Provides:
- Configurable automatic Git Worktree creation when dispatching code-modification tasks
  (isolating concurrent agent edits on dedicated branches under VDB workspace root)
- Discovery & live status inspection of active worktrees across registered repositories
- Live `git diff` parser producing the exact structured file/hunk payload consumed by
  Miko's right-hand Review Diff Drawer (enabling line-level review comments on live changes)
- Safe one-click cleanup (never removes a main repository checkout)
- One-click Commit / Push / PR(MR) creation via `gh` / `glab` or compare URL fallback
"""
from concurrent.futures import ThreadPoolExecutor
import logging
import os
import pathlib
import re
import shutil
import subprocess
import threading
import time
import uuid

from miko.config import get_worktree_base_dir, get_worktree_branch_prefix
from miko.store import invalidate_git_meta_cache

LOG = logging.getLogger("personal-agent.worktree")

DEFAULT_WORKTREE_ROOT = get_worktree_base_dir()
DEFAULT_BRANCH_PREFIX = get_worktree_branch_prefix()
DEFAULT_AUTO_PURPOSES = ("开发实现", "问题排查")

_SLUG_RE = re.compile(r"[^a-z0-9]+")
_DIFF_HUNK_RE = re.compile(r"^@@\s+-(\d+)(?:,(\d+))?\s+\+(\d+)(?:,(\d+))?\s+@@")
_FORBIDDEN_WT_ROOTS = {
    "/", "/bin", "/boot", "/dev", "/etc", "/lib", "/lib64", "/proc", "/root",
    "/run", "/sbin", "/sys", "/tmp", "/usr", "/var",
}


def default_worktree_config():
    return {
        "auto_create": True,
        "base_dir": DEFAULT_WORKTREE_ROOT,
        "branch_prefix": DEFAULT_BRANCH_PREFIX,
        "purposes": list(DEFAULT_AUTO_PURPOSES),
    }


def _run_git(cwd, args, timeout=18):
    try:
        res = subprocess.run(
            ["git", *args],
            cwd=str(cwd),
            capture_output=True,
            text=True,
            timeout=timeout,
        )
        return res.returncode == 0, (res.stdout or ""), (res.stderr or "")
    except Exception as exc:
        return False, "", str(exc)


def _slugify(text, max_len=28):
    raw = (text or "").strip().lower()
    # Keep ASCII letters/digits for clean git branch names
    ascii_only = raw.encode("ascii", "ignore").decode("ascii")
    slug = _SLUG_RE.sub("-", ascii_only).strip("-")
    if not slug:
        slug = "task"
    return slug[:max_len].strip("-") or "task"


def _detect_git_repo(cwd_str):
    """Return dict {is_repo, toplevel, git_dir, common_dir, is_linked_worktree, branch, repo_name} or None."""
    p_str = (cwd_str or "").strip()
    if not p_str:
        return None
    p = pathlib.Path(p_str)
    if not p.exists():
        return None
    ok, out, _ = _run_git(
        p,
        ["rev-parse", "--show-toplevel", "--git-dir", "--git-common-dir", "--abbrev-ref", "HEAD"],
        timeout=6,
    )
    if not ok:
        return None
    lines = [ln.strip() for ln in out.splitlines() if ln.strip()]
    if len(lines) < 3:
        return None
    toplevel = str(pathlib.Path(lines[0]).resolve())
    git_dir = pathlib.Path(lines[1])
    if not git_dir.is_absolute():
        git_dir = (p / git_dir).resolve()
    else:
        git_dir = git_dir.resolve()
    common_dir = pathlib.Path(lines[2])
    if not common_dir.is_absolute():
        common_dir = (p / common_dir).resolve()
    else:
        common_dir = common_dir.resolve()
    branch = lines[3] if len(lines) >= 4 else ""
    if branch == "HEAD":
        ok_sha, sha_out, _ = _run_git(toplevel, ["rev-parse", "--short", "HEAD"], timeout=4)
        branch = sha_out.strip() if ok_sha else "HEAD"
    is_linked = git_dir != common_dir
    main_root = str(common_dir.parent) if common_dir.name == ".git" else toplevel
    repo_name = pathlib.Path(main_root).name
    return {
        "is_repo": True,
        "toplevel": toplevel,
        "main_root": main_root,
        "git_dir": str(git_dir),
        "common_dir": str(common_dir),
        "is_linked_worktree": is_linked,
        "branch": branch,
        "repo_name": repo_name,
    }


def _short_dir(path_str):
    p = (path_str or "").replace("\\", "/")
    parts = [x for x in p.split("/") if x]
    if len(parts) <= 1:
        return ""
    parent = parts[:-1]
    if len(parent) <= 3:
        return "/".join(parent)
    return "…/" + "/".join(parent[-2:])


def parse_unified_diff_to_review_files(diff_text, repo_root):
    """Parse `git diff` unified output into the exact `{files, totalAdded, totalRemoved}` schema
    used by Miko's right-hand Review Diff Drawer."""
    files = []
    total_added = 0
    total_removed = 0
    root_path = pathlib.Path(repo_root)

    cur_file = None
    cur_hunk = None

    def _flush_hunk():
        nonlocal cur_hunk
        if cur_file is not None and cur_hunk is not None and cur_hunk["ops"]:
            cur_file["hunks"].append(cur_hunk)
        cur_hunk = None

    def _flush_file():
        nonlocal cur_file, total_added, total_removed
        _flush_hunk()
        if cur_file is not None and cur_file["hunks"]:
            total_added += cur_file["added"]
            total_removed += cur_file["removed"]
            files.append(cur_file)
        cur_file = None

    for raw_line in (diff_text or "").splitlines():
        if raw_line.startswith("diff --git "):
            _flush_file()
            # Extract b/<path>
            rel_path = ""
            m = re.match(r"^diff --git a/(.+?) b/(.+)$", raw_line)
            if m:
                rel_path = m.group(2).strip()
            abs_path = str((root_path / rel_path).resolve()) if rel_path else str(root_path)
            name = pathlib.Path(rel_path).name if rel_path else "diff"
            cur_file = {
                "path": abs_path,
                "relPath": rel_path,
                "name": name,
                "dir": str(pathlib.Path(abs_path).parent),
                "shortDir": _short_dir(rel_path),
                "isNew": False,
                "isDeleted": False,
                "added": 0,
                "removed": 0,
                "hunks": [],
            }
            continue
        if cur_file is None:
            continue
        if raw_line.startswith("new file mode "):
            cur_file["isNew"] = True
            continue
        if raw_line.startswith("deleted file mode "):
            cur_file["isDeleted"] = True
            continue
        if raw_line.startswith("+++ b/"):
            rel_path = raw_line[6:].strip()
            abs_path = str((root_path / rel_path).resolve())
            cur_file["path"] = abs_path
            cur_file["relPath"] = rel_path
            cur_file["name"] = pathlib.Path(rel_path).name
            cur_file["dir"] = str(pathlib.Path(abs_path).parent)
            cur_file["shortDir"] = _short_dir(rel_path)
            continue
        if raw_line.startswith("--- ") or raw_line.startswith("+++ ") or raw_line.startswith("index ") or raw_line.startswith("Binary files "):
            continue
        m_hk = _DIFF_HUNK_RE.match(raw_line)
        if m_hk:
            _flush_hunk()
            new_start = int(m_hk.group(3) or "1")
            cur_hunk = {
                "lineHint": new_start,
                "targetText": "",
                "replText": "",
                "ops": [],
            }
            continue
        if cur_hunk is None:
            continue
        if raw_line.startswith("\\ No newline at end of file"):
            continue
        if raw_line.startswith("+"):
            txt = raw_line[1:]
            cur_hunk["ops"].append({"type": "add", "text": txt})
            cur_hunk["replText"] += (("\n" if cur_hunk["replText"] else "") + txt)
            cur_file["added"] += 1
        elif raw_line.startswith("-"):
            txt = raw_line[1:]
            cur_hunk["ops"].append({"type": "del", "text": txt})
            cur_hunk["targetText"] += (("\n" if cur_hunk["targetText"] else "") + txt)
            cur_file["removed"] += 1
        elif raw_line.startswith(" "):
            txt = raw_line[1:]
            cur_hunk["ops"].append({"type": "ctx", "text": txt})
            cur_hunk["targetText"] += (("\n" if cur_hunk["targetText"] else "") + txt)
            cur_hunk["replText"] += (("\n" if cur_hunk["replText"] else "") + txt)

    _flush_file()
    return {"files": files, "totalAdded": total_added, "totalRemoved": total_removed}


class WorktreeManager:
    def __init__(self, store, broadcast_fn=None):
        self.store = store
        self.broadcast = broadcast_fn or (lambda _ev: None)
        self._cache_lock = threading.Lock() if "threading" in globals() else None
        self._list_cache = None  # (ts, include_main, items)

    # ---------- Config ----------
    def get_config(self):
        saved = self.store.get_setting("worktree_config")
        cfg = default_worktree_config()
        if isinstance(saved, dict):
            if "auto_create" in saved:
                cfg["auto_create"] = bool(saved["auto_create"])
            if saved.get("base_dir"):
                cfg["base_dir"] = str(saved["base_dir"]).strip()
            if "branch_prefix" in saved and isinstance(saved["branch_prefix"], str):
                cfg["branch_prefix"] = saved["branch_prefix"].strip()
            if isinstance(saved.get("purposes"), list) and saved["purposes"]:
                cfg["purposes"] = [str(p).strip() for p in saved["purposes"] if str(p).strip()]
        return cfg

    def update_config(self, patch):
        cfg = self.get_config()
        if "auto_create" in patch:
            cfg["auto_create"] = bool(patch["auto_create"])
        if "base_dir" in patch:
            raw = str(patch["base_dir"] or "").strip()
            if raw:
                resolved = str(pathlib.Path(os.path.expanduser(raw)).resolve())
                if resolved in _FORBIDDEN_WT_ROOTS:
                    raise ValueError(f"不允许使用系统目录作为 Worktree 根目录：{resolved}")
                cfg["base_dir"] = resolved
        if "branch_prefix" in patch:
            pref = str(patch["branch_prefix"] or "").strip()
            if pref and not re.match(r"^[A-Za-z0-9._/-]+$", pref):
                raise ValueError("分支前缀仅允许字母、数字、点、横线、下划线和斜杠")
            cfg["branch_prefix"] = pref
        if "purposes" in patch and isinstance(patch["purposes"], list):
            clean = [str(p).strip() for p in patch["purposes"] if str(p).strip()]
            if clean:
                cfg["purposes"] = clean
        self.store.set_setting("worktree_config", cfg)
        self.broadcast({"type": "worktree_config_updated", "worktreeConfig": cfg})
        return cfg

    # ---------- Managed registry in app_settings ----------
    def _load_registry(self):
        data = self.store.get_setting("managed_worktrees")
        return data if isinstance(data, dict) else {}

    def _save_registry(self, reg):
        self.store.set_setting("managed_worktrees", reg)

    def _record_managed(self, wt_path, meta):
        reg = self._load_registry()
        reg[str(pathlib.Path(wt_path).resolve())] = meta
        self._save_registry(reg)

    def _forget_managed(self, wt_path):
        reg = self._load_registry()
        key = str(pathlib.Path(wt_path).resolve())
        if key in reg:
            reg.pop(key, None)
            self._save_registry(reg)

    # ---------- Creation ----------
    def should_auto_create(self, cwd, purpose, cli_type, explicit=None):
        """Determine whether dispatching into `cwd` should automatically spin up a linked worktree."""
        if explicit is False:
            return False
        if (cli_type or "").startswith("w:"):
            return False
        cfg = self.get_config()
        if explicit is None:
            if not cfg.get("auto_create", True):
                return False
            if purpose not in (cfg.get("purposes") or DEFAULT_AUTO_PURPOSES):
                return False
        info = _detect_git_repo(cwd)
        if not info:
            return False
        # Already inside a linked worktree -> reuse it rather than nesting
        if info["is_linked_worktree"]:
            return False
        return True

    def create_worktree(self, repo_cwd, title="", branch_name="", base_ref="", conv_id="", issue_key=""):
        info = _detect_git_repo(repo_cwd)
        if not info:
            raise ValueError(f"目录不是有效的 Git 仓库：{repo_cwd}")
        main_root = info["main_root"]
        repo_name = info["repo_name"]
        base_branch = (base_ref or "").strip() or info["branch"] or "HEAD"

        cfg = self.get_config()
        base_dir = pathlib.Path(cfg.get("base_dir") or DEFAULT_WORKTREE_ROOT)
        repo_wt_dir = base_dir / repo_name
        repo_wt_dir.mkdir(parents=True, exist_ok=True)

        short_id = uuid.uuid4().hex[:6]
        slug_src = f"{issue_key}-{title}" if issue_key else (title or "task")
        slug = _slugify(slug_src, max_len=28)

        prefix = cfg.get("branch_prefix") if cfg.get("branch_prefix") is not None else DEFAULT_BRANCH_PREFIX
        if branch_name:
            final_branch = branch_name.strip()
        else:
            sep_pref = prefix if (not prefix or prefix.endswith("/") or prefix.endswith("-") or prefix.endswith("_")) else f"{prefix}/"
            final_branch = f"{sep_pref}{slug}-{short_id}"

        dir_slug = f"{slug}-{short_id}"
        wt_path = repo_wt_dir / dir_slug
        if wt_path.exists():
            wt_path = repo_wt_dir / f"{dir_slug}-{int(time.time()) % 1000}"

        # Verify ref exists; fallback to HEAD
        ref_to_use = base_branch
        ok_ref, _, _ = _run_git(main_root, ["rev-parse", "--verify", ref_to_use], timeout=5)
        if not ok_ref:
            ref_to_use = "HEAD"

        ok, out, err = _run_git(
            main_root,
            ["worktree", "add", "-b", final_branch, str(wt_path), ref_to_use],
            timeout=30,
        )
        if not ok:
            # If branch already exists, append unique suffix and retry once
            if "already exists" in err.lower():
                final_branch = f"{final_branch}-{uuid.uuid4().hex[:4]}"
                ok, out, err = _run_git(
                    main_root,
                    ["worktree", "add", "-b", final_branch, str(wt_path), ref_to_use],
                    timeout=30,
                )
            if not ok:
                raise RuntimeError(f"创建 Git Worktree 失败：{(err or out).strip()[:300]}")

        invalidate_git_meta_cache(str(wt_path))
        meta = {
            "path": str(wt_path.resolve()),
            "repo_root": main_root,
            "repo_name": repo_name,
            "branch": final_branch,
            "base_branch": base_branch,
            "conv_id": conv_id or "",
            "issue_key": issue_key or "",
            "title": (title or "")[:80],
            "created_at": time.time(),
            "created_by_miko": True,
        }
        self._record_managed(wt_path, meta)
        self._invalidate_cache()
        LOG.info("Created git worktree %s (branch=%s, base=%s) for repo=%s", wt_path, final_branch, base_branch, repo_name)
        self.broadcast({"type": "worktrees_updated"})
        return meta

    def bind_conversation(self, wt_path, conv_id):
        if not wt_path or not conv_id:
            return
        reg = self._load_registry()
        key = str(pathlib.Path(wt_path).resolve())
        if key in reg:
            reg[key]["conv_id"] = conv_id
            self._save_registry(reg)

    # ---------- Listing & Live Status ----------
    @staticmethod
    def _fast_main_repo_root(cwd_str):
        """Pure-Python main repo root lookup (no subprocesses)."""
        p = pathlib.Path(cwd_str)
        if not p.is_dir():
            return ""
        cur = p
        for _ in range(5):
            dg = cur / ".git"
            if dg.is_dir():
                return str(cur.resolve())
            if dg.is_file():
                try:
                    raw = dg.read_text(encoding="utf-8", errors="replace").strip()
                    if "gitdir:" in raw:
                        gd_str = raw.split("gitdir:", 1)[1].strip()
                        gd = pathlib.Path(gd_str)
                        if not gd.is_absolute():
                            gd = (cur / gd).resolve()
                        if gd.parent.name == "worktrees" and gd.parent.parent.name == ".git":
                            return str(gd.parent.parent.parent.resolve())
                except OSError:
                    pass
                return ""
            if cur.parent == cur:
                break
            cur = cur.parent
        return ""

    def _discover_repo_roots(self):
        roots = set()
        seen_cwds = set()
        for proj in self.store.list_projects() or []:
            p = (proj.get("path") or "").strip()
            if p and p not in seen_cwds:
                seen_cwds.add(p)
                rr = self._fast_main_repo_root(p)
                if rr:
                    roots.add(rr)
        for conv in self.store.list_conversations(limit=120) or []:
            p = (conv.get("cwd") or "").strip()
            if p and p not in seen_cwds:
                seen_cwds.add(p)
                rr = self._fast_main_repo_root(p)
                if rr:
                    roots.add(rr)
        for meta in self._load_registry().values():
            rr = (meta.get("repo_root") or "").strip()
            if rr and pathlib.Path(rr).is_dir():
                roots.add(str(pathlib.Path(rr).resolve()))
        return sorted(roots)

    def _invalidate_cache(self):
        if self._cache_lock:
            with self._cache_lock:
                self._list_cache = None

    def _inspect_worktree_status(self, wt_path, base_branch="", remote_url=""):
        st = {
            "dirty_count": 0,
            "staged_count": 0,
            "untracked_count": 0,
            "ahead": 0,
            "behind": 0,
            "added": 0,
            "removed": 0,
            "remote_url": remote_url or "",
            "last_commit": "",
        }
        p = pathlib.Path(wt_path)
        if not p.is_dir():
            return st

        ok, por, _ = _run_git(p, ["status", "--porcelain"], timeout=5)
        if ok and por:
            for ln in por.splitlines():
                if len(ln) < 2:
                    continue
                if ln.startswith("??"):
                    st["untracked_count"] += 1
                    st["dirty_count"] += 1
                else:
                    if ln[0] != " ":
                        st["staged_count"] += 1
                    st["dirty_count"] += 1

        # Only run numstat diff if there are tracked modifications
        if st["dirty_count"] > st["untracked_count"]:
            ok_num, num_out, _ = _run_git(p, ["diff", "HEAD", "--numstat"], timeout=5)
            if ok_num and num_out:
                for ln in num_out.splitlines():
                    parts = ln.split("\t")
                    if len(parts) >= 2:
                        if parts[0].isdigit():
                            st["added"] += int(parts[0])
                        if parts[1].isdigit():
                            st["removed"] += int(parts[1])

        # Ahead/behind vs base_branch
        if base_branch and base_branch != "HEAD":
            ok_ab, ab_out, _ = _run_git(p, ["rev-list", "--left-right", "--count", f"{base_branch}...HEAD"], timeout=4)
            if ok_ab and ab_out.strip():
                parts = ab_out.strip().split()
                if len(parts) == 2:
                    st["behind"] = int(parts[0]) if parts[0].isdigit() else 0
                    st["ahead"] = int(parts[1]) if parts[1].isdigit() else 0

        return st

    def list_worktrees(self, include_main=False, limit=18, force=False):
        """List active linked Git worktrees across discovered repositories, enriched with
        linked Miko conversation status and live git stats.

        Fast even when a repo has hundreds of historical worktrees: prioritizes Miko-managed
        worktrees, conversation-linked worktrees, and most recently active worktrees, then
        inspects live git status concurrently with a 20s TTL cache.
        """
        now = time.time()
        if not force and self._cache_lock:
            with self._cache_lock:
                if self._list_cache and self._list_cache[1] == include_main and (now - self._list_cache[0]) < 20.0:
                    return self._list_cache[2]

        reg = self._load_registry()
        convs = self.store.list_conversations(limit=300) or []
        convs_by_cwd = {}
        convs_by_id = {}
        for c in convs:
            if c.get("is_main") or c.get("is_bg_job") or c.get("is_side_chat"):
                continue
            convs_by_id[c["id"]] = c
            cwd_str = (c.get("cwd") or "").strip()
            if cwd_str:
                try:
                    k = str(pathlib.Path(cwd_str).resolve())
                except Exception:
                    k = cwd_str
                prev = convs_by_cwd.get(k)
                if not prev or (c.get("status") == "running" and prev.get("status") != "running") or (
                    c.get("updated_at", 0) > prev.get("updated_at", 0)
                ):
                    convs_by_cwd[k] = c

        candidates = []
        seen_paths = set()
        repo_base_branches = {}
        repo_remotes = {}
        for repo_root in self._discover_repo_roots():
            ok, out, _ = _run_git(repo_root, ["worktree", "list", "--porcelain"], timeout=8)
            if not ok or not out:
                continue
            repo_name = pathlib.Path(repo_root).name
            ok_mb, mb_out, _ = _run_git(repo_root, ["rev-parse", "--abbrev-ref", "HEAD"], timeout=4)
            repo_base_branches[repo_root] = mb_out.strip() if ok_mb and mb_out.strip() != "HEAD" else "main"
            ok_rm, rm_out, _ = _run_git(repo_root, ["remote", "get-url", "origin"], timeout=4)
            repo_remotes[repo_root] = rm_out.strip() if ok_rm else ""

            blocks = [b.strip() for b in out.strip().split("\n\n") if b.strip()]
            for idx, blk in enumerate(blocks):
                wt_path = ""
                branch = ""
                head_sha = ""
                is_bare = False
                is_prunable = False
                for ln in blk.splitlines():
                    if ln.startswith("worktree "):
                        wt_path = ln[len("worktree "):].strip()
                    elif ln.startswith("branch "):
                        ref = ln[len("refs/heads/"):] if (ref := ln[len("branch "):].strip()).startswith("refs/heads/") else ref
                        branch = ref
                    elif ln.startswith("HEAD "):
                        head_sha = ln[len("HEAD "):].strip()[:7]
                    elif ln == "bare":
                        is_bare = True
                    elif ln.startswith("prunable"):
                        is_prunable = True
                if not wt_path or is_bare or is_prunable:
                    continue
                p_obj = pathlib.Path(wt_path)
                if not p_obj.is_dir():
                    continue
                try:
                    resolved = str(p_obj.resolve())
                except OSError:
                    resolved = wt_path
                if resolved in seen_paths:
                    continue
                seen_paths.add(resolved)
                is_main_wt = (idx == 0) or (resolved == repo_root)
                if is_main_wt and not include_main:
                    continue

                meta = reg.get(resolved) or {}
                linked_conv = convs_by_id.get(meta.get("conv_id") or "") or convs_by_cwd.get(resolved)
                is_miko = bool(meta.get("created_by_miko"))
                conv_status = linked_conv.get("status", "") if linked_conv else ""
                try:
                    mtime = os.path.getmtime(resolved)
                except OSError:
                    mtime = 0.0
                if conv_status in ("running", "needs_approval"):
                    tier = 0
                elif is_miko:
                    tier = 1
                elif linked_conv is not None:
                    tier = 2
                else:
                    tier = 3
                candidates.append({
                    "resolved": resolved,
                    "repo_root": repo_root,
                    "repo_name": repo_name,
                    "branch": branch or head_sha or "(detached)",
                    "head_sha": head_sha,
                    "is_main_wt": is_main_wt,
                    "meta": meta,
                    "linked_conv": linked_conv,
                    "conv_status": conv_status,
                    "tier": tier,
                    "sort_ts": max(
                        float(meta.get("created_at") or 0),
                        float(linked_conv.get("updated_at") or 0) if linked_conv else 0.0,
                        mtime,
                    ),
                })

        candidates.sort(key=lambda c: (c["tier"], -c["sort_ts"]))
        selected = candidates[: max(1, min(int(limit or 18), 40))]

        def _enrich(cand):
            resolved = cand["resolved"]
            meta = cand["meta"]
            linked_conv = cand["linked_conv"]
            base_branch = meta.get("base_branch") or repo_base_branches.get(cand["repo_root"]) or "main"
            git_st = self._inspect_worktree_status(
                resolved,
                base_branch=base_branch,
                remote_url=repo_remotes.get(cand["repo_root"]) or "",
            )
            return {
                "path": resolved,
                "repo_root": cand["repo_root"],
                "repo_name": cand["repo_name"],
                "branch": cand["branch"],
                "head_sha": cand["head_sha"],
                "base_branch": base_branch,
                "is_main": cand["is_main_wt"],
                "created_by_miko": bool(meta.get("created_by_miko")),
                "created_at": cand["sort_ts"],
                "issue_key": meta.get("issue_key") or "",
                "conv_id": linked_conv["id"] if linked_conv else "",
                "conv_title": linked_conv["title"] if linked_conv else (meta.get("title") or ""),
                "conv_status": cand["conv_status"],
                "conv_cli_type": linked_conv.get("cli_type", "") if linked_conv else "",
                **git_st,
            }

        items = []
        if selected:
            with ThreadPoolExecutor(max_workers=min(8, len(selected))) as pool:
                items = list(pool.map(_enrich, selected))

        items.sort(
            key=lambda x: (
                0 if x.get("conv_status") in ("running", "needs_approval") else 1,
                0 if x.get("created_by_miko") else 1,
                0 if x.get("dirty_count", 0) > 0 or x.get("ahead", 0) > 0 else 1,
                -(x.get("created_at") or 0),
            )
        )
        if self._cache_lock:
            with self._cache_lock:
                self._list_cache = (time.time(), include_main, items)
        return items

    # ---------- Live Diff for Review Drawer ----------
    def get_worktree_diff(self, cwd_str, base_ref=""):
        """Return live git diff of `cwd_str` (uncommitted working changes + untracked text files,
        or branch diff against base_ref if working tree is clean)."""
        info = _detect_git_repo(cwd_str)
        if not info:
            raise ValueError("当前目录不是 Git 仓库")
        toplevel = info["toplevel"]
        reg = self._load_registry()
        meta = reg.get(toplevel) or {}
        eff_base = (base_ref or "").strip() or meta.get("base_branch") or ""

        # 1. Working tree diff vs HEAD (includes staged + unstaged)
        ok_wt, wt_diff, _ = _run_git(toplevel, ["diff", "HEAD", "-U3", "--no-color"], timeout=15)
        diff_mode = "working_tree"
        diff_text = wt_diff if ok_wt else ""

        # Include untracked text files as synthetic new-file diffs (capped cleanly)
        ok_un, un_out, _ = _run_git(toplevel, ["ls-files", "--others", "--exclude-standard"], timeout=6)
        untracked_files = []
        if ok_un and un_out:
            for rel in [ln.strip() for ln in un_out.splitlines() if ln.strip()][:20]:
                fp = pathlib.Path(toplevel) / rel
                if not fp.is_file():
                    continue
                try:
                    size = fp.stat().st_size
                    if size > 180_000:
                        continue
                    raw = fp.read_bytes()
                    if b"\x00" in raw[:2048]:
                        continue
                    text = raw.decode("utf-8", errors="replace")
                    lines = text.splitlines()
                    untracked_files.append(
                        {
                            "path": str(fp.resolve()),
                            "relPath": rel,
                            "name": fp.name,
                            "dir": str(fp.parent),
                            "shortDir": _short_dir(rel),
                            "isNew": True,
                            "isDeleted": False,
                            "added": len(lines),
                            "removed": 0,
                            "hunks": [
                                {
                                    "lineHint": 1,
                                    "targetText": "",
                                    "replText": text,
                                    "ops": [{"type": "add", "text": ln} for ln in lines[:400]],
                                }
                            ],
                        }
                    )
                except OSError:
                    continue

        parsed = parse_unified_diff_to_review_files(diff_text, toplevel)
        for uf in untracked_files:
            parsed["files"].append(uf)
            parsed["totalAdded"] += uf["added"]

        # 2. If working tree is completely clean, fall back to branch diff vs base_ref
        if not parsed["files"] and eff_base and eff_base != info["branch"]:
            ok_br, br_diff, _ = _run_git(toplevel, ["diff", f"{eff_base}...HEAD", "-U3", "--no-color"], timeout=15)
            if ok_br and br_diff.strip():
                parsed = parse_unified_diff_to_review_files(br_diff, toplevel)
                diff_mode = f"branch:{eff_base}...HEAD"

        return {
            "repo_name": info["repo_name"],
            "branch": info["branch"],
            "base_branch": eff_base,
            "toplevel": toplevel,
            "is_worktree": info["is_linked_worktree"],
            "diff_mode": diff_mode,
            **parsed,
        }

    # ---------- Safe Cleanup ----------
    def remove_worktree(self, wt_path, force=False, delete_branch=True):
        p = pathlib.Path(wt_path).resolve()
        info = _detect_git_repo(str(p))
        if not info:
            # Prune stale registry entry if folder already gone
            self._forget_managed(str(p))
            return {"ok": True, "removed": str(p), "note": "目录已不存在，已清理记录"}
        if not info["is_linked_worktree"] or str(p) == info["main_root"]:
            raise ValueError("安全拦截：禁止删除主仓库目录，仅允许清理独立的 linked worktree")

        main_root = info["main_root"]
        branch = info["branch"]

        args = ["worktree", "remove"]
        if force:
            args.append("--force")
        args.append(str(p))
        ok, out, err = _run_git(main_root, args, timeout=20)
        if not ok:
            raise RuntimeError(f"清理 Worktree 失败：{(err or out).strip()[:300]}")

        _run_git(main_root, ["worktree", "prune"], timeout=8)
        branch_deleted = False
        branch_note = ""
        if delete_branch and branch and branch not in ("main", "master", "staging", "develop", "HEAD"):
            del_flag = "-D" if force else "-d"
            ok_b, _, err_b = _run_git(main_root, ["branch", del_flag, branch], timeout=8)
            if ok_b:
                branch_deleted = True
            else:
                branch_note = (err_b or "").strip()[:160]

        invalidate_git_meta_cache(str(p))
        self._forget_managed(str(p))
        self._invalidate_cache()
        self.broadcast({"type": "worktrees_updated"})
        return {
            "ok": True,
            "removed": str(p),
            "branch": branch,
            "branch_deleted": branch_deleted,
            "branch_note": branch_note,
        }

    # ---------- One-Click Commit / Push / PR(MR) ----------
    @staticmethod
    def _build_compare_url(remote_url, base_branch, head_branch):
        raw = (remote_url or "").strip()
        if not raw:
            return ""
        # Convert SSH git@host:org/repo.git -> https://host/org/repo
        m_ssh = re.match(r"^(?:ssh://)?git@([^:/]+)[:/](.+?)(?:\.git)?$", raw)
        if m_ssh:
            host, path = m_ssh.group(1), m_ssh.group(2)
            base_url = f"https://{host}/{path}"
        elif raw.startswith("http://") or raw.startswith("https://"):
            base_url = re.sub(r"\.git$", "", raw)
        else:
            return ""
        if "github.com" in base_url:
            return f"{base_url}/compare/{base_branch}...{head_branch}?expand=1"
        # GitLab / self-hosted Git MR creation link
        return f"{base_url}/-/merge_requests/new?merge_request[source_branch]={head_branch}&merge_request[target_branch]={base_branch}"

    def create_pr_or_mr(self, wt_path, title="", body="", target_branch="", commit_message="", auto_commit=True, push=True):
        info = _detect_git_repo(wt_path)
        if not info:
            raise ValueError("目录不是有效的 Git 仓库")
        toplevel = info["toplevel"]
        branch = info["branch"]
        if branch in ("main", "master", "staging", "HEAD"):
            raise ValueError(f"当前分支 `{branch}` 为保护/游离分支，请先切换到独立开发分支再提 PR/MR")

        reg = self._load_registry()
        meta = reg.get(toplevel) or {}
        eff_target = (target_branch or "").strip() or meta.get("base_branch") or "main"
        eff_title = (title or "").strip() or meta.get("title") or branch

        committed = False
        if auto_commit:
            ok_st, por, _ = _run_git(toplevel, ["status", "--porcelain"], timeout=6)
            if ok_st and por.strip():
                ok_add, _, err_add = _run_git(toplevel, ["add", "-A"], timeout=12)
                if not ok_add:
                    raise RuntimeError(f"git add 失败：{err_add[:200]}")
                msg = (commit_message or "").strip() or f"feat: {eff_title}"
                ok_cm, out_cm, err_cm = _run_git(toplevel, ["commit", "-m", msg], timeout=15)
                if not ok_cm:
                    raise RuntimeError(f"git commit 失败：{(err_cm or out_cm)[:240]}")
                committed = True

        ok_rem, rem_url, _ = _run_git(toplevel, ["remote", "get-url", "origin"], timeout=5)
        remote_url = rem_url.strip() if ok_rem else ""
        pushed = False
        push_note = ""
        if push and remote_url:
            ok_p, out_p, err_p = _run_git(toplevel, ["push", "-u", "origin", branch], timeout=35)
            if ok_p:
                pushed = True
            else:
                push_note = (err_p or out_p).strip()[:280]
                raise RuntimeError(f"git push 失败：{push_note}")

        pr_url = ""
        pr_tool = ""
        pr_note = ""

        # Try gh (GitHub) or glab (GitLab) automatically if installed and remote matches
        if pushed and "github.com" in remote_url and shutil.which("gh"):
            try:
                cmd = ["gh", "pr", "create", "--title", eff_title, "--body", body or f"Created from Miko worktree `{branch}`.", "--base", eff_target, "--head", branch]
                res = subprocess.run(cmd, cwd=toplevel, capture_output=True, text=True, timeout=30)
                if res.returncode == 0:
                    pr_tool = "gh"
                    for ln in (res.stdout or "").splitlines():
                        if ln.strip().startswith("http"):
                            pr_url = ln.strip()
                            break
                else:
                    pr_note = (res.stderr or res.stdout or "").strip()[:240]
            except Exception as exc:
                pr_note = str(exc)
        elif pushed and shutil.which("glab") and remote_url and "github.com" not in remote_url:
            try:
                cmd = ["glab", "mr", "create", "--title", eff_title, "--description", body or f"Created from Miko worktree `{branch}`.", "--target-branch", eff_target, "--source-branch", branch, "--yes"]
                res = subprocess.run(cmd, cwd=toplevel, capture_output=True, text=True, timeout=30)
                if res.returncode == 0:
                    pr_tool = "glab"
                    for ln in (res.stdout or "").splitlines():
                        if "http" in ln:
                            m_u = re.search(r"https?://\S+", ln)
                            if m_u:
                                pr_url = m_u.group(0)
                                break
                else:
                    pr_note = (res.stderr or res.stdout or "").strip()[:240]
            except Exception as exc:
                pr_note = str(exc)

        compare_url = self._build_compare_url(remote_url, eff_target, branch)
        if not pr_url:
            pr_url = compare_url

        if toplevel in reg:
            reg[toplevel]["pr_url"] = pr_url
            self._save_registry(reg)
        self._invalidate_cache()
        self.broadcast({"type": "worktrees_updated"})
        return {
            "ok": True,
            "branch": branch,
            "target_branch": eff_target,
            "committed": committed,
            "pushed": pushed,
            "pr_url": pr_url,
            "compare_url": compare_url,
            "pr_tool": pr_tool or ("compare_url" if compare_url else "local_only"),
            "note": pr_note or ("" if remote_url else "当前仓库未配置 origin 远程地址，仅完成本地提交"),
        }
