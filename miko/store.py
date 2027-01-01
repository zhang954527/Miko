"""SQLite WAL persistence for Personal Agent Studio:
- Permanent Main Agent + multi-CLI worker sessions (grouped by task purpose, tagged by folder & project prefix)
- Unified TODO document (SQLite + live synced TODO.md)
- Proactive Radar watches & deduplication store
- Feishu message archive
"""
import json
import pathlib
import re
import sqlite3
import threading
import time
import uuid

from miko.cli_registry import (
    CLI_PROFILES,
    default_model_for_cli,
    format_prefixed_title,
    normalize_cli_type,
    normalize_purpose,
)
from miko.config import get_default_code_dir, get_home_dir

DEFAULT_HOME = str(get_home_dir())
MAIN_CONV_ID = "main-agent"

_GIT_META_CACHE = {}  # cwd_str -> (ts, dict)
_GIT_META_LOCK = threading.Lock()
_GIT_META_TTL = 15.0


def resolve_git_meta(cwd_str):
    """Fast pure-Python git repo/worktree/branch resolver with 15s TTL cache (no subprocesses)."""
    key = (cwd_str or "").strip()
    if not key:
        return {"git_branch": "", "git_repo": "", "git_worktree": "", "git_is_worktree": False}
    now = time.time()
    with _GIT_META_LOCK:
        hit = _GIT_META_CACHE.get(key)
        if hit and (now - hit[0]) < _GIT_META_TTL:
            return hit[1]

    info = {"git_branch": "", "git_repo": "", "git_worktree": "", "git_is_worktree": False}
    try:
        p = pathlib.Path(key)
        if p.exists():
            cur = p
            for _ in range(5):
                dot_git = cur / ".git"
                if dot_git.exists():
                    if dot_git.is_file():
                        raw = dot_git.read_text(encoding="utf-8", errors="replace").strip()
                        if "gitdir:" in raw:
                            gd_str = raw.split("gitdir:", 1)[1].strip()
                            gd = pathlib.Path(gd_str)
                            if not gd.is_absolute():
                                gd = (cur / gd).resolve()
                            head_file = gd / "HEAD"
                            branch = ""
                            if head_file.is_file():
                                head = head_file.read_text(encoding="utf-8", errors="replace").strip()
                                if head.startswith("ref: refs/heads/"):
                                    branch = head[len("ref: refs/heads/"):]
                                elif head:
                                    branch = head[:7]
                            repo_name = cur.name
                            if gd.parent.name == "worktrees" and gd.parent.parent.name == ".git":
                                repo_name = gd.parent.parent.parent.name
                            info = {
                                "git_branch": branch,
                                "git_repo": repo_name,
                                "git_worktree": branch or gd.name,
                                "git_is_worktree": True,
                            }
                    elif dot_git.is_dir():
                        head_file = dot_git / "HEAD"
                        branch = ""
                        if head_file.is_file():
                            head = head_file.read_text(encoding="utf-8", errors="replace").strip()
                            if head.startswith("ref: refs/heads/"):
                                branch = head[len("ref: refs/heads/"):]
                            elif head:
                                branch = head[:7]
                        if branch:
                            info = {
                                "git_branch": branch,
                                "git_repo": cur.name,
                                "git_worktree": branch,
                                "git_is_worktree": False,
                            }
                    break
                if cur.parent == cur:
                    break
                cur = cur.parent
    except OSError:
        pass

    with _GIT_META_LOCK:
        _GIT_META_CACHE[key] = (now, info)
    return info


def invalidate_git_meta_cache(cwd_str=None):
    with _GIT_META_LOCK:
        if cwd_str:
            _GIT_META_CACHE.pop(str(cwd_str).strip(), None)
        else:
            _GIT_META_CACHE.clear()


class Store:
    def __init__(self, db_path, todo_md_path=None):
        self.db_path = pathlib.Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.todo_md_path = (
            pathlib.Path(todo_md_path)
            if todo_md_path
            else self.db_path.parent.parent / "TODO.md"
        )
        self._lock = threading.RLock()
        self._conn = sqlite3.connect(str(self.db_path), check_same_thread=False)
        self._conn.row_factory = sqlite3.Row
        self._conn.execute("PRAGMA journal_mode=WAL")
        self._conn.execute("PRAGMA synchronous=NORMAL")
        self._conn.execute("PRAGMA foreign_keys=ON")
        self._init_schema()
        self._sync_todo_markdown()

    def _init_schema(self):
        with self._lock:
            self._conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS projects (
                    id TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    prefix TEXT NOT NULL DEFAULT '',
                    path TEXT NOT NULL,
                    created_at REAL NOT NULL
                );
                CREATE TABLE IF NOT EXISTS conversations (
                    id TEXT PRIMARY KEY,
                    project_id TEXT NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
                    is_main INTEGER NOT NULL DEFAULT 0,
                    cli_type TEXT NOT NULL DEFAULT 'agy',
                    external_session_id TEXT NOT NULL DEFAULT '',
                    title TEXT NOT NULL,
                    purpose TEXT NOT NULL DEFAULT '日常协作',
                    project_prefix TEXT NOT NULL DEFAULT '',
                    cwd TEXT NOT NULL DEFAULT '',
                    parent_conv_id TEXT NOT NULL DEFAULT '',
                    pinned INTEGER NOT NULL DEFAULT 0,
                    pin_order INTEGER NOT NULL DEFAULT 0,
                    archived INTEGER NOT NULL DEFAULT 0,
                    is_side_chat INTEGER NOT NULL DEFAULT 0,
                    is_bg_job INTEGER NOT NULL DEFAULT 0,
                    permission_mode TEXT NOT NULL DEFAULT 'auto',
                    model_id TEXT NOT NULL DEFAULT 'gemini-4-neon',
                    thought_level TEXT NOT NULL DEFAULT 'high',
                    status TEXT NOT NULL DEFAULT 'idle',
                    unread INTEGER NOT NULL DEFAULT 0,
                    usage_json TEXT NOT NULL DEFAULT '{}',
                    last_summary TEXT NOT NULL DEFAULT '',
                    created_at REAL NOT NULL,
                    updated_at REAL NOT NULL
                );
                CREATE TABLE IF NOT EXISTS messages (
                    id TEXT PRIMARY KEY,
                    conversation_id TEXT NOT NULL REFERENCES conversations(id) ON DELETE CASCADE,
                    role TEXT NOT NULL,
                    source TEXT NOT NULL DEFAULT 'chat',
                    blocks_json TEXT NOT NULL,
                    meta_json TEXT NOT NULL DEFAULT '{}',
                    created_at REAL NOT NULL,
                    acp_message_id TEXT NOT NULL DEFAULT ''
                );
                CREATE TABLE IF NOT EXISTS todos (
                    id TEXT PRIMARY KEY,
                    title TEXT NOT NULL,
                    purpose TEXT NOT NULL DEFAULT '开发实现',
                    project_prefix TEXT NOT NULL DEFAULT '',
                    cli_type TEXT NOT NULL DEFAULT 'agy',
                    linked_conv_id TEXT NOT NULL DEFAULT '',
                    cwd TEXT NOT NULL DEFAULT '',
                    status TEXT NOT NULL DEFAULT 'todo',
                    progress INTEGER NOT NULL DEFAULT 0,
                    priority TEXT NOT NULL DEFAULT 'normal',
                    source TEXT NOT NULL DEFAULT 'manual',
                    summary TEXT NOT NULL DEFAULT '',
                    created_at REAL NOT NULL,
                    updated_at REAL NOT NULL
                );
                CREATE TABLE IF NOT EXISTS watches (
                    id TEXT PRIMARY KEY,
                    topic TEXT NOT NULL,
                    kind TEXT NOT NULL DEFAULT 'arxiv',
                    query TEXT NOT NULL,
                    interval_min INTEGER NOT NULL DEFAULT 60,
                    enabled INTEGER NOT NULL DEFAULT 1,
                    last_checked_at REAL NOT NULL DEFAULT 0,
                    last_hit_at REAL NOT NULL DEFAULT 0,
                    created_at REAL NOT NULL
                );
                CREATE TABLE IF NOT EXISTS radar_seen (
                    item_key TEXT PRIMARY KEY,
                    watch_id TEXT NOT NULL DEFAULT '',
                    title TEXT NOT NULL,
                    url TEXT NOT NULL DEFAULT '',
                    source TEXT NOT NULL DEFAULT '',
                    summary TEXT NOT NULL DEFAULT '',
                    discovered_at REAL NOT NULL
                );
                CREATE TABLE IF NOT EXISTS feishu_messages (
                    message_id TEXT PRIMARY KEY,
                    chat_id TEXT NOT NULL DEFAULT '',
                    chat_name TEXT NOT NULL DEFAULT '',
                    sender_name TEXT NOT NULL DEFAULT '',
                    content TEXT NOT NULL DEFAULT '',
                    create_time TEXT NOT NULL DEFAULT '',
                    recorded_at REAL NOT NULL,
                    linked_todo_id TEXT NOT NULL DEFAULT '',
                    raw_json TEXT NOT NULL DEFAULT '{}'
                );
                CREATE TABLE IF NOT EXISTS app_settings (
                    key TEXT PRIMARY KEY,
                    value TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS worker_nodes (
                    id TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    token_hash TEXT NOT NULL UNIQUE,
                    token_prefix TEXT NOT NULL DEFAULT '',
                    status TEXT NOT NULL DEFAULT 'offline',
                    platform TEXT NOT NULL DEFAULT '',
                    arch TEXT NOT NULL DEFAULT '',
                    hostname TEXT NOT NULL DEFAULT '',
                    policy TEXT NOT NULL DEFAULT 'allowlist',
                    capabilities_json TEXT NOT NULL DEFAULT '{}',
                    last_seen_at REAL NOT NULL DEFAULT 0,
                    created_at REAL NOT NULL,
                    revoked INTEGER NOT NULL DEFAULT 0
                );
                CREATE TABLE IF NOT EXISTS worker_jobs (
                    id TEXT PRIMARY KEY,
                    node_id TEXT NOT NULL,
                    kind TEXT NOT NULL DEFAULT 'exec',
                    payload_json TEXT NOT NULL DEFAULT '{}',
                    status TEXT NOT NULL DEFAULT 'queued',
                    exit_code INTEGER,
                    stdout TEXT NOT NULL DEFAULT '',
                    stderr TEXT NOT NULL DEFAULT '',
                    error TEXT NOT NULL DEFAULT '',
                    duration_ms INTEGER NOT NULL DEFAULT 0,
                    created_at REAL NOT NULL,
                    started_at REAL NOT NULL DEFAULT 0,
                    finished_at REAL NOT NULL DEFAULT 0
                );
                CREATE TABLE IF NOT EXISTS linked_issues (
                    id TEXT PRIMARY KEY,
                    provider TEXT NOT NULL DEFAULT 'manual',
                    external_id TEXT NOT NULL DEFAULT '',
                    issue_key TEXT NOT NULL DEFAULT '',
                    repo TEXT NOT NULL DEFAULT '',
                    title TEXT NOT NULL,
                    description TEXT NOT NULL DEFAULT '',
                    url TEXT NOT NULL DEFAULT '',
                    state TEXT NOT NULL DEFAULT 'open',
                    labels_json TEXT NOT NULL DEFAULT '[]',
                    assignee TEXT NOT NULL DEFAULT '',
                    linked_conv_id TEXT NOT NULL DEFAULT '',
                    linked_todo_id TEXT NOT NULL DEFAULT '',
                    worktree_path TEXT NOT NULL DEFAULT '',
                    worktree_branch TEXT NOT NULL DEFAULT '',
                    pr_url TEXT NOT NULL DEFAULT '',
                    cwd TEXT NOT NULL DEFAULT '',
                    last_synced_at REAL NOT NULL DEFAULT 0,
                    synced_comments INTEGER NOT NULL DEFAULT 0,
                    created_at REAL NOT NULL,
                    updated_at REAL NOT NULL
                );
                CREATE INDEX IF NOT EXISTS idx_conv_main_status ON conversations(is_main DESC, status, updated_at DESC);
                CREATE INDEX IF NOT EXISTS idx_conv_cli_status ON conversations(cli_type, status, updated_at DESC);
                CREATE INDEX IF NOT EXISTS idx_conv_purpose ON conversations(purpose, updated_at DESC);
                CREATE INDEX IF NOT EXISTS idx_conv_prefix ON conversations(project_prefix);
                CREATE INDEX IF NOT EXISTS idx_msg_conv ON messages(conversation_id, created_at);
                CREATE INDEX IF NOT EXISTS idx_todo_status ON todos(status, updated_at DESC);
                CREATE INDEX IF NOT EXISTS idx_feishu_recorded ON feishu_messages(recorded_at DESC);
                CREATE INDEX IF NOT EXISTS idx_worker_nodes_revoked ON worker_nodes(revoked, created_at DESC);
                CREATE INDEX IF NOT EXISTS idx_worker_jobs_node_created ON worker_jobs(node_id, created_at DESC);
                CREATE INDEX IF NOT EXISTS idx_worker_jobs_created ON worker_jobs(created_at DESC);
                CREATE INDEX IF NOT EXISTS idx_issues_provider_state ON linked_issues(provider, state, updated_at DESC);
                CREATE INDEX IF NOT EXISTS idx_issues_conv ON linked_issues(linked_conv_id);
                """
            )
            # Allow multiple distinct named Projects to share a base directory (e.g. CLI Project & Persona under ~)
            proj_ddl = self._conn.execute(
                "SELECT sql FROM sqlite_master WHERE type = 'table' AND name = 'projects'"
            ).fetchone()
            if proj_ddl and "UNIQUE" in (proj_ddl["sql"] or "").upper():
                self._conn.commit()
                self._conn.execute("PRAGMA foreign_keys = OFF")
                self._conn.executescript(
                    """
                    CREATE TABLE projects_new (
                        id TEXT PRIMARY KEY,
                        name TEXT NOT NULL,
                        prefix TEXT NOT NULL DEFAULT '',
                        path TEXT NOT NULL,
                        created_at REAL NOT NULL
                    );
                    INSERT INTO projects_new(id, name, prefix, path, created_at)
                    SELECT id, name, prefix, path, created_at FROM projects;
                    DROP TABLE projects;
                    ALTER TABLE projects_new RENAME TO projects;
                    """
                )
                self._conn.execute("PRAGMA foreign_keys = ON")

            # Ensure additive schema migrations for existing SQLite databases
            conv_cols = {
                r["name"] for r in self._conn.execute("PRAGMA table_info(conversations)").fetchall()
            }
            if "archived" not in conv_cols:
                self._conn.execute("ALTER TABLE conversations ADD COLUMN archived INTEGER NOT NULL DEFAULT 0")
            if "is_side_chat" not in conv_cols:
                self._conn.execute("ALTER TABLE conversations ADD COLUMN is_side_chat INTEGER NOT NULL DEFAULT 0")
            if "pin_order" not in conv_cols:
                self._conn.execute("ALTER TABLE conversations ADD COLUMN pin_order INTEGER NOT NULL DEFAULT 0")
            if "is_bg_job" not in conv_cols:
                self._conn.execute("ALTER TABLE conversations ADD COLUMN is_bg_job INTEGER NOT NULL DEFAULT 0")
            if "trigger_meta_json" not in conv_cols:
                self._conn.execute("ALTER TABLE conversations ADD COLUMN trigger_meta_json TEXT NOT NULL DEFAULT '{}'")
            if "project_name" not in conv_cols:
                self._conn.execute("ALTER TABLE conversations ADD COLUMN project_name TEXT NOT NULL DEFAULT ''")
            # Record & reset stale running/waiting statuses on server restart so interrupted tasks can be reported cleanly
            interrupted_rows = self._conn.execute(
                "SELECT id, title, is_bg_job, status, cli_type, external_session_id FROM conversations WHERE is_main = 0 AND is_side_chat = 0 AND status IN ('running', 'waiting', 'queued', 'needs_approval')"
            ).fetchall()
            self.interrupted_on_boot = [dict(r) for r in interrupted_rows]
            self._conn.execute(
                "UPDATE conversations SET status = 'error' WHERE is_main = 0 AND is_side_chat = 0 AND status IN ('running', 'waiting', 'queued', 'needs_approval')"
            )
            self._conn.execute(
                "UPDATE conversations SET status = 'idle' WHERE (is_main = 1 OR is_side_chat = 1) AND status IN ('running', 'queued', 'needs_approval')"
            )
            # Reset stale worker node & job runtime states on server boot
            self._conn.execute(
                "UPDATE worker_nodes SET status = 'offline' WHERE status != 'offline'"
            )
            self._conn.execute(
                "UPDATE worker_jobs SET status = 'error', error = 'Master service restarted', finished_at = ? WHERE status IN ('queued', 'running')",
                (time.time(),),
            )
            # Route all Botmux-originated sessions into the dedicated 'Botmux' category
            self._conn.execute(
                "UPDATE conversations SET purpose = 'Botmux' WHERE is_main = 0 AND purpose != 'Botmux' AND (LOWER(title) LIKE '%botmux%' OR LOWER(cwd) LIKE '%botmux%')"
            )
            self._conn.execute(
                "UPDATE todos SET purpose = 'Botmux' WHERE purpose != 'Botmux' AND (LOWER(title) LIKE '%botmux%' OR LOWER(cwd) LIKE '%botmux%')"
            )
            self._ensure_default_workspace_and_main()
            self._ensure_default_watches()
            self._conn.commit()

    def _ensure_default_workspace_and_main(self):
        now = time.time()
        default_proj = self._conn.execute(
            "SELECT id, path FROM projects ORDER BY created_at ASC LIMIT 1"
        ).fetchone()
        if not default_proj:
            pid = str(uuid.uuid4())
            self._conn.execute(
                "INSERT INTO projects(id, name, prefix, path, created_at) VALUES (?, ?, ?, ?, ?)",
                (pid, "Workspace (~)", "", DEFAULT_HOME, now),
            )
            # Also auto-register ~/Code if it exists
            code_dir = pathlib.Path(DEFAULT_HOME) / "Code"
            if code_dir.is_dir():
                self._conn.execute(
                    "INSERT OR IGNORE INTO projects(id, name, prefix, path, created_at) VALUES (?, ?, ?, ?, ?)",
                    (str(uuid.uuid4()), "Code", "Code", str(code_dir.resolve()), now + 0.01),
                )
            default_pid, default_path = pid, DEFAULT_HOME
        else:
            default_pid, default_path = default_proj["id"], default_proj["path"]

        main_row = self._conn.execute(
            "SELECT id, title FROM conversations WHERE id = ? OR is_main = 1 LIMIT 1",
            (MAIN_CONV_ID,),
        ).fetchone()
        if not main_row:
            self._conn.execute(
                """
                INSERT INTO conversations(
                    id, project_id, is_main, cli_type, external_session_id,
                    title, purpose, project_prefix, cwd, parent_conv_id,
                    pinned, permission_mode, model_id, thought_level,
                    status, unread, usage_json, last_summary, created_at, updated_at
                ) VALUES (?, ?, 1, 'agy', '', 'Miko', '主控调度', '', ?, '', 1, 'auto', 'gemini-helium', 'high', 'idle', 0, '{}', '', ?, ?)
                """,
                (MAIN_CONV_ID, default_pid, default_path, now, now),
            )
            welcome_blocks = [
                {
                    "type": "text",
                    "text": (
                        "Hello! I'm **Miko**, your full-duplex Personal Agent.\n\n"
                        "- **Non-blocking instant chat**: Keep talking to me anytime while I dispatch background tasks across your local and remote CLIs (`Claude Code`, `Codex`, `Antigravity`, or custom endpoints).\n"
                        "- **Automatic reporting & unified TODO**: Whenever a child session finishes or needs attention, I summarize the results right here and update your unified TODO list.\n"
                        "- **Proactive Radar**: Subscribe to arXiv papers, GitHub repositories, HN discussions, or open questions — I read them deeply and push crisp updates proactively.\n"
                        "- **Unified Shared Memory**: Built-in Compiled Wiki shared across all connected CLIs so you never repeat context.\n\n"
                        "Tell me what you're working on, or try `/dispatch`, `/radar`, or `/todo`."
                    ),
                }
            ]
            self._conn.execute(
                "INSERT INTO messages(id, conversation_id, role, source, blocks_json, meta_json, created_at, acp_message_id) VALUES (?, ?, 'assistant', 'proactive', ?, ?, ?, '')",
                (
                    str(uuid.uuid4()),
                    MAIN_CONV_ID,
                    json.dumps(welcome_blocks, ensure_ascii=False),
                    json.dumps({"badge": "DOT READY", "title": "Personal Agent 已上线"}, ensure_ascii=False),
                    now,
                ),
            )
        elif (main_row["title"] or "").strip() in ("", "Kiki", "Personal Agent · DOT"):
            self._conn.execute(
                "UPDATE conversations SET title = 'Miko' WHERE id = ?",
                (main_row["id"],),
            )

    def _ensure_default_watches(self):
        row = self._conn.execute("SELECT COUNT(*) AS c FROM watches").fetchone()
        if row["c"] > 0:
            return
        now = time.time()
        defaults = [
            ("AI Agent 与多智能体最新论文", "arxiv", "cat:cs.AI AND (all:\"multi-agent\" OR all:\"coding agent\")", 180),
            ("视频生成与世界模型最新论文", "arxiv", "cat:cs.CV AND (all:\"video generation\" OR all:\"world model\")", 180),
            ("开源 Agent / Coding CLI 热门新功能", "github", "coding agent cli OR mcp server", 120),
        ]
        for idx, (topic, kind, query, interval) in enumerate(defaults):
            self._conn.execute(
                "INSERT INTO watches(id, topic, kind, query, interval_min, enabled, last_checked_at, last_hit_at, created_at) VALUES (?, ?, ?, ?, ?, 1, 0, 0, ?)",
                (str(uuid.uuid4()), topic, kind, query, interval, now + idx * 0.01),
            )

    # ---------- Projects ----------
    def list_projects(self):
        with self._lock:
            rows = self._conn.execute(
                "SELECT id, name, prefix, path, created_at FROM projects ORDER BY created_at ASC"
            ).fetchall()
            return [dict(r) for r in rows]

    def get_project(self, project_id):
        with self._lock:
            row = self._conn.execute(
                "SELECT id, name, prefix, path, created_at FROM projects WHERE id = ?",
                (project_id,),
            ).fetchone()
            return dict(row) if row else None

    def get_project_by_path(self, path_str):
        resolved = str(pathlib.Path(path_str).expanduser().resolve())
        with self._lock:
            row = self._conn.execute(
                "SELECT id, name, prefix, path, created_at FROM projects WHERE path = ?",
                (resolved,),
            ).fetchone()
            return dict(row) if row else None

    def add_project(self, path_str, name=None, prefix=None):
        p = pathlib.Path(path_str or DEFAULT_HOME).expanduser().resolve()
        if not p.is_dir():
            raise ValueError(f"目录不存在: {p}")
        resolved = str(p)
        label = (name or "").strip() or (p.name or resolved)
        # Never auto-fill prefix from folder name; only persist when explicitly provided
        pref = (prefix or "").strip().strip("[]")[:24]
        with self._lock:
            existing_by_name = self._conn.execute(
                "SELECT id, name, prefix, path, created_at FROM projects WHERE LOWER(name) = LOWER(?) LIMIT 1",
                (label,),
            ).fetchone()
            if existing_by_name:
                if existing_by_name["path"] != resolved or (prefix is not None and existing_by_name["prefix"] != pref):
                    self._conn.execute(
                        "UPDATE projects SET path = ?, prefix = ? WHERE id = ?",
                        (resolved, pref, existing_by_name["id"]),
                    )
                    self._conn.commit()
                    return {**dict(existing_by_name), "path": resolved, "prefix": pref}
                return dict(existing_by_name)
            # Only dedupe by path when user didn't supply a distinct project name
            if not (name or "").strip():
                existing = self._conn.execute(
                    "SELECT id, name, prefix, path, created_at FROM projects WHERE path = ?",
                    (resolved,),
                ).fetchone()
                if existing:
                    return dict(existing)
            pid = str(uuid.uuid4())
            now = time.time()
            self._conn.execute(
                "INSERT INTO projects(id, name, prefix, path, created_at) VALUES (?, ?, ?, ?, ?)",
                (pid, label, pref, resolved, now),
            )
            self._conn.commit()
            return {"id": pid, "name": label, "prefix": pref, "path": resolved, "created_at": now}

    def ensure_named_project(self, name, path_str, prefix=None):
        label = (name or "").strip()
        if not label:
            return None
        p = pathlib.Path(path_str or DEFAULT_HOME).expanduser()
        if not p.is_dir():
            p = pathlib.Path(DEFAULT_HOME)
        resolved = str(p.resolve())
        pref = (prefix if prefix is not None else label).strip().strip("[]")[:24]
        with self._lock:
            existing = self._conn.execute(
                "SELECT id, name, prefix, path, created_at FROM projects WHERE LOWER(name) = LOWER(?) LIMIT 1",
                (label,),
            ).fetchone()
            if existing:
                return dict(existing)
            pid = str(uuid.uuid4())
            now = time.time()
            self._conn.execute(
                "INSERT INTO projects(id, name, prefix, path, created_at) VALUES (?, ?, ?, ?, ?)",
                (pid, label, pref, resolved, now),
            )
            self._conn.commit()
            return {"id": pid, "name": label, "prefix": pref, "path": resolved, "created_at": now}

    def delete_project(self, project_id):
        with self._lock:
            # Never delete project holding Main Agent
            has_main = self._conn.execute(
                "SELECT 1 FROM conversations WHERE project_id = ? AND is_main = 1",
                (project_id,),
            ).fetchone()
            if has_main:
                raise ValueError("默认工作区绑定了主 Agent，无法移除")
            self._conn.execute("DELETE FROM projects WHERE id = ?", (project_id,))
            self._conn.commit()

    # ---------- Conversations ----------
    def _conv_from_row(self, row):
        d = dict(row)
        d["is_main"] = bool(d["is_main"])
        d["pinned"] = bool(d["pinned"])
        d["pin_order"] = int(d.get("pin_order") or 0)
        d["archived"] = bool(d.get("archived"))
        d["is_side_chat"] = bool(d.get("is_side_chat"))
        d["is_bg_job"] = bool(d.get("is_bg_job"))
        d["unread"] = bool(d["unread"])
        d["acp_session_id"] = d.get("external_session_id") or ""
        try:
            d["usage"] = json.loads(d.pop("usage_json") or "{}")
        except ValueError:
            d["usage"] = {}
        try:
            d["trigger_meta"] = json.loads(d.pop("trigger_meta_json", "{}") or "{}")
        except ValueError:
            d["trigger_meta"] = {}
        d.update(resolve_git_meta(d.get("cwd") or ""))
        return d

    def get_main_conversation(self):
        with self._lock:
            row = self._conn.execute(
                "SELECT * FROM conversations WHERE is_main = 1 LIMIT 1"
            ).fetchone()
            return self._conv_from_row(row) if row else None

    def list_conversations(self, cli_type=None, purpose=None, status=None, q=None, limit=500):
        with self._lock:
            sql = "SELECT * FROM conversations WHERE is_side_chat = 0 AND is_bg_job = 0"
            params = []
            if cli_type and cli_type != "all":
                sql += " AND (is_main = 1 OR cli_type = ?)"
                params.append(normalize_cli_type(cli_type))
            if purpose and purpose != "all":
                sql += " AND (is_main = 1 OR purpose = ?)"
                params.append(purpose)
            if status and status != "all":
                if status == "running":
                    sql += " AND (is_main = 1 OR status IN ('running', 'queued', 'needs_approval'))"
                else:
                    sql += " AND (is_main = 1 OR status = ?)"
                    params.append(status)
            if q:
                like = f"%{q.strip()}%"
                sql += " AND (is_main = 1 OR title LIKE ? OR purpose LIKE ? OR project_prefix LIKE ? OR cwd LIKE ?)"
                params.extend([like, like, like, like])
            # Ordering: Main Agent always #1 -> running/needs_approval pinned at top -> user pinned -> updated_at DESC
            sql += """
                ORDER BY
                    is_main DESC,
                    CASE status
                        WHEN 'running' THEN 0
                        WHEN 'needs_approval' THEN 1
                        WHEN 'waiting' THEN 2
                        WHEN 'queued' THEN 3
                        ELSE 4
                    END ASC,
                    pinned DESC,
                    CASE WHEN pinned = 1 THEN pin_order ELSE 0 END ASC,
                    updated_at DESC
                LIMIT ?
            """
            params.append(max(1, min(int(limit or 500), 2000)))
            rows = self._conn.execute(sql, params).fetchall()
            return [self._conv_from_row(r) for r in rows]

    def get_fleet_stats(self):
        with self._lock:
            rows = self._conn.execute(
                "SELECT cli_type, purpose, status, COUNT(*) AS cnt FROM conversations WHERE is_main = 0 AND is_side_chat = 0 AND is_bg_job = 0 GROUP BY cli_type, purpose, status"
            ).fetchall()
        by_cli = {k: {"total": 0, "running": 0, "waiting": 0, "done": 0, "error": 0} for k in CLI_PROFILES}
        by_purpose = {}
        total = 0
        running = 0
        waiting = 0
        for r in rows:
            c = r["cnt"]
            total += c
            ct = r["cli_type"] or "agy"
            if ct not in by_cli:
                if ct.startswith("w:"):
                    by_cli[ct] = {"total": 0, "running": 0, "waiting": 0, "done": 0, "error": 0}
                else:
                    ct = "agy"
            by_cli[ct]["total"] += c
            st = r["status"]
            if st in ("running", "queued", "needs_approval"):
                running += c
                by_cli[ct]["running"] += c
            elif st == "waiting":
                waiting += c
                by_cli[ct]["waiting"] += c
            elif st == "error":
                by_cli[ct]["error"] += c
            elif st in ("done", "idle"):
                by_cli[ct]["done"] += c
            p = r["purpose"] or "日常协作"
            entry = by_purpose.setdefault(p, {"total": 0, "running": 0, "waiting": 0})
            entry["total"] += c
            if st in ("running", "queued", "needs_approval"):
                entry["running"] += c
            elif st == "waiting":
                entry["waiting"] += c
        return {"total": total, "running": running, "waiting": waiting, "byCli": by_cli, "byPurpose": by_purpose}

    def get_conversation(self, conv_id):
        with self._lock:
            row = self._conn.execute(
                "SELECT * FROM conversations WHERE id = ?", (conv_id,)
            ).fetchone()
            return self._conv_from_row(row) if row else None

    def create_conversation(
        self,
        project_id=None,
        title="New Session",
        cli_type="agy",
        purpose="开发实现",
        project_prefix="",
        project_name=None,
        cwd="",
        parent_conv_id="",
        permission_mode="auto",
        model_id=None,
        thought_level="high",
        status="idle",
    ):
        cli_norm = normalize_cli_type(cli_type)
        purpose_norm = normalize_purpose(purpose)
        if permission_mode not in ("auto", "ask"):
            permission_mode = "auto"

        proj = self.get_project(project_id) if project_id else None
        if not proj and cwd:
            try:
                proj = self.add_project(cwd, prefix=project_prefix or None)
            except Exception:
                proj = None
        if not proj:
            projects = self.list_projects()
            proj = projects[0]

        effective_cwd = (cwd or "").strip() or proj["path"]
        # Only use prefix when explicitly specified (do not auto-fill from project/folder name)
        effective_prefix = (project_prefix or "").strip().strip("[]")

        formatted_title = format_prefixed_title(title, effective_prefix)
        effective_model = (model_id or "").strip() or default_model_for_cli(cli_norm)
        eff_proj_name = (
            (project_name or "").strip()
            if project_name is not None
            else (proj["name"] if (proj and proj.get("path") != DEFAULT_HOME and proj.get("name") not in ("Workspace (~)", "Code")) else "")
        )
        now = time.time()
        cid = str(uuid.uuid4())
        with self._lock:
            self._conn.execute(
                """
                INSERT INTO conversations(
                    id, project_id, is_main, cli_type, external_session_id,
                    title, purpose, project_prefix, project_name, cwd, parent_conv_id,
                    pinned, permission_mode, model_id, thought_level,
                    status, unread, usage_json, last_summary, created_at, updated_at
                ) VALUES (?, ?, 0, ?, '', ?, ?, ?, ?, ?, ?, 0, ?, ?, ?, ?, 0, '{}', '', ?, ?)
                """,
                (
                    cid,
                    proj["id"],
                    cli_norm,
                    formatted_title,
                    purpose_norm,
                    effective_prefix,
                    eff_proj_name,
                    effective_cwd,
                    parent_conv_id or "",
                    permission_mode,
                    effective_model,
                    thought_level or "high",
                    status or "idle",
                    now,
                    now,
                ),
            )
            self._conn.commit()
        return self.get_conversation(cid)

    def update_conversation(self, conv_id, **fields):
        conv = self.get_conversation(conv_id)
        if not conv:
            return None
        allowed = {
            "external_session_id",
            "acp_session_id",
            "cli_type",
            "title",
            "purpose",
            "project_prefix",
            "project_name",
            "project_id",
            "cwd",
            "pinned",
            "pin_order",
            "archived",
            "permission_mode",
            "model_id",
            "thought_level",
            "status",
            "unread",
            "usage",
            "last_summary",
            "updated_at",
        }
        sets = []
        vals = []
        if "acp_session_id" in fields and "external_session_id" not in fields:
            fields["external_session_id"] = fields.pop("acp_session_id")

        # Keep Main Agent pinned, unarchived & undeletable
        if conv["is_main"]:
            fields.pop("pinned", None)
            fields.pop("archived", None)
            fields.pop("purpose", None)

        if fields.get("archived"):
            fields["pinned"] = False
            fields["pin_order"] = 0
        elif fields.get("pinned") and not conv.get("pinned") and "pin_order" not in fields:
            with self._lock:
                min_row = self._conn.execute(
                    "SELECT MIN(pin_order) AS m FROM conversations WHERE pinned = 1 AND is_main = 0 AND is_side_chat = 0"
                ).fetchone()
            cur_min = int(min_row["m"]) if (min_row and min_row["m"] is not None) else 1
            fields["pin_order"] = cur_min - 1

        if "cli_type" in fields:
            fields["cli_type"] = normalize_cli_type(fields["cli_type"])
            # Reset external session id when switching CLI engine so a fresh thread starts on the new CLI
            if fields["cli_type"] != conv["cli_type"]:
                fields["external_session_id"] = ""
                if "model_id" not in fields:
                    fields["model_id"] = default_model_for_cli(fields["cli_type"])
        if "purpose" in fields:
            fields["purpose"] = normalize_purpose(fields["purpose"])
        if "project_prefix" in fields:
            fields["project_prefix"] = (fields["project_prefix"] or "").strip().strip("[]")[:24]
            if "title" not in fields and not conv["is_main"]:
                # Strip old prefix if any and apply new prefix
                raw_t = conv["title"]
                old_pref = conv.get("project_prefix") or ""
                if old_pref and raw_t.startswith(f"[{old_pref}] "):
                    raw_t = raw_t[len(old_pref) + 3 :]
                fields["title"] = format_prefixed_title(raw_t, fields["project_prefix"])

        for k, v in fields.items():
            if k not in allowed:
                continue
            if k in ("pinned", "archived", "unread"):
                v = 1 if v else 0
            elif k == "usage":
                k = "usage_json"
                v = json.dumps(v, ensure_ascii=False)
            sets.append(f"{k} = ?")
            vals.append(v)
        if not sets:
            return conv
        vals.append(conv_id)
        with self._lock:
            self._conn.execute(f"UPDATE conversations SET {', '.join(sets)} WHERE id = ?", vals)
            self._conn.commit()
        return self.get_conversation(conv_id)

    def reorder_pinned(self, conv_ids):
        ids = [str(cid).strip() for cid in (conv_ids or []) if str(cid).strip()]
        if not ids:
            return []
        with self._lock:
            for idx, cid in enumerate(ids, start=1):
                self._conn.execute(
                    "UPDATE conversations SET pin_order = ? WHERE id = ? AND is_main = 0 AND pinned = 1",
                    (idx, cid),
                )
            self._conn.commit()
        return ids

    def delete_conversation(self, conv_id):
        conv = self.get_conversation(conv_id)
        if not conv:
            return False
        if conv["is_main"]:
            raise PermissionError("主 Agent 不可删除")
        with self._lock:
            self._conn.execute("DELETE FROM conversations WHERE parent_conv_id = ? AND is_side_chat = 1", (conv_id,))
            self._conn.execute("DELETE FROM conversations WHERE id = ?", (conv_id,))
            self._conn.commit()
        return True

    def get_setting(self, key, default=None):
        with self._lock:
            row = self._conn.execute("SELECT value FROM app_settings WHERE key = ?", (key,)).fetchone()
            if not row:
                return default
            try:
                return json.loads(row["value"])
            except ValueError:
                return row["value"]

    def set_setting(self, key, value):
        with self._lock:
            self._conn.execute(
                "INSERT INTO app_settings(key, value) VALUES (?, ?) ON CONFLICT(key) DO UPDATE SET value = excluded.value",
                (key, json.dumps(value, ensure_ascii=False)),
            )
            self._conn.commit()
        return value

    def get_dot_dispatch_config(self):
        cfg = self.get_setting("dot_dispatch_config")
        if not isinstance(cfg, dict):
            cfg = {}
        cli_norm = normalize_cli_type(cfg.get("cli_type") or "agy")
        model_id = (cfg.get("model_id") or "").strip() or default_model_for_cli(cli_norm)
        thought = (cfg.get("thought_level") or "high").strip().lower()
        return {"cli_type": cli_norm, "model_id": model_id, "thought_level": thought}

    def set_dot_dispatch_config(self, cli_type=None, model_id=None, thought_level=None):
        cur = self.get_dot_dispatch_config()
        if cli_type is not None:
            new_cli = normalize_cli_type(cli_type)
            if new_cli != cur["cli_type"] and model_id is None:
                cur["model_id"] = default_model_for_cli(new_cli)
            cur["cli_type"] = new_cli
        if model_id is not None and str(model_id).strip():
            cur["model_id"] = str(model_id).strip()
        if thought_level is not None and str(thought_level).strip():
            cur["thought_level"] = str(thought_level).strip().lower()
        self.set_setting("dot_dispatch_config", cur)
        return cur

    def create_bg_job_conversation(
        self,
        title="后台任务",
        cli_type="agy",
        purpose="日常协作",
        cwd="",
        model_id=None,
        thought_level="high",
    ):
        cli_norm = normalize_cli_type(cli_type)
        purpose_norm = normalize_purpose(purpose)
        projects = self.list_projects()
        proj_id = projects[0]["id"]
        effective_cwd = (cwd or "").strip() or DEFAULT_HOME
        effective_model = (model_id or "").strip() or default_model_for_cli(cli_norm)
        now = time.time()
        cid = str(uuid.uuid4())
        with self._lock:
            self._conn.execute(
                """
                INSERT INTO conversations(
                    id, project_id, is_main, cli_type, external_session_id,
                    title, purpose, project_prefix, cwd, parent_conv_id,
                    pinned, pin_order, archived, is_side_chat, is_bg_job,
                    permission_mode, model_id, thought_level,
                    status, unread, usage_json, last_summary, created_at, updated_at
                ) VALUES (?, ?, 0, ?, '', ?, ?, '', ?, ?, 0, 0, 0, 0, 1, 'auto', ?, ?, 'running', 0, '{}', '', ?, ?)
                """,
                (cid, proj_id, cli_norm, title[:80], purpose_norm, effective_cwd, MAIN_CONV_ID, effective_model, thought_level or "high", now, now),
            )
            self._conn.commit()
        return self.get_conversation(cid)

    def promote_bg_job_to_session(self, conv_id):
        """Convert an invisible `is_bg_job=1` conversation into a normal visible Session."""
        now = time.time()
        with self._lock:
            row = self._conn.execute("SELECT id, is_bg_job FROM conversations WHERE id = ?", (conv_id,)).fetchone()
            if not row:
                return None
            if row["is_bg_job"]:
                self._conn.execute(
                    "UPDATE conversations SET is_bg_job = 0, updated_at = ? WHERE id = ?",
                    (now, conv_id),
                )
                self._conn.commit()
        return self.get_conversation(conv_id)

    def set_conversation_trigger_meta(self, conv_id, trigger_meta):
        if not conv_id or not isinstance(trigger_meta, dict):
            return
        with self._lock:
            self._conn.execute(
                "UPDATE conversations SET trigger_meta_json = ? WHERE id = ?",
                (json.dumps(trigger_meta, ensure_ascii=False), conv_id),
            )
            self._conn.commit()

    def list_recent_dot_task_results(self, limit=12):
        """Return recent completed DOT background job / sub-session report messages from Main Agent
        so the Task Inbox & Multi-Tab Artifact Reader stay populated across reloads & restarts.
        """
        with self._lock:
            rows = self._conn.execute(
                """
                SELECT id, blocks_json, source, meta_json, created_at
                FROM messages
                WHERE conversation_id = ? AND role = 'assistant'
                ORDER BY rowid DESC
                LIMIT 80
                """,
                (MAIN_CONV_ID,),
            ).fetchall()
        out = []
        seen_ids = set()
        for r in rows:
            try:
                meta = json.loads(r["meta_json"] or "{}")
            except ValueError:
                meta = {}
            if not isinstance(meta, dict):
                continue
            if meta.get("frontdesk"):
                continue
            kind = meta.get("kind") or ""
            if kind == "batch_digest":
                continue
            is_task_result = bool(
                meta.get("bg_job_id")
                or meta.get("linked_conv_id")
                or kind in ("session_callback", "session_error")
            )
            if not is_task_result:
                continue
            try:
                blocks = json.loads(r["blocks_json"] or "[]")
            except ValueError:
                blocks = []
            full_text = "\n\n".join(
                (b.get("text") or "").strip()
                for b in blocks
                if isinstance(b, dict) and b.get("type") == "text" and b.get("text")
            ).strip()
            if not full_text:
                continue
            item_id = str(meta.get("bg_job_id") or meta.get("linked_conv_id") or r["id"])
            if item_id in seen_ids:
                continue
            seen_ids.add(item_id)
            title = (
                meta.get("bg_job_title")
                or meta.get("linked_conv_title")
                or meta.get("title")
                or "后台任务"
            )
            title = re.sub(r"\s*·\s*(已完成|执行失败)$", "", str(title)).strip()
            tldr = (meta.get("tldr") or "").strip()
            if not tldr:
                # Extract crisp 2-3 lines for historical items too
                plain_lines = []
                for ln in full_text.splitlines():
                    s = ln.strip()
                    if not s or s.startswith("```") or s.startswith("|---"):
                        continue
                    s = re.sub(r"^#+\s*", "", s)
                    plain_lines.append(s)
                    if len(" ".join(plain_lines)) >= 210 or len(plain_lines) >= 3:
                        break
                tldr = "\n".join(plain_lines)[:260]
            out.append(
                {
                    "id": item_id,
                    "msg_id": r["id"],
                    "title": title[:80],
                    "emoji": meta.get("emoji") or ("⚠️" if (kind == "session_error" or meta.get("error")) else "✨"),
                    "cli_type": meta.get("cli_type") or "agy",
                    "elapsed": meta.get("elapsed") or 0,
                    "tool_count": meta.get("tool_count") or 0,
                    "is_bg_job": bool(meta.get("bg_job_id") and not meta.get("linked_conv_id")),
                    "linked_conv_id": meta.get("linked_conv_id") or "",
                    "trigger_msg_id": meta.get("trigger_msg_id") or "",
                    "trigger_preview": meta.get("trigger_preview") or "",
                    "tldr": tldr,
                    "full_text": full_text,
                    "ok": kind != "session_error" and not bool(meta.get("error")),
                    "created_at": r["created_at"],
                }
            )
            if len(out) >= limit:
                break
        return out

    def mark_message_read(self, msg_id, read_at=None):
        ts = float(read_at or time.time())
        with self._lock:
            row = self._conn.execute("SELECT meta_json FROM messages WHERE id = ?", (msg_id,)).fetchone()
            if not row:
                return None
            try:
                meta = json.loads(row["meta_json"] or "{}")
            except ValueError:
                meta = {}
            meta["read_at"] = ts
            self._conn.execute(
                "UPDATE messages SET meta_json = ? WHERE id = ?",
                (json.dumps(meta, ensure_ascii=False), msg_id),
            )
            self._conn.commit()
        return ts

    def get_side_chat(self, parent_conv_id):
        with self._lock:
            row = self._conn.execute(
                "SELECT * FROM conversations WHERE is_side_chat = 1 AND parent_conv_id = ? ORDER BY created_at DESC LIMIT 1",
                (parent_conv_id,),
            ).fetchone()
            return self._conv_from_row(row) if row else None

    def create_or_get_side_chat(self, parent_conv_id, reset=False):
        parent = self.get_conversation(parent_conv_id)
        if not parent:
            raise ValueError("Parent conversation not found")
        if parent.get("is_side_chat"):
            raise ValueError("侧边聊天不支持再嵌套侧边聊天")
        if not reset:
            existing = self.get_side_chat(parent_conv_id)
            if existing:
                return existing
        now = time.time()
        cid = str(uuid.uuid4())
        cli_norm = normalize_cli_type(parent.get("cli_type") or "agy")
        model_id = (parent.get("model_id") or "").strip() or default_model_for_cli(cli_norm)
        thought = (parent.get("thought_level") or "high").strip()
        if parent.get("is_main"):
            cli_norm = "agy"
            model_id = "gemini-helium"
            thought = "high"
        cwd = (parent.get("cwd") or DEFAULT_HOME).strip()
        title = f"侧边追问 · {(parent.get('title') or '会话')[:36]}"
        with self._lock:
            if reset:
                self._conn.execute(
                    "DELETE FROM conversations WHERE is_side_chat = 1 AND parent_conv_id = ?",
                    (parent_conv_id,),
                )
            self._conn.execute(
                """
                INSERT INTO conversations(
                    id, project_id, is_main, cli_type, external_session_id,
                    title, purpose, project_prefix, cwd, parent_conv_id,
                    pinned, archived, is_side_chat, permission_mode, model_id, thought_level,
                    status, unread, usage_json, last_summary, created_at, updated_at
                ) VALUES (?, ?, 0, ?, '', ?, '侧边追问', '', ?, ?, 0, 0, 1, 'auto', ?, ?, 'idle', 0, '{}', '', ?, ?)
                """,
                (cid, parent["project_id"], cli_norm, title, cwd, parent_conv_id, model_id, thought, now, now),
            )
            self._conn.commit()
        return self.get_conversation(cid)

    def build_parent_context_excerpt(self, parent_conv_id, max_msgs=8, max_chars=3600):
        """Compact read-only excerpt of recent parent conversation turns for side chat grounding."""
        msgs, _, _, _ = self.list_messages_page(parent_conv_id, limit=max_msgs)
        if not msgs:
            return ""
        lines = []
        total = 0
        for m in msgs:
            role_label = "用户" if m.get("role") == "user" else "助手"
            txt = "\n".join(
                (b.get("text") or "").strip()
                for b in (m.get("blocks") or [])
                if b.get("type") == "text" and b.get("text")
            ).strip()
            if not txt:
                continue
            if len(txt) > 900:
                txt = txt[:900] + "…(截断)"
            entry = f"[{role_label}]: {txt}"
            if total + len(entry) > max_chars and lines:
                break
            lines.append(entry)
            total += len(entry)
        return "\n\n".join(lines)

    def upsert_native_conversation(self, item):
        """Upsert a conversation discovered from one of the 4 native CLI stores."""
        cli_type = normalize_cli_type(item.get("cli_type"))
        ext_id = (item.get("external_session_id") or "").strip()
        if not ext_id:
            return None
        with self._lock:
            existing = self._conn.execute(
                "SELECT * FROM conversations WHERE cli_type = ? AND external_session_id = ? LIMIT 1",
                (cli_type, ext_id),
            ).fetchone()
            ts = float(item.get("updated_at") or time.time())
            if existing:
                # Only update updated_at / status if native CLI has newer activity; always sync Botmux & native project_name
                new_purpose = normalize_purpose(item.get("purpose") or existing["purpose"])
                new_pname = (item.get("project_name") or "").strip()
                if new_purpose == "Botmux" and existing["purpose"] != "Botmux":
                    self._conn.execute("UPDATE conversations SET purpose = 'Botmux' WHERE id = ?", (existing["id"],))
                    self._conn.commit()
                if new_pname and (existing["project_name"] or "") != new_pname:
                    self._conn.execute("UPDATE conversations SET project_name = ? WHERE id = ?", (new_pname, existing["id"]))
                    self._conn.commit()
                # Refresh title when synced native CLI supplies a cleaner summarized title (e.g. Codex Desktop `name`)
                inc_title = (item.get("title") or "").strip()
                cur_title = (existing["title"] or "").strip()
                if inc_title and inc_title != cur_title and (
                    (existing["last_summary"] or "") in ("", "[SYNCED]")
                    or cur_title in ("Codex Session", "New Session", "Antigravity Session")
                    or cur_title.startswith("# Response annotations")
                    or cur_title.startswith("# Files mentioned")
                ):
                    new_fmt_title = format_prefixed_title(inc_title, existing["project_prefix"] or item.get("project_prefix") or "")
                    if new_fmt_title and new_fmt_title != cur_title:
                        self._conn.execute("UPDATE conversations SET title = ? WHERE id = ?", (new_fmt_title, existing["id"]))
                        self._conn.commit()
                if ts > float(existing["updated_at"] or 0) + 1.0:
                    self._conn.execute(
                        "UPDATE conversations SET updated_at = ?, last_summary = CASE WHEN last_summary = '' THEN '[SYNCED]' ELSE last_summary END WHERE id = ?",
                        (ts, existing["id"]),
                    )
                    self._conn.commit()
                return self.get_conversation(existing["id"])

            projects = self.list_projects()
            proj_id = projects[0]["id"]
            cwd = (item.get("cwd") or DEFAULT_HOME).strip()
            prefix = (item.get("project_prefix") or "").strip().strip("[]")[:24]
            pname = (item.get("project_name") or "").strip()[:80]
            title = format_prefixed_title(item.get("title") or "Native Session", prefix)
            purpose = normalize_purpose(item.get("purpose") or "开发实现")
            model_id = (item.get("model_id") or "").strip() or default_model_for_cli(cli_type)
            effort = (item.get("thought_level") or "high").strip()
            status = item.get("status") or "done"
            created_at = float(item.get("created_at") or ts)
            cid = str(uuid.uuid4())
            self._conn.execute(
                """
                INSERT INTO conversations(
                    id, project_id, is_main, cli_type, external_session_id,
                    title, purpose, project_prefix, project_name, cwd, parent_conv_id,
                    pinned, permission_mode, model_id, thought_level,
                    status, unread, usage_json, last_summary, created_at, updated_at
                ) VALUES (?, ?, 0, ?, ?, ?, ?, ?, ?, ?, '', 0, 'auto', ?, ?, ?, 0, '{}', '[SYNCED]', ?, ?)
                """,
                (cid, proj_id, cli_type, ext_id, title, purpose, prefix, pname, cwd, model_id, effort, status, created_at, ts),
            )
            self._conn.commit()
            return self.get_conversation(cid)

    def seed_native_messages(self, conv_id, native_msgs, replace=False):
        """Cache messages loaded from native CLI store into Studio SQLite.
        Preserves unchanged prefix rows (stable id + rowid) on incremental replace so live UI
        pagination cursors and message IDs never churn or duplicate.
        """
        if not native_msgs:
            return 0
        now = time.time()
        normalized = []
        for idx, m in enumerate(native_msgs):
            role = m.get("role") or "assistant"
            blocks = m.get("blocks") or []
            if not blocks:
                continue
            ts = float(m.get("created_at") or (now - (len(native_msgs) - idx)))
            bjson = json.dumps(blocks, ensure_ascii=False)
            det_id = str(uuid.uuid5(uuid.NAMESPACE_URL, f"miko-native:{conv_id}:{len(normalized)}:{role}:{int(ts)}"))
            normalized.append((det_id, role, bjson, ts))
        if not normalized:
            return 0

        with self._lock:
            existing = self._conn.execute(
                "SELECT rowid, id, role, blocks_json, created_at FROM messages WHERE conversation_id = ? ORDER BY rowid ASC",
                (conv_id,),
            ).fetchall()
            if not replace and existing:
                return 0

            # Keep exact matching prefix intact (preserving original rowids & IDs!)
            common = 0
            limit = min(len(existing), len(normalized))
            while common < limit:
                ex = existing[common]
                det_id, role, bjson, ts = normalized[common]
                if ex["role"] == role and ex["blocks_json"] == bjson and abs(float(ex["created_at"] or 0) - ts) < 0.001:
                    common += 1
                else:
                    break

            if common == len(existing) and common == len(normalized):
                return 0

            if common < len(existing):
                cut_rowid = existing[common]["rowid"]
                self._conn.execute(
                    "DELETE FROM messages WHERE conversation_id = ? AND rowid >= ?",
                    (conv_id, cut_rowid),
                )

            inserted = 0
            for det_id, role, bjson, ts in normalized[common:]:
                self._conn.execute(
                    "INSERT INTO messages(id, conversation_id, role, source, blocks_json, meta_json, created_at, acp_message_id) VALUES (?, ?, ?, 'chat', ?, '{}', ?, '')",
                    (det_id, conv_id, role, bjson, ts),
                )
                inserted += 1
            self._conn.commit()
            return inserted

    def clear_demo_sessions(self):
        with self._lock:
            cur = self._conn.execute(
                "DELETE FROM conversations WHERE is_main = 0 AND last_summary LIKE '[DEMO-FLEET]%'"
            )
            self._conn.execute("DELETE FROM todos WHERE source = 'demo_fleet'")
            self._conn.commit()
        self._sync_todo_markdown()
        return cur.rowcount

    def seed_demo_fleet(self, count=120):
        """Seed N realistic multi-project, 4-CLI concurrent sessions to demonstrate scale without chaos."""
        count = max(10, min(int(count), 300))
        projects = self.list_projects()
        default_pid = projects[0]["id"]
        now = time.time()
        code_dir = get_default_code_dir()
        prefixes = [
            ("Backend", str(code_dir / "backend-service")),
            ("Miko", str(code_dir / "miko")),
            ("Research", str(code_dir / "research-lab")),
            ("Frontend", str(code_dir / "web-client")),
            ("Infra", str(code_dir / "infra-ops")),
        ]
        purposes = ["开发实现", "调研分析", "问题排查", "代码评审", "文档与纪要", "自动化巡检"]
        clis = ["agy", "agy-ark", "codex", "codex-ark"]
        task_templates = [
            "并发限流与幂等重试压测 #{i}",
            "检索最新 arXiv 视频生成论文 #{i}",
            "排查线上超时与 TLS 日志归因 #{i}",
            "多 Pod 状态同步与锁竞争 Review #{i}",
            "整理飞书群聊决策与接口变更纪要 #{i}",
            "追踪 GitHub 开源 Agent 框架新特性 #{i}",
        ]
        created = 0
        with self._lock:
            for i in range(1, count + 1):
                pref, cwd = prefixes[i % len(prefixes)]
                purpose = purposes[i % len(purposes)]
                cli = clis[i % len(clis)]
                tpl = task_templates[i % len(task_templates)]
                title = format_prefixed_title(tpl.format(i=i), pref)
                # First 12 are actively running so pinned-on-top sorting is immediately visible across all 4 CLIs
                status = "running" if i <= 12 else ("error" if i % 29 == 0 else "done")
                ts = now - (i * 17)
                cid = str(uuid.uuid4())
                self._conn.execute(
                    """
                    INSERT INTO conversations(
                        id, project_id, is_main, cli_type, external_session_id,
                        title, purpose, project_prefix, cwd, parent_conv_id,
                        pinned, permission_mode, model_id, thought_level,
                        status, unread, usage_json, last_summary, created_at, updated_at
                    ) VALUES (?, ?, 0, ?, '', ?, ?, ?, ?, ?, 0, 'auto', ?, 'high', ?, 0, '{}', ?, ?, ?)
                    """,
                    (
                        cid,
                        default_pid,
                        cli,
                        title,
                        purpose,
                        pref,
                        cwd,
                        MAIN_CONV_ID,
                        default_model_for_cli(cli),
                        status,
                        f"[DEMO-FLEET] 压测示例 Session ({cli} · {purpose})",
                        ts,
                        ts,
                    ),
                )
                created += 1
            self._conn.commit()
        return created

    # ---------- Messages ----------
    def list_messages(self, conv_id):
        with self._lock:
            rows = self._conn.execute(
                "SELECT rowid, id, conversation_id, role, source, blocks_json, meta_json, created_at, acp_message_id "
                "FROM messages WHERE conversation_id = ? ORDER BY created_at ASC, rowid ASC",
                (conv_id,),
            ).fetchall()
            return [self._msg_from_row(r) for r in rows]

    def _msg_from_row(self, r):
        try:
            blocks = json.loads(r["blocks_json"])
        except ValueError:
            blocks = []
        try:
            meta = json.loads(r["meta_json"] or "{}")
        except ValueError:
            meta = {}
        return {
            "rowid": r["rowid"],
            "id": r["id"],
            "conversation_id": r["conversation_id"],
            "role": r["role"],
            "source": r["source"] or "chat",
            "blocks": blocks,
            "meta": meta,
            "created_at": r["created_at"],
            "acp_message_id": r["acp_message_id"] or "",
        }

    def list_messages_page(self, conv_id, limit=40, before_rowid=None):
        limit = max(1, min(int(limit or 40), 200))
        with self._lock:
            total_row = self._conn.execute(
                "SELECT COUNT(*) AS cnt FROM messages WHERE conversation_id = ?",
                (conv_id,),
            ).fetchone()
            total_count = int(total_row["cnt"]) if total_row else 0
            if before_rowid is not None:
                rows = self._conn.execute(
                    "SELECT rowid, id, conversation_id, role, source, blocks_json, meta_json, created_at, acp_message_id "
                    "FROM messages WHERE conversation_id = ? AND rowid < ? ORDER BY rowid DESC LIMIT ?",
                    (conv_id, int(before_rowid), limit + 1),
                ).fetchall()
            else:
                rows = self._conn.execute(
                    "SELECT rowid, id, conversation_id, role, source, blocks_json, meta_json, created_at, acp_message_id "
                    "FROM messages WHERE conversation_id = ? ORDER BY rowid DESC LIMIT ?",
                    (conv_id, limit + 1),
                ).fetchall()
            has_more = len(rows) > limit
            rows = list(reversed(rows[:limit]))
            out = [self._msg_from_row(r) for r in rows]
            oldest_cursor = out[0]["rowid"] if out else None
            return out, has_more, oldest_cursor, total_count

    def add_message(self, conv_id, role, blocks, acp_message_id="", source="chat", meta=None):
        mid = str(uuid.uuid4())
        now = time.time()
        meta_obj = meta or {}
        with self._lock:
            cur = self._conn.execute(
                "INSERT INTO messages(id, conversation_id, role, source, blocks_json, meta_json, created_at, acp_message_id) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    mid,
                    conv_id,
                    role,
                    source or "chat",
                    json.dumps(blocks, ensure_ascii=False),
                    json.dumps(meta_obj, ensure_ascii=False),
                    now,
                    acp_message_id or "",
                ),
            )
            rowid = cur.lastrowid
            if role == "user":
                self._conn.execute("UPDATE conversations SET updated_at = ?, archived = 0 WHERE id = ?", (now, conv_id))
            else:
                self._conn.execute("UPDATE conversations SET updated_at = ? WHERE id = ?", (now, conv_id))
            self._conn.commit()
        return {
            "rowid": rowid,
            "id": mid,
            "conversation_id": conv_id,
            "role": role,
            "source": source or "chat",
            "blocks": blocks,
            "meta": meta_obj,
            "created_at": now,
            "acp_message_id": acp_message_id or "",
        }

    def update_message_meta(self, msg_id, meta_patch):
        if not msg_id or not meta_patch:
            return None
        with self._lock:
            row = self._conn.execute(
                "SELECT meta_json FROM messages WHERE id = ?", (msg_id,)
            ).fetchone()
            if not row:
                return None
            try:
                meta = json.loads(row["meta_json"] or "{}")
                if not isinstance(meta, dict):
                    meta = {}
            except ValueError:
                meta = {}
            meta.update(meta_patch)
            self._conn.execute(
                "UPDATE messages SET meta_json = ? WHERE id = ?",
                (json.dumps(meta, ensure_ascii=False), msg_id),
            )
            self._conn.commit()
            return meta

    def toggle_message_reaction(self, msg_id, emoji):
        clean = (emoji or "").strip()
        if not msg_id or not clean or len(clean) > 12:
            return None, []
        with self._lock:
            row = self._conn.execute(
                "SELECT conversation_id, meta_json FROM messages WHERE id = ?", (msg_id,)
            ).fetchone()
            if not row:
                return None, []
            conv_id = row["conversation_id"]
            try:
                meta = json.loads(row["meta_json"] or "{}")
                if not isinstance(meta, dict):
                    meta = {}
            except ValueError:
                meta = {}
            reactions = list(meta.get("reactions") or [])
            if clean in reactions:
                reactions = [r for r in reactions if r != clean]
            else:
                reactions.append(clean)
            meta["reactions"] = reactions
            self._conn.execute(
                "UPDATE messages SET meta_json = ? WHERE id = ?",
                (json.dumps(meta, ensure_ascii=False), msg_id),
            )
            self._conn.commit()
            return conv_id, reactions

    # ---------- Unified TODO ----------
    def list_todos(self, status=None):
        with self._lock:
            if status and status != "all":
                rows = self._conn.execute(
                    "SELECT * FROM todos WHERE status = ? ORDER BY updated_at DESC", (status,)
                ).fetchall()
            else:
                rows = self._conn.execute(
                    """
                    SELECT * FROM todos
                    ORDER BY
                        CASE status
                            WHEN 'in_progress' THEN 0
                            WHEN 'waiting' THEN 1
                            WHEN 'todo' THEN 2
                            WHEN 'error' THEN 3
                            ELSE 4
                        END ASC,
                        updated_at DESC
                    """
                ).fetchall()
            return [dict(r) for r in rows]

    def get_todo(self, todo_id):
        with self._lock:
            row = self._conn.execute("SELECT * FROM todos WHERE id = ?", (todo_id,)).fetchone()
            return dict(row) if row else None

    def get_todo_by_conv(self, conv_id):
        with self._lock:
            row = self._conn.execute(
                "SELECT * FROM todos WHERE linked_conv_id = ? ORDER BY updated_at DESC LIMIT 1",
                (conv_id,),
            ).fetchone()
            return dict(row) if row else None

    def create_todo(
        self,
        title,
        purpose="开发实现",
        project_prefix="",
        cli_type="agy",
        linked_conv_id="",
        cwd="",
        status="todo",
        progress=0,
        priority="normal",
        source="manual",
        summary="",
    ):
        tid = str(uuid.uuid4())
        now = time.time()
        with self._lock:
            self._conn.execute(
                """
                INSERT INTO todos(
                    id, title, purpose, project_prefix, cli_type, linked_conv_id,
                    cwd, status, progress, priority, source, summary, created_at, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    tid,
                    (title or "Untitled Task").strip()[:140],
                    normalize_purpose(purpose),
                    (project_prefix or "").strip().strip("[]")[:24],
                    normalize_cli_type(cli_type),
                    linked_conv_id or "",
                    cwd or "",
                    status if status in ("todo", "in_progress", "waiting", "done", "error") else "todo",
                    max(0, min(100, int(progress or 0))),
                    priority if priority in ("high", "normal", "low") else "normal",
                    source or "manual",
                    (summary or "")[:1000],
                    now,
                    now,
                ),
            )
            self._conn.commit()
        self._sync_todo_markdown()
        return self.get_todo(tid)

    def update_todo(self, todo_id, **fields):
        allowed = {
            "title",
            "purpose",
            "project_prefix",
            "cli_type",
            "linked_conv_id",
            "cwd",
            "status",
            "progress",
            "priority",
            "summary",
        }
        sets, vals = [], []
        for k, v in fields.items():
            if k not in allowed:
                continue
            if k == "progress":
                v = max(0, min(100, int(v)))
            elif k == "cli_type":
                v = normalize_cli_type(v)
            elif k == "purpose":
                v = normalize_purpose(v)
            sets.append(f"{k} = ?")
            vals.append(v)
        if not sets:
            return self.get_todo(todo_id)
        sets.append("updated_at = ?")
        vals.append(time.time())
        vals.append(todo_id)
        with self._lock:
            self._conn.execute(f"UPDATE todos SET {', '.join(sets)} WHERE id = ?", vals)
            self._conn.commit()
        self._sync_todo_markdown()
        return self.get_todo(todo_id)

    def delete_todo(self, todo_id):
        with self._lock:
            self._conn.execute("DELETE FROM todos WHERE id = ?", (todo_id,))
            self._conn.commit()
        self._sync_todo_markdown()
        return True

    def get_todo_markdown(self):
        if not self.todo_md_path.exists():
            self._sync_todo_markdown()
        return self.todo_md_path.read_text(encoding="utf-8", errors="replace")

    def _sync_todo_markdown(self):
        todos = self.list_todos()
        now_str = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
        lines = [
            "# Personal Agent 统一 TODO 与任务进度总览",
            "",
            f"> 自动同步时间：{now_str} | 总任务数：{len(todos)} | 进行中：{sum(1 for t in todos if t['status'] == 'in_progress')} | 已完成：{sum(1 for t in todos if t['status'] == 'done')}",
            "",
        ]
        sections = [
            ("in_progress", "## 进行中 (In Progress)"),
            ("waiting", "## 待确认 / 等待 (Waiting)"),
            ("todo", "## 待办队列 (To Do)"),
            ("error", "## 异常 / 阻塞 (Error)"),
            ("done", "## 已完成 (Done)"),
        ]
        for st, heading in sections:
            group = [t for t in todos if t["status"] == st]
            if not group:
                continue
            lines.append(heading)
            lines.append("")
            for t in group:
                box = "x" if st == "done" else " "
                pref = f"`[{t['project_prefix']}]` " if t["project_prefix"] else ""
                cli_tag = f"`{t['cli_type']}`"
                prog = f"{t['progress']}%"
                lines.append(f"- [{box}] {pref}**{t['title']}** ({t['purpose']} · {cli_tag} · {prog})")
                if t.get("summary"):
                    lines.append(f"  - 进展：{t['summary'].splitlines()[0][:200]}")
                if t.get("cwd"):
                    lines.append(f"  - 目录：`{t['cwd']}`")
            lines.append("")
        if not todos:
            lines.append("_暂无任务。在主 Agent 对话中派发任务或右侧新建待办即可自动记录。_")
            lines.append("")
        try:
            self.todo_md_path.parent.mkdir(parents=True, exist_ok=True)
            self.todo_md_path.write_text("\n".join(lines), encoding="utf-8")
        except OSError:
            pass

    # ---------- Proactive Radar Watches ----------
    def list_watches(self):
        with self._lock:
            rows = self._conn.execute("SELECT * FROM watches ORDER BY created_at ASC").fetchall()
            out = []
            for r in rows:
                d = dict(r)
                d["enabled"] = bool(d["enabled"])
                out.append(d)
            return out

    def add_watch(self, topic, kind="arxiv", query="", interval_min=120):
        wid = str(uuid.uuid4())
        now = time.time()
        kind = kind if kind in ("arxiv", "github", "hn", "question") else "arxiv"
        q = (query or topic or "").strip()
        if not q:
            raise ValueError("Watch query cannot be empty")
        with self._lock:
            self._conn.execute(
                "INSERT INTO watches(id, topic, kind, query, interval_min, enabled, last_checked_at, last_hit_at, created_at) VALUES (?, ?, ?, ?, ?, 1, 0, 0, ?)",
                (wid, (topic or q)[:100], kind, q[:300], max(5, int(interval_min or 120)), now),
            )
            self._conn.commit()
        with self._lock:
            row = self._conn.execute("SELECT * FROM watches WHERE id = ?", (wid,)).fetchone()
            d = dict(row)
            d["enabled"] = bool(d["enabled"])
            return d

    def update_watch(self, watch_id, **fields):
        allowed = {"topic", "kind", "query", "interval_min", "enabled", "last_checked_at", "last_hit_at"}
        sets, vals = [], []
        for k, v in fields.items():
            if k not in allowed:
                continue
            if k == "enabled":
                v = 1 if v else 0
            elif k == "interval_min":
                v = max(5, min(int(v or 120), 10080))
            sets.append(f"{k} = ?")
            vals.append(v)
        if not sets:
            return None
        vals.append(watch_id)
        with self._lock:
            self._conn.execute(f"UPDATE watches SET {', '.join(sets)} WHERE id = ?", vals)
            self._conn.commit()
            row = self._conn.execute("SELECT * FROM watches WHERE id = ?", (watch_id,)).fetchone()
            if not row:
                return None
            d = dict(row)
            d["enabled"] = bool(d["enabled"])
            return d

    def delete_watch(self, watch_id):
        with self._lock:
            self._conn.execute("DELETE FROM watches WHERE id = ?", (watch_id,))
            self._conn.commit()

    def is_radar_seen(self, item_key):
        with self._lock:
            row = self._conn.execute("SELECT 1 FROM radar_seen WHERE item_key = ?", (item_key,)).fetchone()
            return row is not None

    def mark_radar_seen(self, item_key, watch_id, title, url, source, summary=""):
        with self._lock:
            self._conn.execute(
                "INSERT OR IGNORE INTO radar_seen(item_key, watch_id, title, url, source, summary, discovered_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
                (item_key, watch_id, title[:200], url[:500], source[:60], summary[:600], time.time()),
            )
            self._conn.commit()

    def list_radar_recent(self, limit=30):
        with self._lock:
            rows = self._conn.execute(
                "SELECT * FROM radar_seen ORDER BY discovered_at DESC LIMIT ?",
                (max(1, min(int(limit), 100)),),
            ).fetchall()
            return [dict(r) for r in rows]

    # ---------- Feishu Messages ----------
    def upsert_feishu_messages(self, items):
        added = 0
        now = time.time()
        with self._lock:
            for it in items:
                mid = str(it.get("message_id") or "").strip()
                if not mid:
                    continue
                cur = self._conn.execute(
                    """
                    INSERT OR IGNORE INTO feishu_messages(
                        message_id, chat_id, chat_name, sender_name, content,
                        create_time, recorded_at, linked_todo_id, raw_json
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, '', ?)
                    """,
                    (
                        mid,
                        str(it.get("chat_id") or ""),
                        str(it.get("chat_name") or "")[:120],
                        str(it.get("sender_name") or "")[:80],
                        str(it.get("content") or "")[:4000],
                        str(it.get("create_time") or ""),
                        now,
                        json.dumps(it.get("raw") or {}, ensure_ascii=False)[:8000],
                    ),
                )
                if cur.rowcount > 0:
                    added += 1
            self._conn.commit()
        return added

    def list_feishu_messages(self, limit=60, q=""):
        with self._lock:
            if q:
                like = f"%{q.strip()}%"
                rows = self._conn.execute(
                    "SELECT * FROM feishu_messages WHERE content LIKE ? OR chat_name LIKE ? OR sender_name LIKE ? ORDER BY recorded_at DESC LIMIT ?",
                    (like, like, like, max(1, min(int(limit), 200))),
                ).fetchall()
            else:
                rows = self._conn.execute(
                    "SELECT * FROM feishu_messages ORDER BY recorded_at DESC LIMIT ?",
                    (max(1, min(int(limit), 200)),),
                ).fetchall()
            return [dict(r) for r in rows]

    def link_feishu_todo(self, message_id, todo_id):
        with self._lock:
            self._conn.execute(
                "UPDATE feishu_messages SET linked_todo_id = ? WHERE message_id = ?",
                (todo_id, message_id),
            )
            self._conn.commit()

    # ---------- Worker Nodes & Remote Jobs ----------
    def _row_to_worker_node(self, row):
        if not row:
            return None
        d = dict(row)
        try:
            d["capabilities"] = json.loads(d.pop("capabilities_json", "{}") or "{}")
        except Exception:
            d["capabilities"] = {}
        d["revoked"] = bool(d.get("revoked"))
        d.pop("token_hash", None)
        return d

    def create_worker_node(self, name, token_hash, token_prefix):
        nid = f"node-{uuid.uuid4().hex[:8]}"
        now = time.time()
        clean_name = re.sub(r"[^a-zA-Z0-9._\-\u4e00-\u9fff ]+", "", (name or "").strip())[:64] or nid
        with self._lock:
            self._conn.execute(
                """
                INSERT INTO worker_nodes(
                    id, name, token_hash, token_prefix, status, platform, arch, hostname,
                    policy, capabilities_json, last_seen_at, created_at, revoked
                ) VALUES (?, ?, ?, ?, 'offline', '', '', '', 'allowlist', '{}', 0, ?, 0)
                """,
                (nid, clean_name, token_hash, token_prefix[:24], now),
            )
            self._conn.commit()
            row = self._conn.execute("SELECT * FROM worker_nodes WHERE id = ?", (nid,)).fetchone()
            return self._row_to_worker_node(row)

    def get_worker_node_by_token_hash(self, token_hash):
        with self._lock:
            row = self._conn.execute(
                "SELECT * FROM worker_nodes WHERE token_hash = ? AND revoked = 0",
                (token_hash,),
            ).fetchone()
            return self._row_to_worker_node(row)

    def get_worker_node(self, node_id_or_name):
        key = (node_id_or_name or "").strip()
        if not key:
            return None
        with self._lock:
            row = self._conn.execute(
                "SELECT * FROM worker_nodes WHERE id = ? AND revoked = 0",
                (key,),
            ).fetchone()
            if not row:
                row = self._conn.execute(
                    "SELECT * FROM worker_nodes WHERE LOWER(name) = LOWER(?) AND revoked = 0 ORDER BY last_seen_at DESC LIMIT 1",
                    (key,),
                ).fetchone()
            return self._row_to_worker_node(row)

    def list_worker_nodes(self, include_revoked=False):
        with self._lock:
            if include_revoked:
                rows = self._conn.execute(
                    "SELECT * FROM worker_nodes ORDER BY created_at DESC"
                ).fetchall()
            else:
                rows = self._conn.execute(
                    "SELECT * FROM worker_nodes WHERE revoked = 0 ORDER BY (status = 'online') DESC, last_seen_at DESC, created_at DESC"
                ).fetchall()
            return [self._row_to_worker_node(r) for r in rows]

    def update_worker_node(self, node_id, **fields):
        allowed = {"name", "status", "platform", "arch", "hostname", "policy", "capabilities", "last_seen_at", "revoked"}
        sets, vals = [], []
        for k, v in fields.items():
            if k not in allowed:
                continue
            if k == "capabilities":
                sets.append("capabilities_json = ?")
                vals.append(json.dumps(v or {}, ensure_ascii=False)[:65536])
            elif k == "revoked":
                sets.append("revoked = ?")
                vals.append(1 if v else 0)
            else:
                sets.append(f"{k} = ?")
                vals.append(v)
        if not sets:
            return self.get_worker_node(node_id)
        vals.append(node_id)
        with self._lock:
            self._conn.execute(f"UPDATE worker_nodes SET {', '.join(sets)} WHERE id = ?", vals)
            self._conn.commit()
            row = self._conn.execute("SELECT * FROM worker_nodes WHERE id = ?", (node_id,)).fetchone()
            return self._row_to_worker_node(row)

    def _row_to_worker_job(self, row):
        if not row:
            return None
        d = dict(row)
        try:
            d["payload"] = json.loads(d.pop("payload_json", "{}") or "{}")
        except Exception:
            d["payload"] = {}
        return d

    def create_worker_job(self, node_id, kind, payload):
        jid = f"wjob-{uuid.uuid4().hex[:10]}"
        now = time.time()
        safe_payload = dict(payload or {})
        if "content_b64" in safe_payload:
            raw_b64 = safe_payload.get("content_b64") or ""
            safe_payload["content_b64"] = f"<base64:{len(raw_b64)} chars>"
        with self._lock:
            self._conn.execute(
                """
                INSERT INTO worker_jobs(
                    id, node_id, kind, payload_json, status, exit_code, stdout, stderr, error,
                    duration_ms, created_at, started_at, finished_at
                ) VALUES (?, ?, ?, ?, 'queued', NULL, '', '', '', 0, ?, 0, 0)
                """,
                (jid, node_id, kind, json.dumps(safe_payload, ensure_ascii=False)[:16384], now),
            )
            self._conn.commit()
            row = self._conn.execute("SELECT * FROM worker_jobs WHERE id = ?", (jid,)).fetchone()
            return self._row_to_worker_job(row)

    def update_worker_job(self, job_id, **fields):
        allowed = {"status", "exit_code", "stdout", "stderr", "error", "duration_ms", "started_at", "finished_at"}
        sets, vals = [], []
        for k, v in fields.items():
            if k not in allowed:
                continue
            if k in ("stdout", "stderr") and isinstance(v, str) and len(v) > 512 * 1024:
                v = v[: 512 * 1024] + "\n... [truncated]"
            sets.append(f"{k} = ?")
            vals.append(v)
        if not sets:
            return self.get_worker_job(job_id)
        vals.append(job_id)
        with self._lock:
            self._conn.execute(f"UPDATE worker_jobs SET {', '.join(sets)} WHERE id = ?", vals)
            self._conn.commit()
            row = self._conn.execute("SELECT * FROM worker_jobs WHERE id = ?", (job_id,)).fetchone()
            return self._row_to_worker_job(row)

    def get_worker_job(self, job_id):
        with self._lock:
            row = self._conn.execute("SELECT * FROM worker_jobs WHERE id = ?", (job_id,)).fetchone()
            return self._row_to_worker_job(row)

    def list_worker_jobs(self, node_id="", limit=30):
        lim = max(1, min(int(limit or 30), 200))
        with self._lock:
            if node_id:
                rows = self._conn.execute(
                    "SELECT * FROM worker_jobs WHERE node_id = ? ORDER BY created_at DESC LIMIT ?",
                    (node_id, lim),
                ).fetchall()
            else:
                rows = self._conn.execute(
                    "SELECT * FROM worker_jobs ORDER BY created_at DESC LIMIT ?",
                    (lim,),
                ).fetchall()
            return [self._row_to_worker_job(r) for r in rows]

    # ---------- Linked External Issues (GitHub / GitLab / Linear / Jira / Meego) ----------
    def _row_to_issue(self, row):
        if not row:
            return None
        d = dict(row)
        try:
            d["labels"] = json.loads(d.pop("labels_json", "[]") or "[]")
        except Exception:
            d["labels"] = []
        return d

    def upsert_issue(self, item):
        now = time.time()
        provider = (item.get("provider") or "manual").strip().lower()
        ext_id = (item.get("external_id") or item.get("url") or item.get("issue_key") or "").strip()
        issue_key = (item.get("issue_key") or "").strip()
        repo = (item.get("repo") or "").strip()
        title = (item.get("title") or issue_key or "Untitled Issue").strip()[:220]
        description = (item.get("description") or "").strip()[:12000]
        url = (item.get("url") or "").strip()
        state = (item.get("state") or "open").strip().lower()
        labels = item.get("labels") if isinstance(item.get("labels"), list) else []
        assignee = (item.get("assignee") or "").strip()[:120]
        cwd = (item.get("cwd") or "").strip()

        with self._lock:
            existing = None
            if ext_id:
                existing = self._conn.execute(
                    "SELECT * FROM linked_issues WHERE provider = ? AND external_id = ? LIMIT 1",
                    (provider, ext_id),
                ).fetchone()
            if not existing and url:
                existing = self._conn.execute(
                    "SELECT * FROM linked_issues WHERE url = ? LIMIT 1",
                    (url,),
                ).fetchone()

            if existing:
                iid = existing["id"]
                self._conn.execute(
                    """
                    UPDATE linked_issues
                    SET issue_key = ?, repo = ?, title = ?, description = ?, url = ?,
                        state = ?, labels_json = ?, assignee = ?,
                        cwd = CASE WHEN ? != '' THEN ? ELSE cwd END,
                        last_synced_at = ?, updated_at = ?
                    WHERE id = ?
                    """,
                    (
                        issue_key or existing["issue_key"],
                        repo or existing["repo"],
                        title,
                        description if description else existing["description"],
                        url or existing["url"],
                        state,
                        json.dumps(labels, ensure_ascii=False)[:4096],
                        assignee or existing["assignee"],
                        cwd,
                        cwd,
                        now,
                        now,
                        iid,
                    ),
                )
                self._conn.commit()
                row = self._conn.execute("SELECT * FROM linked_issues WHERE id = ?", (iid,)).fetchone()
                return self._row_to_issue(row), False

            iid = f"iss-{uuid.uuid4().hex[:10]}"
            self._conn.execute(
                """
                INSERT INTO linked_issues(
                    id, provider, external_id, issue_key, repo, title, description, url, state,
                    labels_json, assignee, linked_conv_id, linked_todo_id, worktree_path,
                    worktree_branch, pr_url, cwd, last_synced_at, synced_comments, created_at, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, '', '', '', '', '', ?, ?, 0, ?, ?)
                """,
                (
                    iid,
                    provider,
                    ext_id or iid,
                    issue_key or iid,
                    repo,
                    title,
                    description,
                    url,
                    state,
                    json.dumps(labels, ensure_ascii=False)[:4096],
                    assignee,
                    cwd,
                    now,
                    now,
                    now,
                ),
            )
            self._conn.commit()
            row = self._conn.execute("SELECT * FROM linked_issues WHERE id = ?", (iid,)).fetchone()
            return self._row_to_issue(row), True

    def get_issue(self, issue_id):
        with self._lock:
            row = self._conn.execute("SELECT * FROM linked_issues WHERE id = ?", (issue_id,)).fetchone()
            return self._row_to_issue(row)

    def get_issue_by_conv(self, conv_id):
        if not conv_id:
            return None
        with self._lock:
            row = self._conn.execute(
                "SELECT * FROM linked_issues WHERE linked_conv_id = ? ORDER BY updated_at DESC LIMIT 1",
                (conv_id,),
            ).fetchone()
            return self._row_to_issue(row)

    def list_issues(self, provider="all", state="all", limit=120):
        lim = max(1, min(int(limit or 120), 300))
        clauses, vals = [], []
        if provider and provider != "all":
            clauses.append("provider = ?")
            vals.append(provider.lower())
        if state and state != "all":
            clauses.append("state = ?")
            vals.append(state.lower())
        where = f"WHERE {' AND '.join(clauses)}" if clauses else ""
        vals.append(lim)
        with self._lock:
            rows = self._conn.execute(
                f"SELECT * FROM linked_issues {where} ORDER BY (state IN ('open','in_progress','started')) DESC, updated_at DESC LIMIT ?",
                vals,
            ).fetchall()
            return [self._row_to_issue(r) for r in rows]

    def update_issue(self, issue_id, **fields):
        allowed = {
            "title", "description", "url", "state", "labels", "assignee",
            "linked_conv_id", "linked_todo_id", "worktree_path", "worktree_branch",
            "pr_url", "cwd", "last_synced_at", "synced_comments",
        }
        sets, vals = [], []
        for k, v in fields.items():
            if k not in allowed:
                continue
            if k == "labels":
                sets.append("labels_json = ?")
                vals.append(json.dumps(v if isinstance(v, list) else [], ensure_ascii=False)[:4096])
            else:
                sets.append(f"{k} = ?")
                vals.append(v)
        if not sets:
            return self.get_issue(issue_id)
        sets.append("updated_at = ?")
        vals.append(time.time())
        vals.append(issue_id)
        with self._lock:
            self._conn.execute(f"UPDATE linked_issues SET {', '.join(sets)} WHERE id = ?", vals)
            self._conn.commit()
            row = self._conn.execute("SELECT * FROM linked_issues WHERE id = ?", (issue_id,)).fetchone()
            return self._row_to_issue(row)

    def delete_issue(self, issue_id):
        with self._lock:
            cur = self._conn.execute("DELETE FROM linked_issues WHERE id = ?", (issue_id,))
            self._conn.commit()
            return cur.rowcount > 0
