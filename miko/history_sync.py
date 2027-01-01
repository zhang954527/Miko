"""Two-way native CLI conversation history sync across local AI CLIs.

Storage locations:
  1. codex     -> ~/.codex/state_5.sqlite (threads) + ~/.codex/sessions/**/rollout-*.jsonl
  2. codex-ark -> ~/.codex-ark/state_5.sqlite (threads) + ~/.codex-ark/sessions/**/rollout-*.jsonl
  3. agy       -> ~/.gemini/antigravity-cli/conversation_summaries.db + brain/<id>/.system_generated/logs/transcript.jsonl
  4. agy-ark   -> ~/.local/share/agy-ark-home/.gemini/antigravity-cli/conversation_summaries.db
"""
import datetime
import json
import logging
import os
import pathlib
import re
import sqlite3
import time
import urllib.parse

from miko.config import get_default_code_dir, get_home_dir, get_project_aliases, is_home_or_generic_cwd

LOG = logging.getLogger("personal-agent.history_sync")
REAL_HOME = get_home_dir()

_USER_REQ_RE = re.compile(r"<USER_REQUEST>\s*([\s\S]*?)\s*</USER_REQUEST>", re.IGNORECASE)
_UPLOADED_IMG_RE = re.compile(r"^\s*-\s+(/[^\n\r]+?\.(?:png|jpe?g|webp|gif))(?=\s|$)", re.IGNORECASE | re.MULTILINE)
_MENTIONED_CTX_RE = re.compile(r"<mentioned_context>\s*([\s\S]*?)\s*</mentioned_context>", re.IGNORECASE)
_MENTIONED_FILE_RE = re.compile(r"^\s*-\s+\[file:\s*([^\]]+)\]\s+(.+?)\s*$", re.IGNORECASE | re.MULTILINE)
_STRIP_XML_TAGS_RE = re.compile(
    r"<(?:ADDITIONAL_METADATA|USER_SETTINGS_CHANGE|SYSTEM_MESSAGE|EPHEMERAL_MESSAGE|shared_compiled_wiki|environment_context|permissions|collaboration_mode|user_instructions|turn_aborted|dot_protocol|dot_world_state|mentioned_context)\b[^>]*>[\s\S]*?</(?:ADDITIONAL_METADATA|USER_SETTINGS_CHANGE|SYSTEM_MESSAGE|EPHEMERAL_MESSAGE|shared_compiled_wiki|environment_context|permissions|collaboration_mode|user_instructions|turn_aborted|dot_protocol|dot_world_state|mentioned_context)>",
    re.IGNORECASE,
)


def _extract_mentioned_files(raw):
    """Extract attached files from injected <mentioned_context> blocks in synced CLI transcripts."""
    if not raw:
        return []
    out = []
    seen = set()
    for block in _MENTIONED_CTX_RE.findall(str(raw)):
        for m in _MENTIONED_FILE_RE.finditer(block):
            label = m.group(1).strip()
            pth = m.group(2).strip()
            if not pth or pth in seen:
                continue
            seen.add(pth)
            try:
                sz = os.path.getsize(pth) if os.path.isfile(pth) else 0
            except OSError:
                sz = 0
            out.append({"type": "file", "name": label or pathlib.Path(pth).name, "path": pth, "size": sz})
    return out


def _extract_user_images(raw):
    """Extract existing uploaded image file paths mentioned in Antigravity USER_INPUT metadata."""
    if not raw:
        return []
    s = str(raw)
    seen = set()
    out = []
    for m in _UPLOADED_IMG_RE.finditer(s):
        p = m.group(1).strip()
        if p in seen:
            continue
        if os.path.isfile(p):
            seen.add(p)
            out.append(p)
    return out


def clean_user_message_text(raw):
    """Strip Antigravity/Codex/DOT injected XML metadata wrappers, keeping only the real user message."""
    if not raw:
        return ""
    s = str(raw).strip()
    m = _USER_REQ_RE.search(s)
    if m:
        s = m.group(1).strip()
    s = _STRIP_XML_TAGS_RE.sub("", s).strip()
    # Strip DOT per-turn wrapper header if present in native synced transcripts
    if "\n---\n用户消息：\n" in s:
        s = s.split("\n---\n用户消息：\n", 1)[1].strip()
    elif s.startswith("---\n用户消息：\n"):
        s = s[len("---\n用户消息：\n"):].strip()
    # Strip stray standalone system wrapper prefix
    s = re.sub(r"^The following is a <SYSTEM_MESSAGE>[\s\S]*$", "", s).strip()
    return s

CLI_HISTORY_PATHS = {
    "codex": {
        "db": REAL_HOME / ".codex/state_5.sqlite",
        "kind": "codex",
    },
    "codex-ark": {
        "db": REAL_HOME / ".codex-ark/state_5.sqlite",
        "kind": "codex",
    },
    "agy": {
        "db": REAL_HOME / ".gemini/antigravity-cli/conversation_summaries.db",
        "brain": REAL_HOME / ".gemini/antigravity-cli/brain",
        "kind": "agy",
    },
    "agy-ark": {
        "db": REAL_HOME / ".local/share/agy-ark-home/.gemini/antigravity-cli/conversation_summaries.db",
        "brain": REAL_HOME / ".local/share/agy-ark-home/.gemini/antigravity-cli/brain",
        "legacy_studio_db": REAL_HOME / ".local/share/agy-ark-web/data/studio.db",
        "kind": "agy",
    },
}


def _parse_ts(raw):
    if raw is None or raw == "":
        return 0.0
    if isinstance(raw, (int, float)):
        val = float(raw)
        if val > 1e12:
            val /= 1000.0
        return val
    s = str(raw).strip()
    try:
        return float(s)
    except ValueError:
        pass
    try:
        # e.g. '2026-12-26 10:15:53.793995834+00:00'
        s = s.replace(" ", "T")
        if "." in s:
            head, tail = s.split(".", 1)
            tz_idx = max(tail.find("+"), tail.find("-"), tail.find("Z"))
            if tz_idx > 0:
                frac = tail[:tz_idx][:6]
                tz = tail[tz_idx:]
                s = f"{head}.{frac}{tz}"
        s = s.replace("Z", "+00:00")
        return datetime.datetime.fromisoformat(s).timestamp()
    except Exception:
        return 0.0


def _first_workspace_path(workspace_uris_raw):
    if not workspace_uris_raw:
        return str(REAL_HOME)
    try:
        uris = json.loads(workspace_uris_raw)
        if isinstance(uris, list) and uris:
            u = str(uris[0])
            if u.startswith("file://"):
                return urllib.parse.unquote(urllib.parse.urlparse(u).path or str(REAL_HOME))
            return u
    except Exception:
        pass
    return str(REAL_HOME)


def _infer_prefix_from_cwd(cwd):
    if not cwd:
        return ""
    p = pathlib.Path(cwd)
    name = p.name
    home_name = REAL_HOME.name
    if not name or name in (home_name, "Code", "tmp", "workspace"):
        return ""
    mapping = get_project_aliases()
    return mapping.get(name, name[:18])


def _infer_purpose(title, cwd=""):
    t = (title or "").lower()
    c = (cwd or "").lower()
    if "botmux" in t or "/.botmux" in c or "botmux" in c:
        return "Botmux"
    if any(k in t for k in ("debug", "bug", "error", "fix", "排查", "失败", "超时", "报错", "异常", "stuck")):
        return "问题排查"
    if any(k in t for k in ("review", "mr", "pr", "diff", "评审", "审计")):
        return "代码评审"
    if any(k in t for k in ("调研", "研究", "论文", "paper", "research", "分析", "评估", "query")):
        return "调研分析"
    if any(k in t for k in ("文档", "整理", "纪要", "飞书", "doc", "readme", "wiki", "报告")):
        return "文档与纪要"
    if any(k in t for k in ("巡检", "监控", "watcher", "cron", "radar", "7x24")):
        return "自动化巡检"
    return "开发实现"


def _infer_project_name_from_cwd(cwd):
    """Derive a clean canonical Project name from a workspace/worktree path when native project_id is absent."""
    p = (cwd or "").strip().rstrip("/")
    if not p or is_home_or_generic_cwd(p):
        return ""
    low = p.lower()
    if ".botmux" in low or "/botmux" in low:
        return "Botmux"
    if "persona" in low and "personal-agent-studio" not in low:
        return "Persona"
    # Worktree path: .../.gemini/antigravity*/worktrees/<repo>/<branch>
    m_wt = re.search(r"/worktrees/([^/]+)/", p)
    if m_wt:
        return m_wt.group(1)
    # Regular folder under ~/Code/<repo>
    m_code = re.search(r"/Code/([^/]+)", p)
    if m_code:
        return m_code.group(1)
    return pathlib.Path(p).name


def _canonical_project_cwd(project_name, sample_cwd=""):
    """Pick the cleanest main repository root directory for a native project."""
    code_root = get_default_code_dir()
    if project_name:
        cand = code_root / project_name
        if cand.is_dir():
            return str(cand)
    low = (project_name or "").lower()
    if low == "botmux":
        bw = REAL_HOME / ".botmux/workspace"
        if bw.is_dir():
            return str(bw)
    if low in ("cli project", "persona"):
        return str(REAL_HOME)
    if sample_cwd:
        # Resolve worktree back to main repo if it exists under ~/Code
        m_wt = re.search(r"/worktrees/([^/]+)", sample_cwd)
        if m_wt and (code_root / m_wt.group(1)).is_dir():
            return str(code_root / m_wt.group(1))
        if pathlib.Path(sample_cwd).is_dir():
            return sample_cwd
    return str(REAL_HOME)


def _load_agy_project_catalog(conn):
    """Build {project_id: {name, cwd}} and {conversation_id: project_name} from Antigravity SQLite."""
    tables = {r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()}
    cols = {r[1] for r in conn.execute("PRAGMA table_info(conversation_summaries)").fetchall()}
    has_pid = "project_id" in cols
    has_fts = "conversations_fts" in tables
    pid_to_name = {}
    pid_to_cwd = {}
    conv_to_pname = {}

    if has_pid and has_fts:
        try:
            rows = conn.execute(
                """
                SELECT cs.project_id, f.project, cs.workspace_uris
                FROM conversation_summaries cs
                LEFT JOIN conversations_fts f
                  ON f.conversation_id = cs.conversation_id AND f.chunk_index = -1
                WHERE cs.project_id IS NOT NULL AND cs.project_id != '' AND cs.project_id != 'outside-of-project'
                """
            ).fetchall()
            for r in rows:
                pid = (r[0] or "").strip()
                pname = (r[1] or "").strip()
                wuri = r[2] or ""
                if pid and pname and pid not in pid_to_name:
                    pid_to_name[pid] = pname
                if pid and wuri and pid not in pid_to_cwd:
                    w = _first_workspace_path(wuri)
                    if w and w != str(REAL_HOME):
                        pid_to_cwd[pid] = w
        except Exception as exc:
            LOG.warning("Failed reading Antigravity project catalog: %s", exc)

    if has_fts:
        try:
            for r in conn.execute(
                "SELECT conversation_id, project FROM conversations_fts WHERE chunk_index = -1 AND project IS NOT NULL AND project != ''"
            ).fetchall():
                conv_to_pname[r[0]] = (r[1] or "").strip()
        except Exception:
            pass

    if "default-cli-project" in pid_to_name or has_pid:
        pid_to_name.setdefault("default-cli-project", "CLI Project")

    catalog = {}
    for pid, pname in pid_to_name.items():
        catalog[pid] = {
            "id": pid,
            "name": pname,
            "cwd": _canonical_project_cwd(pname, pid_to_cwd.get(pid, "")),
        }
    return catalog, conv_to_pname


def list_native_projects():
    """Discover all native Projects defined in Antigravity and Codex local SQLite databases."""
    found = {}  # lower(name) -> dict

    def _add(name, path_str, source):
        nm = (name or "").strip()
        if not nm or nm.lower() in ("outside-of-project", "no project", "无项目"):
            return
        key = nm.lower()
        if key not in found:
            found[key] = {"name": nm, "path": _canonical_project_cwd(nm, path_str), "source": source}

    for cli_type in ("agy", "agy-ark"):
        cfg = CLI_HISTORY_PATHS.get(cli_type)
        if not cfg or not cfg["db"].is_file():
            continue
        try:
            conn = sqlite3.connect(f"file:{cfg['db']}?mode=ro", uri=True)
            catalog, _ = _load_agy_project_catalog(conn)
            conn.close()
            for info in catalog.values():
                _add(info["name"], info["cwd"], cli_type)
        except Exception as exc:
            LOG.warning("Failed listing %s projects: %s", cli_type, exc)

    for cli_type in ("codex", "codex-ark"):
        cfg = CLI_HISTORY_PATHS.get(cli_type)
        if not cfg or not cfg["db"].is_file():
            continue
        try:
            conn = sqlite3.connect(f"file:{cfg['db']}?mode=ro", uri=True)
            conn.row_factory = sqlite3.Row
            tables = {r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()}
            if "projects" in tables:
                roots_by_pid = {}
                if "project_roots" in tables:
                    for rr in conn.execute("SELECT project_id, path FROM project_roots ORDER BY position ASC").fetchall():
                        roots_by_pid.setdefault(rr["project_id"], rr["path"])
                for pr in conn.execute("SELECT id, name FROM projects ORDER BY position ASC").fetchall():
                    _add(pr["name"], roots_by_pid.get(pr["id"], ""), cli_type)
            conn.close()
        except Exception as exc:
            LOG.warning("Failed listing %s projects: %s", cli_type, exc)

    # Also ensure the current Miko repo directory is surfaced cleanly if present
    app_dir = pathlib.Path(__file__).resolve().parent.parent
    if app_dir.is_dir():
        _add(app_dir.name, str(app_dir), "local")

    return list(found.values())


def list_native_threads(cli_type, limit=30):
    cfg = CLI_HISTORY_PATHS.get(cli_type)
    if not cfg:
        return []
    db_path = cfg["db"]
    out = []

    if cfg["kind"] == "codex" and db_path.is_file():
        try:
            conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
            conn.row_factory = sqlite3.Row
            tcols = {r[1] for r in conn.execute("PRAGMA table_info(threads)").fetchall()}
            tables = {r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()}
            has_recency = "recency_at" in tcols
            has_pid = "project_id" in tcols
            has_name = "name" in tcols
            has_preview = "preview" in tcols
            ts_expr = "CASE WHEN recency_at > 0 THEN recency_at ELSE updated_at END" if has_recency else "updated_at"
            pid_select = ", project_id" if has_pid else ", '' AS project_id"
            name_select = ", name" if has_name else ", '' AS name"
            preview_select = ", preview" if has_preview else ", '' AS preview"
            where_parts = ["archived = 0"]
            if "source" in tcols:
                where_parts.append("(source IS NULL OR (source NOT LIKE '%subagent%' AND source NOT LIKE '{%'))")
            if "agent_role" in tcols:
                where_parts.append("(agent_role IS NULL OR agent_role = '')")
            if "attached_thread_parent_id" in tcols:
                where_parts.append("(attached_thread_parent_id IS NULL OR attached_thread_parent_id = '')")
            where_sql = " AND ".join(where_parts)
            proj_map = {}
            if "projects" in tables:
                for pr in conn.execute("SELECT id, name FROM projects").fetchall():
                    proj_map[pr["id"]] = (pr["name"] or "").strip()
            rows = conn.execute(
                f"""
                SELECT id, rollout_path, title, first_user_message, cwd, model, reasoning_effort,
                       {ts_expr} AS effective_ts, created_at, is_pinned{pid_select}{name_select}{preview_select}
                FROM threads
                WHERE {where_sql}
                ORDER BY effective_ts DESC
                LIMIT ?
                """,
                (limit,),
            ).fetchall()
            conn.close()
            for r in rows:
                cand_name = (r["name"] or "").strip()
                cand_title = (r["title"] or "").strip()
                cand_preview = (r["preview"] or "").strip()
                cand_first = (r["first_user_message"] or "").strip()
                if cand_name.lower() == "guardian review" or cand_title.lower() == "guardian review":
                    continue
                picked = ""
                for c in (cand_name, cand_preview, cand_title, cand_first):
                    if not c:
                        continue
                    ln = c.splitlines()[0].strip()
                    if (
                        ln.startswith("# Response annotations")
                        or ln.startswith("# Files mentioned")
                        or ln.startswith("# AGENTS.md")
                        or ln.startswith("<environment_context>")
                        or ln.startswith("<INSTRUCTIONS>")
                        or ln.startswith("TRANSCRIPT DELTA")
                    ):
                        continue
                    picked = ln
                    break
                title = (picked or "Codex Session")[:80]
                cwd = r["cwd"] or str(REAL_HOME)
                eff_ts = _parse_ts(r["effective_ts"])
                native_pname = proj_map.get(r["project_id"] or "") or _infer_project_name_from_cwd(cwd)
                out.append(
                    {
                        "cli_type": cli_type,
                        "external_session_id": r["id"],
                        "title": title,
                        "cwd": cwd,
                        "project_name": native_pname,
                        "project_prefix": "",
                        "purpose": _infer_purpose(title, cwd),
                        "model_id": r["model"] or "",
                        "thought_level": r["reasoning_effort"] or "high",
                        "updated_at": eff_ts,
                        "created_at": _parse_ts(r["created_at"]) or eff_ts,
                        "status": "done",
                        "rollout_path": r["rollout_path"] or "",
                    }
                )
        except Exception as exc:
            LOG.warning("Failed listing %s threads: %s", cli_type, exc)

    elif cfg["kind"] == "agy" and db_path.is_file():
        try:
            conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
            conn.row_factory = sqlite3.Row
            cols = {r[1] for r in conn.execute("PRAGMA table_info(conversation_summaries)").fetchall()}
            catalog, conv_to_pname = _load_agy_project_catalog(conn)
            where = "WHERE non_top_level = 0" if "non_top_level" in cols else ""
            pid_select = ", project_id" if "project_id" in cols else ", '' AS project_id"
            rows = conn.execute(
                f"""
                SELECT conversation_id, title, preview, last_modified_time, workspace_uris, status{pid_select}
                FROM conversation_summaries
                {where}
                ORDER BY last_modified_time DESC
                LIMIT ?
                """,
                (limit,),
            ).fetchall()
            conn.close()
            for r in rows:
                cid = r["conversation_id"]
                title = (r["title"] or r["preview"] or "Antigravity Session").strip().splitlines()[0][:80]
                cwd = _first_workspace_path(r["workspace_uris"])
                st = "running" if "RUNNING" in str(r["status"] or "").upper() else "done"
                ts = _parse_ts(r["last_modified_time"])
                pid = (r["project_id"] or "").strip()
                if pid == "outside-of-project":
                    native_pname = ""
                else:
                    native_pname = conv_to_pname.get(cid) or (catalog.get(pid) or {}).get("name") or _infer_project_name_from_cwd(cwd)
                out.append(
                    {
                        "cli_type": cli_type,
                        "external_session_id": cid,
                        "title": title,
                        "cwd": cwd,
                        "project_name": native_pname,
                        "project_prefix": "",
                        "purpose": _infer_purpose(title, cwd),
                        "model_id": "gemini-4-neon",
                        "thought_level": "high",
                        "updated_at": ts,
                        "created_at": ts,
                        "status": st,
                    }
                )
        except Exception as exc:
            LOG.warning("Failed listing %s summaries: %s", cli_type, exc)

    return out


def sync_native_projects_and_backfill(store):
    """Register native Antigravity/Codex projects and backfill `project_name` on existing synced conversations."""
    for p in list_native_projects():
        try:
            store.ensure_named_project(p["name"], p["path"])
        except Exception:
            pass

    # Build external_session_id -> native project_name maps for fast backfill
    agy_map = {}
    for cli_type in ("agy", "agy-ark"):
        cfg = CLI_HISTORY_PATHS.get(cli_type)
        if not cfg or not cfg["db"].is_file():
            continue
        try:
            conn = sqlite3.connect(f"file:{cfg['db']}?mode=ro", uri=True)
            conn.row_factory = sqlite3.Row
            cols = {r[1] for r in conn.execute("PRAGMA table_info(conversation_summaries)").fetchall()}
            catalog, conv_to_pname = _load_agy_project_catalog(conn)
            pid_select = ", project_id" if "project_id" in cols else ", '' AS project_id"
            for r in conn.execute(f"SELECT conversation_id, workspace_uris{pid_select} FROM conversation_summaries").fetchall():
                cid = r["conversation_id"]
                pid = (r["project_id"] or "").strip()
                if pid == "outside-of-project":
                    pname = ""
                else:
                    pname = conv_to_pname.get(cid) or (catalog.get(pid) or {}).get("name") or _infer_project_name_from_cwd(_first_workspace_path(r["workspace_uris"]))
                agy_map[(cli_type, cid)] = pname
            conn.close()
        except Exception:
            pass

    codex_map = {}
    for cli_type in ("codex", "codex-ark"):
        cfg = CLI_HISTORY_PATHS.get(cli_type)
        if not cfg or not cfg["db"].is_file():
            continue
        try:
            conn = sqlite3.connect(f"file:{cfg['db']}?mode=ro", uri=True)
            conn.row_factory = sqlite3.Row
            tables = {r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()}
            tcols = {r[1] for r in conn.execute("PRAGMA table_info(threads)").fetchall()}
            proj_map = {}
            if "projects" in tables:
                for pr in conn.execute("SELECT id, name FROM projects").fetchall():
                    proj_map[pr["id"]] = (pr["name"] or "").strip()
            pid_sel = ", project_id" if "project_id" in tcols else ", '' AS project_id"
            for r in conn.execute(f"SELECT id, cwd{pid_sel} FROM threads").fetchall():
                pname = proj_map.get(r["project_id"] or "") or _infer_project_name_from_cwd(r["cwd"] or "")
                codex_map[(cli_type, r["id"])] = pname
            conn.close()
        except Exception:
            pass

    updated = 0
    for c in store.list_conversations(limit=2000):
        if c.get("is_main") or c.get("project_name"):
            continue
        ext_id = c.get("external_session_id") or ""
        cli_t = c.get("cli_type") or ""
        pname = ""
        if ext_id:
            if cli_t in ("agy", "agy-ark"):
                pname = agy_map.get((cli_t, ext_id), "")
            elif cli_t in ("codex", "codex-ark"):
                pname = codex_map.get((cli_t, ext_id), "")
        if not pname and not (cli_t in ("agy", "agy-ark") and (cli_t, ext_id) in agy_map):
            pname = _infer_project_name_from_cwd(c.get("cwd") or "")
        if pname:
            store.update_conversation(c["id"], project_name=pname)
            updated += 1
    return updated


def sync_native_histories_to_store(store, limit_per_cli=25):
    """Import/update recent native CLI sessions into Studio SQLite (deduped by cli_type + external_session_id)."""
    for p in list_native_projects():
        try:
            store.ensure_named_project(p["name"], p["path"])
        except Exception:
            pass
    ignored_sids = set(store.get_setting("internal_ignored_sids", []) or [])
    counts = {}
    for cli_type in ("agy", "agy-ark", "codex", "codex-ark"):
        items = list_native_threads(cli_type, limit=limit_per_cli)
        synced = 0
        for it in items:
            if it.get("external_session_id") in ignored_sids:
                continue
            if store.upsert_native_conversation(it):
                synced += 1
        counts[cli_type] = {"scanned": len(items), "synced": synced}
    return counts


def _extract_text_from_content(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for item in content:
            if isinstance(item, str):
                parts.append(item)
            elif isinstance(item, dict):
                t = item.get("text") or item.get("input_text") or item.get("output_text") or ""
                if t:
                    parts.append(str(t))
        return "\n".join(parts)
    if isinstance(content, dict):
        return str(content.get("text") or "")
    return ""


def _resolve_native_transcript_file(cli_type, external_session_id):
    """Return the active native transcript/rollout Path for a synced session, or None."""
    if not external_session_id:
        return None
    cfg = CLI_HISTORY_PATHS.get(cli_type)
    if not cfg:
        return None

    if cfg["kind"] == "codex":
        db_path = cfg["db"]
        if not db_path.is_file():
            return None
        try:
            conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
            row = conn.execute("SELECT rollout_path FROM threads WHERE id = ?", (external_session_id,)).fetchone()
            conn.close()
            if row and row[0]:
                p = pathlib.Path(row[0])
                if p.is_file():
                    return p
        except Exception:
            return None
        return None

    if cfg["kind"] == "agy":
        brain = cfg.get("brain")
        if not brain:
            return None
        log_dir = brain / external_session_id / ".system_generated/logs"
        full_path = log_dir / "transcript_full.jsonl"
        compact_path = log_dir / "transcript.jsonl"
        try:
            if full_path.is_file() and full_path.stat().st_size <= 8 * 1024 * 1024:
                return full_path
        except OSError:
            pass
        if compact_path.is_file():
            return compact_path
    return None


def get_native_transcript_sig(cli_type, external_session_id):
    """Fast stat-only signature (mtime_ns, size) of the native transcript file for live change detection."""
    p = _resolve_native_transcript_file(cli_type, external_session_id)
    if not p:
        return None
    try:
        st = p.stat()
        return (st.st_mtime_ns, st.st_size)
    except OSError:
        return None


def _read_agy_last_step_status(transcript_path):
    """Read the last JSONL record's status from an agy transcript in O(1) without reading the whole file."""
    try:
        size = transcript_path.stat().st_size
        if size <= 0:
            return ""
        with open(transcript_path, "rb") as f:
            if size > 8192:
                f.seek(size - 8192)
            tail = f.read().decode("utf-8", errors="replace")
        for line in reversed(tail.splitlines()):
            line = line.strip()
            if not line or not line.startswith("{"):
                continue
            try:
                obj = json.loads(line)
                return str(obj.get("status") or "").upper()
            except ValueError:
                continue
    except OSError:
        pass
    return ""


_BG_TASK_START_RE = re.compile(r"Tool is running as a background task with task id:\s*([^\s]+)")
_BG_TASK_DONE_RE = re.compile(r"Task:\s*([^\s]+)\s+Status:\s*(DONE|COMPLETED|FAILED|ERROR|KILLED|CANCELED|CANCELLED)", re.IGNORECASE)
_BG_TASK_NOTIF_RE = re.compile(r"background task[^\n]*?([0-9a-f-]{12,}/task-\d+)[^\n]*?(?:completed|finished|exited|failed|killed|canceled|cancelled)", re.IGNORECASE)


def _has_active_agy_background_task(transcript_path, max_age_sec=900.0):
    """Detect whether an agy transcript still has an open background `run_command` task
    waiting for reactive wakeup (so Studio keeps showing it as running instead of prematurely idle).
    """
    try:
        st = transcript_path.stat()
        if st.st_size <= 0 or (time.time() - st.st_mtime) > max_age_sec:
            return False
        with open(transcript_path, "rb") as f:
            if st.st_size > 49152:
                f.seek(st.st_size - 49152)
            tail = f.read().decode("utf-8", errors="replace")
    except OSError:
        return False

    open_tasks = set()
    for line in tail.splitlines():
        line = line.strip()
        if not line or not line.startswith("{"):
            continue
        try:
            obj = json.loads(line)
        except ValueError:
            continue
        etype = str(obj.get("type") or "").upper()
        status = str(obj.get("status") or "").upper()
        content = _extract_text_from_content(obj.get("content") or obj.get("response") or obj.get("text"))

        # Any terminal cancellation/abort closes pending tasks in that session
        if status in ("CANCELED", "CANCELLED", "ABORTED"):
            open_tasks.clear()
            continue

        if etype == "GENERIC" and status == "RUNNING":
            m = _BG_TASK_START_RE.search(content)
            if m:
                open_tasks.add(m.group(1).strip())
        elif open_tasks:
            for m in _BG_TASK_DONE_RE.finditer(content):
                open_tasks.discard(m.group(1).strip())
            if etype == "SYSTEM_MESSAGE":
                for m in _BG_TASK_NOTIF_RE.finditer(content):
                    open_tasks.discard(m.group(1).strip())
                # If a system wakeup message mentions a tracked task id with completion phrasing
                for tid in list(open_tasks):
                    if tid in content and any(k in content.lower() for k in ("completed", "exited", "finished", "failed", "killed", "done")):
                        open_tasks.discard(tid)
    return bool(open_tasks)


_STALE_WAITING_GUARD: dict[str, str] = {}


def _read_agy_summary_mtime(cli_type, external_session_id) -> str:
    cfg = CLI_HISTORY_PATHS.get(cli_type)
    if not cfg or cfg["kind"] != "agy" or not cfg["db"].is_file() or not external_session_id:
        return ""
    try:
        conn = sqlite3.connect(f"file:{cfg['db']}?mode=ro", uri=True)
        row = conn.execute(
            "SELECT last_modified_time FROM conversation_summaries WHERE conversation_id = ?",
            (external_session_id,),
        ).fetchone()
        conn.close()
        return str(row[0] or "") if row else ""
    except Exception:
        return ""


def mark_stale_waiting_session(cli_type, external_session_id) -> str:
    """Record an agy session whose Miko-owned ACP worker died across a Miko restart.

    Because `agy`'s SQLite DB leaves `not_fully_idle = 1` on disk after SIGTERM/SIGKILL,
    guarding its boot-time `last_modified_time` prevents Miko from showing a dead session
    as fake `waiting` until the session is actually revived (and its `last_modified_time` advances).
    """
    if not external_session_id:
        return ""
    snap = _read_agy_summary_mtime(cli_type, external_session_id)
    _STALE_WAITING_GUARD[external_session_id] = snap or "__boot__"
    return snap


def get_native_session_state(cli_type, external_session_id, parsed_msgs=None):
    """Return authoritative native CLI session state: 'running' | 'waiting' | 'done'.

    For Antigravity (`agy` / `agy-ark`), reads `status`, `not_fully_idle`, `killed`,
    and `has_waiting_steps` directly from `conversation_summaries.db`:
      - 'running': actively executing a foreground turn (`CASCADE_RUN_STATUS_RUNNING`).
      - 'waiting': foreground turn finished, waiting on an active background task /
                   timer / subagent for reactive wakeup (`CASCADE_RUN_STATUS_IDLE`
                   with `not_fully_idle = 1`, or `has_waiting_steps = 1`).
      - 'done':    truly idle or killed (`killed = 1` or `not_fully_idle = 0`).
    """
    if not external_session_id:
        return "done"
    cfg = CLI_HISTORY_PATHS.get(cli_type)
    if not cfg:
        return "done"

    p = _resolve_native_transcript_file(cli_type, external_session_id)
    age = None
    last_step_status = ""
    if p:
        try:
            age = time.time() - p.stat().st_mtime
        except OSError:
            age = None
        if cfg["kind"] == "agy":
            last_step_status = _read_agy_last_step_status(p)

    # Terminal canceled/aborted step in transcript overrides any stale DB RUNNING flag
    if last_step_status in ("CANCELED", "CANCELLED", "ABORTED"):
        return "done"

    # 1. Authoritative Antigravity conversation_summaries.db state
    if cfg["kind"] == "agy" and cfg["db"].is_file():
        try:
            conn = sqlite3.connect(f"file:{cfg['db']}?mode=ro", uri=True)
            cols = {r[1] for r in conn.execute("PRAGMA table_info(conversation_summaries)").fetchall()}
            has_idle_col = "not_fully_idle" in cols
            has_killed_col = "killed" in cols
            has_wait_col = "has_waiting_steps" in cols
            has_mtime_col = "last_modified_time" in cols
            sel_cols = ["status"]
            if has_idle_col:
                sel_cols.append("not_fully_idle")
            if has_killed_col:
                sel_cols.append("killed")
            if has_wait_col:
                sel_cols.append("has_waiting_steps")
            if has_mtime_col:
                sel_cols.append("last_modified_time")
            row = conn.execute(
                f"SELECT {', '.join(sel_cols)} FROM conversation_summaries WHERE conversation_id = ?",
                (external_session_id,),
            ).fetchone()
            conn.close()
            if row is not None:
                idx = 0
                raw_status = str(row[idx] or "").upper()
                idx += 1
                not_fully_idle = bool(row[idx]) if has_idle_col else None
                if has_idle_col:
                    idx += 1
                killed = bool(row[idx]) if has_killed_col else False
                if has_killed_col:
                    idx += 1
                has_waiting_steps = bool(row[idx]) if has_wait_col else False
                if has_wait_col:
                    idx += 1
                db_mtime = str(row[idx] or "") if has_mtime_col else ""

                if killed:
                    _STALE_WAITING_GUARD.pop(external_session_id, None)
                    return "done"

                guarded_mtime = _STALE_WAITING_GUARD.get(external_session_id)
                if guarded_mtime is not None:
                    if db_mtime and db_mtime != guarded_mtime:
                        # Session actually made new progress after restart -> guard lifted!
                        _STALE_WAITING_GUARD.pop(external_session_id, None)
                    elif "RUNNING" not in raw_status or (age is not None and age > 15.0):
                        # Stale pre-restart not_fully_idle / RUNNING row whose ACP worker died
                        return "done"

                if "RUNNING" in raw_status:
                    # Guard against dead/zombie rows whose transcript hasn't moved for >15m
                    if age is None or age <= 900.0:
                        return "running"
                    if not_fully_idle:
                        return "waiting"
                    return "done"
                if has_idle_col:
                    if not_fully_idle or has_waiting_steps:
                        return "waiting"
                    return "done"
                if has_waiting_steps:
                    return "waiting"
        except Exception:
            pass

    # 1.5 Fallback for older agy DBs without `not_fully_idle` column
    if cfg["kind"] == "agy" and p and external_session_id not in _STALE_WAITING_GUARD and _has_active_agy_background_task(p):
        return "waiting"

    # 2. Heuristic for active non-agy CLI turn (e.g. Codex): transcript updated within last 15s and last message incomplete
    if p and age is not None and age <= 15.0 and parsed_msgs:
        last = parsed_msgs[-1]
        if last.get("role") == "user":
            return "running"
        blocks = last.get("blocks") or []
        non_meta = [b for b in blocks if b.get("type") != "meta"]
        if non_meta and non_meta[-1].get("type") in ("thought", "tool", "steps"):
            return "running"
    return "done"


def is_native_session_running(cli_type, external_session_id, parsed_msgs=None):
    """Return True only when the external native CLI session is actively executing a foreground turn."""
    return get_native_session_state(cli_type, external_session_id, parsed_msgs=parsed_msgs) == "running"


def load_native_messages(cli_type, external_session_id):
    """Read messages directly from native CLI rollout/transcript files (read-only)."""
    if not external_session_id:
        return []
    cfg = CLI_HISTORY_PATHS.get(cli_type)
    if not cfg:
        return []
    p = _resolve_native_transcript_file(cli_type, external_session_id)
    if not p:
        return []
    if cfg["kind"] == "codex":
        return _parse_codex_rollout(p)
    if cfg["kind"] == "agy":
        return _parse_agy_transcript(p)
    return []


def _parse_codex_rollout(path_obj):
    msgs = []
    cur_asst_blocks = []
    cur_asst_ts = 0.0

    def flush_asst():
        nonlocal cur_asst_blocks, cur_asst_ts
        if cur_asst_blocks:
            msgs.append({"role": "assistant", "blocks": cur_asst_blocks, "created_at": cur_asst_ts})
            cur_asst_blocks = []

    try:
        for line in path_obj.read_text(encoding="utf-8", errors="replace").splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
            except ValueError:
                continue
            ts = _parse_ts(obj.get("timestamp"))
            etype = obj.get("type")
            payload = obj.get("payload") if isinstance(obj.get("payload"), dict) else {}

            if etype == "response_item":
                ptype = payload.get("type")
                if ptype == "message":
                    role = payload.get("role")
                    txt = _extract_text_from_content(payload.get("content")).strip()
                    if not txt:
                        continue
                    # Skip injected environment/system/subagent boilerplate
                    if role == "user" and (
                        txt.startswith("# AGENTS.md")
                        or txt.startswith("<environment_context>")
                        or txt.startswith("<permissions")
                        or txt.startswith("<collaboration_mode>")
                        or txt.startswith("<INSTRUCTIONS>")
                        or txt.startswith("<turn_aborted>")
                        or txt.startswith("<subagent_notification>")
                        or txt.startswith("TRANSCRIPT DELTA")
                        or txt.startswith("# Response annotations:")
                        or ("Computer Use" in txt[:60] and "cua_repl" in txt)
                    ):
                        continue
                    if role == "user":
                        cleaned = clean_user_message_text(txt)
                        file_blocks = _extract_mentioned_files(txt)
                        if not cleaned and not file_blocks:
                            continue
                        flush_asst()
                        ub = list(file_blocks)
                        if cleaned:
                            ub.append({"type": "text", "text": cleaned})
                        msgs.append({"role": "user", "blocks": ub, "created_at": ts})
                    elif role == "assistant":
                        cur_asst_ts = ts or cur_asst_ts
                        cur_asst_blocks.append({"type": "text", "text": txt})
                elif ptype == "reasoning":
                    summary = payload.get("summary") or []
                    stxt = "\n".join(s.get("text", "") for s in summary if isinstance(s, dict) and s.get("text")).strip()
                    if stxt:
                        cur_asst_ts = ts or cur_asst_ts
                        cur_asst_blocks.append({"type": "thought", "text": stxt})
                elif ptype in ("function_call", "custom_tool_call"):
                    cur_asst_ts = ts or cur_asst_ts
                    cur_asst_blocks.append(
                        {
                            "type": "tool",
                            "toolCallId": payload.get("call_id") or "",
                            "name": payload.get("name") or "tool",
                            "title": payload.get("name") or "Tool",
                            "kind": "execute" if "exec" in str(payload.get("name") or "") else "other",
                            "status": "completed",
                            "args": payload.get("arguments") or {},
                            "output": "",
                        }
                    )
                elif ptype in ("function_call_output", "custom_tool_call_output"):
                    cid = payload.get("call_id") or ""
                    out_txt = str(payload.get("output") or "")[:3000]
                    for b in reversed(cur_asst_blocks):
                        if b.get("type") == "tool" and (not cid or b.get("toolCallId") == cid):
                            b["output"] = out_txt
                            break
        flush_asst()
    except Exception as exc:
        LOG.warning("Failed parsing codex rollout %s: %s", path_obj, exc)
    return msgs[-120:]


def _parse_json_maybe(val):
    if isinstance(val, (dict, list)):
        return val
    if isinstance(val, str):
        s = val.strip()
        if (s.startswith("{") and s.endswith("}")) or (s.startswith("[") and s.endswith("]")):
            try:
                return json.loads(s)
            except ValueError:
                pass
        if s.startswith('"') and s.endswith('"'):
            try:
                return json.loads(s)
            except ValueError:
                pass
    return val


def _parse_agy_transcript(path_obj):
    # Prefer transcript_full.jsonl if present & reasonably sized (< 8 MB) so final replies aren't truncated
    full_path = path_obj.with_name("transcript_full.jsonl")
    src_path = full_path if (full_path.is_file() and full_path.stat().st_size <= 8 * 1024 * 1024) else path_obj

    msgs = []
    cur_asst_blocks = []
    cur_asst_ts = 0.0
    cur_turn_start = 0.0
    cur_last_status = ""

    def flush_asst():
        nonlocal cur_asst_blocks, cur_asst_ts, cur_turn_start, cur_last_status
        if cur_asst_blocks:
            has_visible_reply = any(b.get("type") in ("text", "error") for b in cur_asst_blocks)
            if not has_visible_reply and cur_last_status in ("CANCELED", "CANCELLED", "ERROR", "FAILED", "ABORTED"):
                cur_asst_blocks.append(
                    {
                        "type": "error",
                        "text": "本轮执行在中途被中断（服务重启或主动取消），尚未输出最终结论。你可以直接发送「继续」，Agent 会基于已拉取的上下文继续完成。",
                    }
                )
            if cur_turn_start and cur_asst_ts and cur_asst_ts > cur_turn_start:
                dur = round(cur_asst_ts - cur_turn_start, 1)
                if dur > 0:
                    cur_asst_blocks.append({"type": "meta", "duration": dur})
            msgs.append({"role": "assistant", "blocks": cur_asst_blocks, "created_at": cur_asst_ts or cur_turn_start})
            cur_asst_blocks = []
            cur_asst_ts = 0.0
            cur_turn_start = 0.0
            cur_last_status = ""

    try:
        for line in src_path.read_text(encoding="utf-8", errors="replace").splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
            except ValueError:
                continue
            ts = _parse_ts(obj.get("created_at") or obj.get("timestamp"))
            etype = (obj.get("type") or obj.get("role") or "").upper()

            if etype in ("USER_INPUT", "USER"):
                raw_txt = _extract_text_from_content(obj.get("content") or obj.get("text") or obj.get("message"))
                cleaned = clean_user_message_text(raw_txt)
                img_paths = _extract_user_images(raw_txt)
                file_blocks = _extract_mentioned_files(raw_txt)
                if not cleaned and not img_paths and not file_blocks:
                    continue
                flush_asst()
                # Deduplicate identical back-to-back user entries if any
                if msgs and msgs[-1]["role"] == "user":
                    prev_txt = "".join(b.get("text", "") for b in msgs[-1]["blocks"] if b.get("type") == "text")
                    prev_imgs = [b.get("path", "") for b in msgs[-1]["blocks"] if b.get("type") == "image_ref"]
                    prev_files = [b.get("path", "") for b in msgs[-1]["blocks"] if b.get("type") == "file"]
                    if prev_txt == cleaned and prev_imgs == img_paths and prev_files == [f["path"] for f in file_blocks]:
                        continue
                user_blocks = [{"type": "image_ref", "path": ip, "name": pathlib.Path(ip).name} for ip in img_paths]
                user_blocks.extend(file_blocks)
                if cleaned:
                    user_blocks.append({"type": "text", "text": cleaned})
                msgs.append({"role": "user", "blocks": user_blocks, "created_at": ts})
                cur_turn_start = ts

            elif etype in ("PLANNER_RESPONSE", "ASSISTANT", "MODEL", "AGENT"):
                if not cur_turn_start:
                    cur_turn_start = ts
                cur_asst_ts = ts or cur_asst_ts
                cur_last_status = str(obj.get("status") or "").upper()
                thought = obj.get("thinking") or obj.get("thought") or ""
                if thought:
                    cur_asst_blocks.append({"type": "thought", "text": str(thought)})

                for tc in obj.get("tool_calls") or []:
                    if not isinstance(tc, dict):
                        continue
                    name = tc.get("name") or "tool"
                    raw_args = tc.get("args") or {}
                    norm_args = {k: _parse_json_maybe(v) for k, v in raw_args.items()} if isinstance(raw_args, dict) else {}
                    if name == "update_steps" and isinstance(norm_args.get("steps"), list):
                        step_block = {"type": "steps", "steps": norm_args["steps"]}
                        existing_idx = next((i for i, b in enumerate(cur_asst_blocks) if b.get("type") == "steps"), None)
                        if existing_idx is not None:
                            cur_asst_blocks[existing_idx] = step_block
                        else:
                            cur_asst_blocks.append(step_block)
                    elif name == "ask_question" and isinstance(norm_args.get("questions"), list):
                        cur_asst_blocks.append(
                            {"type": "question", "toolCallId": tc.get("id") or "", "status": "completed", "questions": norm_args["questions"]}
                        )
                    else:
                        cur_asst_blocks.append(
                            {
                                "type": "tool",
                                "toolCallId": tc.get("id") or "",
                                "name": name,
                                "title": tc.get("title") or name,
                                "kind": "execute" if "command" in name else ("read" if "read" in name else "other"),
                                "status": "completed",
                                "args": norm_args,
                                "output": "",
                            }
                        )

                resp_txt = _extract_text_from_content(obj.get("content") or obj.get("response") or obj.get("text")).strip()
                if resp_txt:
                    cur_asst_blocks.append({"type": "text", "text": resp_txt})

            elif etype == "GENERIC":
                # Attach tool output to the most recent tool block without output
                out_txt = _extract_text_from_content(obj.get("content")).strip()
                if out_txt and cur_asst_blocks:
                    for b in reversed(cur_asst_blocks):
                        if b.get("type") == "tool" and not b.get("output"):
                            b["output"] = out_txt[:3000]
                            break
                cur_asst_ts = ts or cur_asst_ts

            # SYSTEM_MESSAGE and other internal records are intentionally skipped!

        flush_asst()
    except Exception as exc:
        LOG.warning("Failed parsing agy transcript %s: %s", src_path, exc)
    return msgs[-120:]
