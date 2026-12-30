#!/usr/bin/env python3
"""Miko Shared Long-Term Memory (Compiled Wiki) subsystem.

Packages the complete shared-memory lifecycle inside Miko:
1. Persistent configuration (enabled flag, dynamic wiki root directory, auto-curate schedule)
   stored in SQLite `app_settings` + mirrored atomically to `memory_wiki_config.json` for fast CLI hooks.
2. Safe directory validation & Compiled Wiki scaffolding (`SCHEMA.md`, `index.md`, `log.md`, `inbox/`,
   `topics/`, `preferences/`, `decisions/`, `entities/`, `patterns/`, local git init).
3. Built-in CLI SessionStart hook management (`agy`, `agy-ark`, `codex`, `codex-ark`) pointing to
   `bin/miko-memory-hook.py` without disturbing any existing third-party hooks.
4. Incremental delta scanner (`scan_delta`) with credential & Feishu-ID redaction + watermark tracking.
5. Deterministic 5-check wiki linter (`lint_wiki`) enforcing frontmatter, index bijection, <=200 lines,
   secret hygiene, and privacy rules.
6. Manual & scheduled Curator dispatch integrated with Miko Orchestrator.
"""
import argparse
import datetime as dt
import json
import logging
import os
import pathlib
import re
import sqlite3
import subprocess
import sys
import tempfile
import threading
import time

_REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from miko.config import get_home_dir, get_state_dir, get_wiki_archive_dir, get_wiki_root

LOG = logging.getLogger("personal-agent.memory-wiki")

BASE_HOME = get_home_dir()
REAL_HOME = pathlib.Path.home()
DEFAULT_WIKI_ROOT = get_wiki_root()
DEFAULT_ARCHIVE_DIR = get_wiki_archive_dir()
LEGACY_WATERMARK_PATH = BASE_HOME / "Documents" / "miko-memory-ops" / "curator-watermark.json"

FORMAL_FOLDERS = ("topics", "preferences", "decisions", "entities", "patterns")
ALL_FOLDERS = (*FORMAL_FOLDERS, "inbox")
FOLDER_TO_TYPE = {
    "topics": "topic",
    "preferences": "preference",
    "decisions": "decision",
    "entities": "entity",
    "patterns": "pattern",
}

FORBIDDEN_ROOTS = {
    "/", "/bin", "/boot", "/dev", "/etc", "/lib", "/lib64", "/proc", "/root",
    "/run", "/sbin", "/sys", "/tmp", "/usr", "/var",
}

RAW_LARK_ID_RE = re.compile(r"\b(?:oc|ou|om|cli)_[A-Za-z0-9_-]{6,}\b")
BEARER_RE = re.compile(r"\bBearer\s+[A-Za-z0-9._~+/=-]{12,}", re.I)
SECRET_KEY_RE = re.compile(
    r"(?:-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----|"
    r"\bsk-[A-Za-z0-9_-]{20,}\b|\bghp_[A-Za-z0-9]{30,}\b|\bAKLT[A-Za-z0-9]{16,}\b)"
)
SIGNED_URL_RE = re.compile(
    r"(https?://[^\s)>\"']+?)\?[^\s)>\"']*(?:signature|sig|token|x-tos-signature|x-amz-signature|secret)[^\s)>\"']*",
    re.I,
)
MD_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)#\s]+(?:\.md))\)")

SCHEMA_TEMPLATE = """# Compiled Wiki Schema (v1)

Initialized by Miko Shared Memory on {today}.

## Directory Layout

- [index.md](index.md) — Compact L1 index loaded at session start (hard limit: 200 lines). Every formal page must be listed here once.
- [log.md](log.md) — Append-only chronological record of curation updates.
- [inbox/README.md](inbox/README.md) — Staging area for raw notes before curation (each note <= 50 lines).
- `entities/` — Formal pages with `type: entity` (people, organizations, tools, artifacts).
- `topics/` — Formal pages with `type: topic` (themes, areas of focus, concepts).
- `decisions/` — Formal pages with `type: decision` (recorded choices and rationale).
- `preferences/` — Formal pages with `type: preference` (working style and conventions).
- `patterns/` — Formal pages with `type: pattern` (repeatable methods and playbooks).

## Frontmatter Contract

Every formal page begins with YAML frontmatter containing:

- `title`: concise human-readable heading
- `type`: singular page type matching its parent folder
- `updated`: last curation date in `YYYY-MM-DD` format
- `summary`: single-line synthesis used to build L1 pointers
- `sources` (optional): list of source references or note identifiers

## Operating Rules

1. Sessions treat formal pages and `index.md` as read-only L1/L2 references.
2. New observations land in `inbox/` first as short atomic notes and are promoted during curation.
3. Never store secrets, credentials, private keys, signed URLs, or raw private IM identifiers in any wiki file.
4. Run the wiki linter after every curation pass to enforce frontmatter, index bijection, link integrity, secret hygiene, and privacy rules.
"""

INDEX_TEMPLATE = """# Personal Shared Memory Index

> Managed by Miko Shared Memory (Compiled Wiki). L1 index loaded automatically at session start (<= 200 lines).

## Topics

## Preferences

## Decisions

## Entities

## Patterns
"""

LOG_TEMPLATE = """# Wiki Curation Log

## [{today}] init | Initialized Compiled Wiki via Miko Shared Memory
"""

INBOX_README_TEMPLATE = """# Inbox (Staging Area)

Append short, sanitized notes (`<= 50` lines) named `YYYY-MM-DD-<engine>-<slug>.md`.
Never include secrets, tokens, signed URLs, or raw Feishu `oc_`/`ou_`/`om_`/`cli_` IDs.
Miko Curator periodically compiles notes into formal L2 pages and clears digested inbox notes.
"""


def sanitize_text(text: str, max_chars: int = 320) -> str:
    s = (text or "").replace("\r\n", "\n").replace("\r", "\n").strip()
    s = SIGNED_URL_RE.sub(r"\1?[redacted]", s)
    s = BEARER_RE.sub("Bearer [redacted]", s)
    s = SECRET_KEY_RE.sub("[redacted-secret]", s)
    s = RAW_LARK_ID_RE.sub("[redacted-id]", s)
    s = re.sub(r"\s+", " ", s)
    return s[:max_chars] + ("..." if len(s) > max_chars else "")


def sanitize_multiline(text: str) -> str:
    s = (text or "").replace("\r\n", "\n").replace("\r", "\n")
    s = SIGNED_URL_RE.sub(r"\1?[redacted]", s)
    s = BEARER_RE.sub("Bearer [redacted]", s)
    s = SECRET_KEY_RE.sub("[redacted-secret]", s)
    s = RAW_LARK_ID_RE.sub("[redacted-id]", s)
    return s


def validate_wiki_root(raw_path: str) -> pathlib.Path:
    s = (raw_path or "").strip()
    if not s:
        raise ValueError("记忆库目录路径不能为空")
    expanded = os.path.expanduser(s)
    p = pathlib.Path(expanded)
    if not p.is_absolute():
        raise ValueError("记忆库目录必须使用绝对路径（如 /data00/home/...）")
    resolved = p.resolve()
    rstr = str(resolved)
    if rstr in FORBIDDEN_ROOTS or any(rstr.startswith(bad + "/") for bad in ("/proc", "/sys", "/dev", "/etc", "/usr", "/bin", "/sbin")):
        raise ValueError(f"不允许使用系统目录作为记忆库路径：{rstr}")
    if resolved == REAL_HOME.resolve() or resolved == BASE_HOME.resolve():
        raise ValueError("请指定独立子目录，不要直接使用主目录根路径")
    return resolved


def init_wiki_dir(root: pathlib.Path) -> dict:
    """Safely scaffold standard Compiled Wiki directories and missing template files."""
    created = []
    root.mkdir(parents=True, exist_ok=True)
    for folder in ALL_FOLDERS:
        d = root / folder
        if not d.exists():
            d.mkdir(parents=True, exist_ok=True)
            created.append(f"{folder}/")

    today = dt.date.today().isoformat()
    templates = (
        ("SCHEMA.md", SCHEMA_TEMPLATE.format(today=today)),
        ("index.md", INDEX_TEMPLATE),
        ("log.md", LOG_TEMPLATE.format(today=today)),
        ("inbox/README.md", INBOX_README_TEMPLATE),
    )
    for rel, body in templates:
        fp = root / rel
        if not fp.exists():
            fp.write_text(body, encoding="utf-8")
            created.append(rel)

    if not (root / ".git").exists():
        try:
            subprocess.run(
                ["git", "init", "-q"],
                cwd=str(root),
                capture_output=True,
                timeout=8,
                check=False,
            )
            created.append(".git/")
        except Exception:
            pass

    return {"root": str(root), "created": created, "ready": (root / "index.md").is_file()}


def _parse_frontmatter(text: str) -> dict:
    lines = text.splitlines()
    if len(lines) < 3 or lines[0].strip() != "---":
        return {}
    meta = {}
    for ln in lines[1:40]:
        if ln.strip() == "---":
            return meta
        if ":" in ln and not ln.startswith((" ", "\t", "-")):
            k, v = ln.split(":", 1)
            meta[k.strip()] = v.strip().strip('"').strip("'")
    return {}


def lint_wiki(root: pathlib.Path) -> dict:
    """Deterministic 5-check linter for Compiled Wiki health & hygiene."""
    errors = []
    warnings = []
    checks = []

    if not root.is_dir():
        return {
            "ok": False,
            "root": str(root),
            "checks": [{"name": "directory", "ok": False, "detail": "目录不存在"}],
            "errors": [f"记忆库目录不存在：{root}"],
            "warnings": [],
            "stats": {"formalPages": 0, "inboxNotes": 0, "indexLines": 0},
        }

    # Check 1: index.md exists and <= 200 lines
    idx_path = root / "index.md"
    idx_text = idx_path.read_text(encoding="utf-8", errors="replace") if idx_path.is_file() else ""
    idx_lines = len(idx_text.splitlines()) if idx_text else 0
    c1_ok = idx_path.is_file() and idx_lines <= 200
    if not idx_path.is_file():
        errors.append("缺少 index.md 总目文件")
    elif idx_lines > 200:
        errors.append(f"index.md 超出 200 行上限（当前 {idx_lines} 行）")
    checks.append({"name": "L1 总目上限", "ok": c1_ok, "detail": f"{idx_lines}/200 行" if idx_path.is_file() else "缺失"})

    # Collect formal pages & inbox notes
    formal_rels = []
    for folder in FORMAL_FOLDERS:
        d = root / folder
        if d.is_dir():
            for fp in sorted(d.glob("*.md")):
                if fp.name.lower() == "readme.md" or fp.is_symlink():
                    continue
                formal_rels.append(f"{folder}/{fp.name}")

    inbox_notes = []
    inbox_dir = root / "inbox"
    if inbox_dir.is_dir():
        for fp in sorted(inbox_dir.glob("*.md")):
            if fp.name.lower() == "readme.md" or fp.is_symlink():
                continue
            inbox_notes.append(f"inbox/{fp.name}")

    # Check 2: Frontmatter contract
    fm_errors = []
    for rel in formal_rels:
        fp = root / rel
        folder = rel.split("/", 1)[0]
        expected_type = FOLDER_TO_TYPE.get(folder, "")
        txt = fp.read_text(encoding="utf-8", errors="replace")
        fm = _parse_frontmatter(txt)
        missing = [k for k in ("title", "type", "updated", "summary") if not fm.get(k)]
        if missing:
            fm_errors.append(f"{rel} 缺少 frontmatter 字段: {', '.join(missing)}")
        elif expected_type and fm.get("type") != expected_type:
            fm_errors.append(f"{rel} type={fm.get('type')} 与目录 {folder}/ 不匹配（期望 {expected_type}）")
    errors.extend(fm_errors)
    checks.append({"name": "Frontmatter 规范", "ok": len(fm_errors) == 0, "detail": f"{len(formal_rels)} 页校验通过" if not fm_errors else f"{len(fm_errors)} 处异常"})

    # Check 3: Index bijection & link integrity
    idx_links = []
    for m in MD_LINK_RE.finditer(idx_text):
        lnk = m.group(1).lstrip("./")
        if any(lnk.startswith(f + "/") for f in FORMAL_FOLDERS):
            idx_links.append(lnk)
    idx_link_set = set(idx_links)
    formal_set = set(formal_rels)
    bio_errors = []
    for missing_in_idx in sorted(formal_set - idx_link_set):
        bio_errors.append(f"正式页未登记到 index.md: {missing_in_idx}")
    for broken_in_idx in sorted(idx_link_set - formal_set):
        if not (root / broken_in_idx).is_file():
            bio_errors.append(f"index.md 存在断链: {broken_in_idx}")
    errors.extend(bio_errors)
    checks.append({"name": "总目双向一致", "ok": len(bio_errors) == 0, "detail": "1:1 匹配" if not bio_errors else f"{len(bio_errors)} 处不一致"})

    # Check 4 & 5: Secret hygiene & Privacy (raw Feishu IDs) across all markdown files
    secret_hits = []
    privacy_hits = []
    scan_files = [idx_path, root / "log.md"] + [root / r for r in formal_rels] + [root / r for r in inbox_notes]
    for fp in scan_files:
        if not fp.is_file():
            continue
        rel_disp = str(fp.relative_to(root))
        txt = fp.read_text(encoding="utf-8", errors="replace")
        if BEARER_RE.search(txt) or SECRET_KEY_RE.search(txt) or SIGNED_URL_RE.search(txt):
            secret_hits.append(f"{rel_disp} 疑似包含凭据/签名 URL")
        if RAW_LARK_ID_RE.search(txt):
            privacy_hits.append(f"{rel_disp} 疑似包含飞书原始私密 ID")
    errors.extend(secret_hits)
    errors.extend(privacy_hits)
    checks.append({"name": "密钥与签名脱敏", "ok": len(secret_hits) == 0, "detail": "安全通过" if not secret_hits else f"{len(secret_hits)} 处命中"})
    checks.append({"name": "隐私 ID 防护", "ok": len(privacy_hits) == 0, "detail": "安全通过" if not privacy_hits else f"{len(privacy_hits)} 处命中"})

    # Inbox line-limit soft warning
    for rel in inbox_notes:
        cnt = len((root / rel).read_text(encoding="utf-8", errors="replace").splitlines())
        if cnt > 60:
            warnings.append(f"{rel} 共 {cnt} 行（建议 ≤50 行）")

    return {
        "ok": len(errors) == 0,
        "root": str(root),
        "checks": checks,
        "errors": errors,
        "warnings": warnings,
        "stats": {
            "formalPages": len(formal_rels),
            "inboxNotes": len(inbox_notes),
            "indexLines": idx_lines,
        },
    }


def _parse_sqlite_dt(val) -> float:
    if val is None:
        return 0.0
    if isinstance(val, (int, float)):
        return float(val) / 1000.0 if val > 1e12 else float(val)
    s = str(val).strip()
    if not s:
        return 0.0
    try:
        if s.endswith("Z"):
            s = s[:-1] + "+00:00"
        d = dt.datetime.fromisoformat(s)
        if d.tzinfo is None:
            d = d.replace(tzinfo=dt.timezone.utc)
        return d.timestamp()
    except Exception:
        return 0.0


def _scan_codex_history(label: str, path: pathlib.Path, since_sec: float, limit: int = 25) -> list:
    if not path.is_file():
        return []
    items = []
    try:
        with path.open("r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    row = json.loads(line)
                except Exception:
                    continue
                ts = float(row.get("ts") or 0)
                if ts <= since_sec:
                    continue
                txt = str(row.get("text") or "").strip()
                if len(txt) < 8:
                    continue
                items.append({
                    "engine": label,
                    "ts": int(ts),
                    "sessionId": str(row.get("session_id") or "")[:12],
                    "prompt": sanitize_text(txt, 260),
                })
    except Exception:
        return []
    return items[-limit:]


def _scan_agy_db(label: str, db_path: pathlib.Path, since_sec: float, limit: int = 25) -> list:
    if not db_path.is_file():
        return []
    out = []
    try:
        con = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True, timeout=3.0)
        cur = con.execute(
            """
            SELECT conversation_id, title, preview, step_count, last_modified_time
            FROM conversation_summaries
            WHERE title != '' OR preview != ''
            ORDER BY last_modified_time DESC
            LIMIT 120
            """
        )
        for cid, title, preview, steps, lmt in cur.fetchall():
            ts = _parse_sqlite_dt(lmt)
            if ts <= since_sec:
                continue
            if "curator-prompt" in (title or "") or "Miko 共同记忆每日编纂" in (title or ""):
                continue
            out.append({
                "engine": label,
                "ts": int(ts),
                "conversationId": str(cid)[:12],
                "steps": int(steps or 0),
                "title": sanitize_text(title or "", 120),
                "preview": sanitize_text(preview or "", 280),
            })
            if len(out) >= limit:
                break
        con.close()
    except Exception:
        return []
    return out


class MemoryWikiManager:
    """Manages Miko Shared Long-Term Memory configuration, CLI hooks, linting, and curation."""

    def __init__(self, store, state_dir: pathlib.Path, app_dir: pathlib.Path):
        self.store = store
        self.state_dir = pathlib.Path(state_dir).resolve()
        self.data_dir = self.state_dir / "data"
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.app_dir = pathlib.Path(app_dir).resolve()
        self.hook_script = self.app_dir / "bin" / "miko-memory-hook.py"
        self.mirror_path = self.data_dir / "memory_wiki_config.json"
        self._lock = threading.RLock()
        self._curate_in_flight = False
        self._ensure_initialized_config()

    def _read_legacy_watermark(self) -> float:
        if LEGACY_WATERMARK_PATH.is_file():
            try:
                d = json.loads(LEGACY_WATERMARK_PATH.read_text(encoding="utf-8"))
                ts = float(d.get("watermarkEpochSec") or 0)
                if ts > 0:
                    return ts
            except Exception:
                pass
        return dt.datetime.now(dt.timezone.utc).timestamp() - 86400.0

    def _default_config(self) -> dict:
        return {
            "enabled": (DEFAULT_WIKI_ROOT / "index.md").is_file(),
            "root": str(DEFAULT_WIKI_ROOT),
            "archive_dir": str(DEFAULT_ARCHIVE_DIR),
            "auto_curate": True,
            "curate_hour": 5,
            "last_curate_date": "",
            "last_curate_at": "",
            "watermark_epoch_sec": self._read_legacy_watermark(),
        }

    def _write_mirror_unlocked(self, cfg: dict):
        payload = {
            "enabled": bool(cfg.get("enabled", True)),
            "root": str(cfg.get("root") or DEFAULT_WIKI_ROOT),
            "archive_dir": str(cfg.get("archive_dir") or DEFAULT_ARCHIVE_DIR),
            "auto_curate": bool(cfg.get("auto_curate", True)),
            "curate_hour": int(cfg.get("curate_hour", 5)),
            "watermark_epoch_sec": float(cfg.get("watermark_epoch_sec") or 0),
            "updated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        }
        fd, tmp = tempfile.mkstemp(prefix=".mwcfg.", dir=str(self.data_dir))
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                json.dump(payload, f, indent=2, ensure_ascii=False)
                f.write("\n")
            os.chmod(tmp, 0o600)
            os.replace(tmp, self.mirror_path)
        finally:
            if os.path.exists(tmp):
                os.unlink(tmp)

    def _ensure_initialized_config(self):
        with self._lock:
            saved = self.store.get_setting("memory_wiki_config")
            base = self._default_config()
            if isinstance(saved, dict):
                base.update({k: v for k, v in saved.items() if v is not None})
            else:
                self.store.set_setting("memory_wiki_config", base)
            try:
                self._write_mirror_unlocked(base)
            except Exception:
                LOG.warning("Failed to mirror memory_wiki_config.json", exc_info=True)

    def get_config(self) -> dict:
        with self._lock:
            saved = self.store.get_setting("memory_wiki_config")
            base = self._default_config()
            if isinstance(saved, dict):
                base.update({k: v for k, v in saved.items() if v is not None})
            return base

    def is_enabled(self) -> bool:
        return bool(self.get_config().get("enabled", False))

    def get_root(self) -> pathlib.Path:
        return pathlib.Path(str(self.get_config().get("root") or DEFAULT_WIKI_ROOT))

    def update_config(
        self,
        enabled=None,
        root=None,
        auto_curate=None,
        curate_hour=None,
        archive_dir=None,
        init_if_missing: bool = True,
        sync_hooks: bool = True,
    ) -> dict:
        with self._lock:
            cfg = self.get_config()
            init_result = None

            if root is not None:
                validated = validate_wiki_root(str(root))
                cfg["root"] = str(validated)
                if init_if_missing and not (validated / "index.md").is_file():
                    init_result = init_wiki_dir(validated)

            if enabled is not None:
                cfg["enabled"] = bool(enabled)
                if cfg["enabled"] and init_if_missing:
                    rp = pathlib.Path(cfg["root"])
                    if not (rp / "index.md").is_file():
                        init_result = init_wiki_dir(rp)

            if auto_curate is not None:
                cfg["auto_curate"] = bool(auto_curate)

            if curate_hour is not None:
                try:
                    h = int(curate_hour)
                except (TypeError, ValueError):
                    raise ValueError("自动编纂小时必须是 0-23 的整数")
                cfg["curate_hour"] = max(0, min(23, h))

            if archive_dir is not None:
                cfg["archive_dir"] = str(archive_dir).strip()

            self.store.set_setting("memory_wiki_config", cfg)
            self._write_mirror_unlocked(cfg)

            hook_sync_res = None
            if sync_hooks:
                hook_sync_res = self.sync_cli_hooks(enabled=cfg["enabled"])

            return {
                "config": cfg,
                "init": init_result,
                "hookSync": hook_sync_res,
            }

    def advance_watermark(self, target_epoch_sec=None, mark_curated: bool = True) -> dict:
        with self._lock:
            cfg = self.get_config()
            ts = float(target_epoch_sec) if target_epoch_sec is not None else dt.datetime.now(dt.timezone.utc).timestamp()
            cfg["watermark_epoch_sec"] = ts
            if mark_curated:
                now_local = dt.datetime.now()
                cfg["last_curate_date"] = now_local.date().isoformat()
                cfg["last_curate_at"] = now_local.strftime("%Y-%m-%d %H:%M")
            self.store.set_setting("memory_wiki_config", cfg)
            self._write_mirror_unlocked(cfg)
            return cfg

    def _cli_hook_targets(self) -> dict:
        return {
            "agy": {
                "engine": "agy",
                "path": REAL_HOME / ".gemini" / "config" / "hooks.json",
                "symlink_peer": False,
            },
            "agy-ark": {
                "engine": "agy",
                "path": BASE_HOME / ".local" / "share" / "agy-ark-home" / ".gemini" / "config" / "hooks.json",
                "symlink_peer": True,
            },
            "codex": {
                "engine": "codex",
                "path": REAL_HOME / ".codex" / "hooks.json",
                "symlink_peer": False,
            },
            "codex-ark": {
                "engine": "codex",
                "path": REAL_HOME / ".codex-ark" / "hooks.json",
                "symlink_peer": False,
            },
        }

    def _inspect_hook_file(self, engine: str, path: pathlib.Path) -> dict:
        if not path.exists():
            return {"ok": False, "managed": "none", "enabled": False}
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            return {"ok": False, "managed": "error", "enabled": False}

        if engine == "agy":
            sw = data.get("shared-wiki")
            if not isinstance(sw, dict):
                return {"ok": False, "managed": "none", "enabled": False}
            cmds = [str(item.get("command") or "") for item in (sw.get("SessionStart") or []) if isinstance(item, dict)]
            joined = " ".join(cmds)
            if "miko-memory-hook.py" in joined:
                managed = "miko"
            elif "session-start-hook.py" in joined:
                managed = "legacy"
            else:
                managed = "custom"
            return {"ok": bool(cmds), "managed": managed, "enabled": bool(sw.get("enabled", True))}

        # Codex hooks schema: {"hooks": {"SessionStart": [{"hooks": [{"command": ...}]}]}}
        ss = ((data.get("hooks") or {}).get("SessionStart")) or []
        cmds = []
        for entry in ss:
            if not isinstance(entry, dict):
                continue
            for h in (entry.get("hooks") or []):
                if isinstance(h, dict) and h.get("command"):
                    cmds.append(str(h["command"]))
        joined = " ".join(cmds)
        if "miko-memory-hook.py" in joined:
            return {"ok": True, "managed": "miko", "enabled": self.is_enabled()}
        if "session-start-hook.py" in joined:
            return {"ok": True, "managed": "legacy", "enabled": True}
        return {"ok": False, "managed": "none", "enabled": False}

    def get_hooks_detail(self) -> dict:
        out = {}
        for cli, spec in self._cli_hook_targets().items():
            out[cli] = self._inspect_hook_file(spec["engine"], spec["path"])
        return out

    def sync_cli_hooks(self, enabled=None) -> dict:
        """Safely mount/update Miko's built-in SessionStart hook across local CLI hook configs."""
        if enabled is None:
            enabled = self.is_enabled()
        if not self.hook_script.is_file():
            return {"ok": False, "error": f"找不到内置 Hook 脚本：{self.hook_script}"}

        results = {}
        targets = self._cli_hook_targets()
        for cli, spec in targets.items():
            path = spec["path"]
            engine = spec["engine"]
            if spec["symlink_peer"] and path.is_symlink():
                results[cli] = {"ok": True, "mode": "symlink"}
                continue
            if not path.parent.exists():
                results[cli] = {"ok": False, "skipped": "cli_not_installed"}
                continue

            cmd = f"python3 {self.hook_script} --engine {engine}"
            try:
                data = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
                if not isinstance(data, dict):
                    data = {}

                if engine == "agy":
                    data["shared-wiki"] = {
                        "SessionStart": [
                            {
                                "type": "command",
                                "command": cmd,
                                "timeout": 5,
                            }
                        ],
                        "enabled": bool(enabled),
                    }
                else:
                    hooks_obj = data.setdefault("hooks", {})
                    if not isinstance(hooks_obj, dict):
                        hooks_obj = {}
                        data["hooks"] = hooks_obj
                    ss = hooks_obj.get("SessionStart")
                    if not isinstance(ss, list):
                        ss = []
                    new_ss = []
                    for entry in ss:
                        if not isinstance(entry, dict):
                            new_ss.append(entry)
                            continue
                        inner = entry.get("hooks")
                        if isinstance(inner, list) and any(
                            isinstance(h, dict) and (
                                "miko-memory-hook.py" in str(h.get("command") or "")
                                or "session-start-hook.py" in str(h.get("command") or "")
                            )
                            for h in inner
                        ):
                            continue
                        new_ss.append(entry)
                    new_ss.append(
                        {
                            "hooks": [
                                {
                                    "type": "command",
                                    "command": cmd,
                                    "timeout": 5,
                                }
                            ]
                        }
                    )
                    hooks_obj["SessionStart"] = new_ss

                fd, tmp = tempfile.mkstemp(prefix=".hooks.", dir=str(path.parent))
                try:
                    with os.fdopen(fd, "w", encoding="utf-8") as f:
                        json.dump(data, f, indent=2, ensure_ascii=False)
                        f.write("\n")
                    os.chmod(tmp, 0o600)
                    os.replace(tmp, path)
                finally:
                    if os.path.exists(tmp):
                        os.unlink(tmp)
                results[cli] = {"ok": True, "managed": "miko", "enabled": bool(enabled)}
            except Exception as exc:
                LOG.warning("Failed to sync hook for %s: %s", cli, exc)
                results[cli] = {"ok": False, "error": str(exc)}

        return {"ok": True, "results": results}

    def add_inbox_note(self, title: str, content: str, engine: str = "miko") -> dict:
        root = self.get_root()
        if not root.is_dir():
            init_wiki_dir(root)
        inbox = root / "inbox"
        inbox.mkdir(parents=True, exist_ok=True)
        clean_title = sanitize_text(title or "quick-note", 80)
        slug = re.sub(r"[^a-zA-Z0-9\u4e00-\u9fff]+", "-", clean_title).strip("-").lower()[:36] or "note"
        today = dt.date.today().isoformat()
        fname = f"{today}-{engine}-{slug}.md"
        fp = inbox / fname
        if fp.exists():
            fname = f"{today}-{engine}-{slug}-{int(time.time()) % 10000}.md"
            fp = inbox / fname
        clean_body = sanitize_multiline(content).strip()
        lines = clean_body.splitlines()[:45]
        md = f"---\ntitle: {clean_title}\ndate: {today}\nsource: {engine}\n---\n\n# {clean_title}\n\n" + "\n".join(lines) + "\n"
        fp.write_text(md, encoding="utf-8")
        return {"ok": True, "rel": f"inbox/{fname}", "path": str(fp)}

    def scan_delta(self) -> dict:
        cfg = self.get_config()
        root = pathlib.Path(cfg["root"])
        archive_dir = pathlib.Path(cfg.get("archive_dir") or DEFAULT_ARCHIVE_DIR)
        since_sec = float(cfg.get("watermark_epoch_sec") or 0) or (dt.datetime.now(dt.timezone.utc).timestamp() - 86400.0)
        now_sec = dt.datetime.now(dt.timezone.utc).timestamp()

        inbox_notes = []
        inbox_dir = root / "inbox"
        if inbox_dir.is_dir():
            for p in sorted(inbox_dir.glob("*.md")):
                if p.name.lower() == "readme.md" or p.is_symlink():
                    continue
                content = p.read_text(encoding="utf-8", errors="ignore")
                inbox_notes.append({
                    "filename": p.name,
                    "path": str(p),
                    "lines": len(content.splitlines()),
                    "content": sanitize_multiline(content)[:4000],
                })

        meeting_archives = []
        if archive_dir.is_dir():
            for p in sorted(archive_dir.glob("*.md")):
                if p.is_symlink():
                    continue
                st = p.stat()
                if st.st_mtime > since_sec:
                    meeting_archives.append({
                        "filename": p.name,
                        "path": str(p),
                        "mtimeIso": dt.datetime.fromtimestamp(st.st_mtime, tz=dt.timezone.utc).isoformat(),
                        "preview": sanitize_text(p.read_text(encoding="utf-8", errors="ignore"), 600),
                    })

        engine_highlights = (
            _scan_codex_history("codex", BASE_HOME / ".codex/history.jsonl", since_sec)
            + _scan_codex_history("codex-ark", BASE_HOME / ".codex-ark/history.jsonl", since_sec)
            + _scan_agy_db("agy", BASE_HOME / ".gemini/antigravity-cli/conversation_summaries.db", since_sec)
            + _scan_agy_db(
                "agy-ark",
                BASE_HOME / ".local/share/agy-ark-home/.gemini/antigravity-cli/conversation_summaries.db",
                since_sec,
            )
        )
        engine_highlights.sort(key=lambda x: x.get("ts", 0))
        has_delta = bool(inbox_notes or meeting_archives or engine_highlights)
        return {
            "status": "has_delta" if has_delta else "empty",
            "wikiRoot": str(root),
            "sinceEpochSec": since_sec,
            "sinceIso": dt.datetime.fromtimestamp(since_sec, tz=dt.timezone.utc).isoformat(),
            "nextWatermarkEpochSec": now_sec,
            "counts": {
                "inboxNotes": len(inbox_notes),
                "meetingArchives": len(meeting_archives),
                "engineHighlights": len(engine_highlights),
            },
            "inboxNotes": inbox_notes,
            "meetingArchives": meeting_archives,
            "engineHighlights": engine_highlights,
        }

    def build_curate_prompt(self, delta: dict) -> str:
        root = delta["wikiRoot"]
        next_wm = delta["nextWatermarkEpochSec"]
        script = str(self.app_dir / "miko" / "memory_wiki.py")
        return (
            "你是 Miko 共同记忆（Compiled Wiki）单写者编纂员（Curator）。\n"
            f"当前记忆库根目录：`{root}`\n\n"
            "请严格按以下 4 步执行（只读外部轨迹，仅修改上述记忆库目录）：\n"
            f"1. **增量采集**：运行 `python3 {script} scan --root '{root}'` 查看增量内容（当前统计：inbox 便签 {delta['counts']['inboxNotes']} 条、会议纪要 {delta['counts']['meetingArchives']} 篇、引擎轨迹 {delta['counts']['engineHighlights']} 条）。\n"
            f"2. **提纯与高内聚编纂**：先阅读 `{root}/SCHEMA.md` 与 `index.md`。只沉淀高复用长期知识到 `preferences/`、`decisions/`、`topics/`、`entities/`、`patterns/`；合并进高内聚既有页面，避免碎片页；严禁写入密钥/Token/签名 URL 或飞书原始 ID（`oc_`/`ou_`/`om_`/`cli_`）。同步维护 `index.md`（≤200 行，1:1 双向一致）并在 `log.md` 追加一条 `## [YYYY-MM-DD] compile | <简述>`。消化完成的 `inbox/*.md` 删除（保留 `inbox/README.md`）。\n"
            f"3. **5 项确定性 Lint 校验**：运行 `python3 {script} lint --root '{root}'`，确保 `ok == true`；若报错逐项修复直至通过。\n"
            f"4. **本地 Git 提交并推进水位线**：若有改动则执行 `git -C '{root}' add -A && git -C '{root}' commit -m \"chore(wiki): miko curation $(date +%F)\"`（不 push），再执行 `python3 {script} advance --state-dir '{self.state_dir}' --to {next_wm}`。\n"
            "完成后用 3~5 行简明中文总结本次沉淀结果。"
        )

    def trigger_curate(self, orchestrator, force: bool = False) -> dict:
        if not self.is_enabled():
            return {"ok": False, "error": "共同记忆当前处于关闭状态，请先开启后再编纂"}
        with self._lock:
            if self._curate_in_flight:
                return {"ok": False, "error": "已有共同记忆编纂任务正在运行中"}
            self._curate_in_flight = True
        try:
            delta = self.scan_delta()
            if delta["status"] == "empty" and not force:
                return {"ok": True, "skipped": True, "reason": "暂无新增便签或轨迹增量，无需编纂", "counts": delta["counts"]}
            prompt = self.build_curate_prompt(delta)
            cfg = self.store.get_dot_dispatch_config()
            res = orchestrator.dispatch_task(
                prompt=prompt,
                title=f"[Miko 共同记忆] 编纂整理 ({dt.date.today().isoformat()})",
                cli_type=cfg.get("cli_type") or "agy",
                purpose="文档与纪要",
                project_prefix="MemoryWiki",
                cwd=delta["wikiRoot"],
                model_id=cfg.get("model_id"),
                thought_level=cfg.get("thought_level") or "high",
                create_todo=False,
                auto_start=True,
            )
            conv = res["conversation"]
            self.advance_watermark(target_epoch_sec=delta["nextWatermarkEpochSec"], mark_curated=True)
            return {
                "ok": True,
                "skipped": False,
                "convId": conv["id"],
                "title": conv["title"],
                "counts": delta["counts"],
            }
        finally:
            with self._lock:
                self._curate_in_flight = False

    def maybe_run_scheduled_curate(self, orchestrator):
        cfg = self.get_config()
        if not cfg.get("enabled") or not cfg.get("auto_curate"):
            return
        now_local = dt.datetime.now()
        today = now_local.date().isoformat()
        if cfg.get("last_curate_date") == today:
            return
        if now_local.hour != int(cfg.get("curate_hour", 5)):
            return
        try:
            res = self.trigger_curate(orchestrator, force=False)
            if res.get("ok"):
                LOG.info("Scheduled Miko memory curation result: %s", res)
        except Exception:
            LOG.warning("Scheduled Miko memory curation failed", exc_info=True)

    def read_focus_excerpt(self, max_chars: int = 620) -> str:
        if not self.is_enabled():
            return ""
        root = self.get_root()
        focus_file = root / "topics" / "current-focus.md"
        target = focus_file if focus_file.is_file() else (root / "index.md")
        if not target.is_file():
            return ""
        try:
            raw = target.read_text(encoding="utf-8", errors="replace").strip()
            lines = [ln.rstrip() for ln in raw.splitlines() if ln.strip() and not ln.strip().startswith("<!--")]
            compact = "\n".join(lines)[:max_chars]
            if len(raw) > max_chars:
                compact += "…"
            return compact
        except OSError:
            return ""

    def get_status(self) -> dict:
        cfg = self.get_config()
        root = pathlib.Path(cfg["root"])
        idx = root / "index.md"
        pages = []
        folder_counts = {f: 0 for f in ALL_FOLDERS}
        if root.is_dir():
            for folder in ALL_FOLDERS:
                d = root / folder
                if d.is_dir():
                    for f in sorted(d.glob("*.md")):
                        if f.name.lower() == "readme.md" or f.is_symlink():
                            continue
                        pages.append({"folder": folder, "name": f.name, "rel": f"{folder}/{f.name}"})
                        folder_counts[folder] = folder_counts.get(folder, 0) + 1
        index_md = idx.read_text(encoding="utf-8", errors="replace") if idx.is_file() else ""
        hooks_detail = self.get_hooks_detail()
        hooks_simple = {k: bool(v.get("ok")) for k, v in hooks_detail.items()}
        lint_summary = lint_wiki(root) if root.is_dir() else {"ok": False, "errors": ["目录不存在"], "warnings": [], "checks": [], "stats": {}}

        last_log = ""
        log_fp = root / "log.md"
        if log_fp.is_file():
            try:
                for ln in reversed(log_fp.read_text(encoding="utf-8", errors="replace").splitlines()):
                    if ln.startswith("## ["):
                        last_log = ln[3:].strip()
                        break
            except Exception:
                pass

        return {
            "enabled": bool(cfg.get("enabled", False)),
            "root": str(root),
            "folderName": root.name or str(root),
            "archiveDir": str(cfg.get("archive_dir") or DEFAULT_ARCHIVE_DIR),
            "autoCurate": bool(cfg.get("auto_curate", True)),
            "curateHour": int(cfg.get("curate_hour", 5)),
            "lastCurateDate": str(cfg.get("last_curate_date") or ""),
            "lastCurateAt": str(cfg.get("last_curate_at") or ""),
            "lastLogEntry": last_log,
            "ready": idx.is_file(),
            "hooks": hooks_simple,
            "hooksDetail": hooks_detail,
            "hookScript": str(self.hook_script),
            "stats": {
                "formalPages": sum(folder_counts[f] for f in FORMAL_FOLDERS),
                "inboxNotes": folder_counts.get("inbox", 0),
                "indexLines": len(index_md.splitlines()) if index_md else 0,
                "byFolder": folder_counts,
            },
            "lint": {
                "ok": lint_summary.get("ok", False),
                "errorCount": len(lint_summary.get("errors") or []),
                "warningCount": len(lint_summary.get("warnings") or []),
                "checks": lint_summary.get("checks") or [],
                "errors": lint_summary.get("errors") or [],
                "warnings": lint_summary.get("warnings") or [],
            },
            "indexMd": index_md,
            "pages": pages,
        }


def _cli_main() -> int:
    parser = argparse.ArgumentParser(description="Miko Shared Memory (Compiled Wiki) CLI helper")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_lint = sub.add_parser("lint")
    p_lint.add_argument("--root", default=str(DEFAULT_WIKI_ROOT))

    p_scan = sub.add_parser("scan")
    p_scan.add_argument("--root", default=str(DEFAULT_WIKI_ROOT))
    p_scan.add_argument("--state-dir", default=str(get_state_dir()))

    p_adv = sub.add_parser("advance")
    p_adv.add_argument("--state-dir", default=str(get_state_dir()))
    p_adv.add_argument("--to", type=float, default=None)

    args = parser.parse_args()
    if args.cmd == "lint":
        res = lint_wiki(pathlib.Path(args.root))
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0 if res["ok"] else 1

    from miko.store import Store
    sdir = pathlib.Path(args.state_dir).resolve()
    store = Store(sdir / "data" / "personal_agent.db", todo_md_path=sdir / "TODO.md")
    mgr = MemoryWikiManager(store, sdir, _REPO_ROOT)
    if args.cmd == "scan":
        if args.root:
            delta = mgr.scan_delta()
        else:
            delta = mgr.scan_delta()
        print(json.dumps(delta, indent=2, ensure_ascii=False))
        return 0
    if args.cmd == "advance":
        cfg = mgr.advance_watermark(target_epoch_sec=args.to, mark_curated=True)
        print(json.dumps({"ok": True, "watermarkEpochSec": cfg["watermark_epoch_sec"], "lastCurateAt": cfg.get("last_curate_at")}, ensure_ascii=False))
        return 0
    return 0


if __name__ == "__main__":
    raise SystemExit(_cli_main())
