#!/usr/bin/env python3
"""Miko (Personal Agent Studio) — Full-Duplex Multi-CLI Hub & Worker Orchestrator."""
import argparse
import asyncio
import base64
import hmac
import json
import logging
import mimetypes
import os
import pathlib
import re
import secrets
import socket
import subprocess
import threading
import time
import urllib.parse
import urllib.request
import uuid
import zipfile

import tornado.ioloop
import tornado.iostream
import tornado.web
import tornado.websocket
from terminado import TermSocket, UniqueTermManager

from miko.auth import AuthManager, COOKIE_NAME, SESSION_TTL_SECONDS, same_origin_ok, save_new_password
from miko.cli_registry import (
    CLI_ORDER,
    DEFAULT_PURPOSES,
    get_active_cli_order,
    get_cli_profiles,
    is_remote_cli_type,
    parse_remote_cli_type,
    refresh_all_catalogs,
)
from miko.config import (
    find_binary,
    get_allowed_image_roots,
    get_config,
    get_default_code_dir,
    get_home_dir,
    get_home_variants,
    get_local_worker_enabled,
    get_state_dir,
    get_tmp_dir,
    set_cli_override,
)
from miko.diagnostics import get_logs_dir, init_logging, record_event, tail_events
from miko.dot_frontdesk import DotFrontdesk
from miko.engine_manager import EngineManager
from miko.feishu_bridge import FeishuBridge
from miko.git_worktree import WorktreeManager
from miko.history_sync import (
    get_native_session_state,
    get_native_transcript_sig,
    is_native_session_running,
    load_native_messages,
    mark_stale_waiting_session,
    sync_native_histories_to_store,
    sync_native_projects_and_backfill,
)
from miko.issue_tracker import IssueTracker
from miko.llm_provider import resolve_llm_provider
from miko.orchestrator import Orchestrator, WIKI_ROOT
from miko.memory_wiki import MemoryWikiManager, lint_wiki
from miko.proactive import ProactiveRadar
from miko.store import MAIN_CONV_ID, Store
from miko.worker_hub import WorkerHub

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
init_logging()
LOG = logging.getLogger("personal-agent")

APP_DIR = pathlib.Path(__file__).resolve().parent.parent
STATIC_DIR = APP_DIR / "static"
BIN_DIR = APP_DIR / "bin"
HOME_DIR = get_home_dir()
DEFAULT_CODE_DIR = get_default_code_dir()
STATE_DIR = get_state_dir()
DATA_DIR = STATE_DIR / "data"
HOST = os.environ.get("MIKO_HOST", os.environ.get("PERSONAL_AGENT_HOST", "127.0.0.1"))
PORT = int(os.environ.get("MIKO_PORT", os.environ.get("PERSONAL_AGENT_PORT", "14500")))
MAX_CONCURRENT = int(os.environ.get("MIKO_MAX_CONCURRENT", os.environ.get("PERSONAL_AGENT_MAX_CONCURRENT", "24")))

SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", ".next", "dist", "build", ".cache"}
MAX_FILE_BYTES = 512 * 1024

STORE = Store(DATA_DIR / "personal_agent.db", todo_md_path=STATE_DIR / "TODO.md")
AUTH = AuthManager(DATA_DIR / "auth.json")
EVENT_CLIENTS = set()
IO_LOOP = None
_NATIVE_SYNC_STATE = {}  # conv_id -> {"sig": (mtime_ns, size), "running": bool}
_NATIVE_SYNC_LOCK = threading.Lock()
_LIVE_TAIL_STOP = threading.Event()
_ALLOWED_IMAGE_ROOTS = get_allowed_image_roots()
_IMAGE_MIME_BY_EXT = {
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".webp": "image/webp",
    ".gif": "image/gif",
}


def _sync_conv_if_native_changed(conv, force=False):
    """Incrementally re-sync a native CLI conversation whenever its on-disk transcript file or state changes.
    Returns (changed: bool, external_state: str ['running' | 'waiting' | 'done']).
    """
    if not conv or conv.get("is_main") or not conv.get("external_session_id"):
        return False, "done"
    conv_id = conv["id"]
    if ENGINES.get_active_turn(conv_id) is not None:
        return False, "running"

    cli_type = conv["cli_type"]
    ext_id = conv["external_session_id"]
    db_status = conv.get("status") or "done"
    db_active = db_status in ("running", "waiting")

    # Remote Worker CLI bidirectional history sync (e.g. MacBook Codex / Agy)
    if is_remote_cli_type(cli_type):
        node_id, base_cli = parse_remote_cli_type(cli_type)
        with _NATIVE_SYNC_LOCK:
            prev = _NATIVE_SYNC_STATE.get(conv_id) or {}
            prev_sig = prev.get("sig")
            prev_state = prev.get("state") or ("running" if prev.get("running") else "done")
        hist = WORKER_HUB.fetch_worker_history_messages(
            node_id, base_cli, ext_id, prev_sig=None if force else prev_sig
        )
        if not hist:
            return False, prev_state
        sig = tuple(hist["sig"]) if isinstance(hist.get("sig"), (list, tuple)) else None
        ext_state = str(hist.get("state") or ("running" if hist.get("running") else "done"))
        ext_active = ext_state in ("running", "waiting")
        changed = bool(hist.get("changed"))
        msgs = hist.get("messages") or []
        status_needs_sync = (
            (ext_state != prev_state)
            or (ext_active and db_status != ext_state)
            or ((not ext_active) and db_active)
        )
        if changed and msgs:
            STORE.seed_native_messages(conv_id, msgs, replace=True)
            asst_ts = max((float(m.get("created_at") or 0) for m in msgs if m.get("role") == "assistant"), default=0.0)
            last_ts = asst_ts or max((float(m.get("created_at") or 0) for m in msgs), default=0.0)
            upd = {}
            if db_status != ext_state and (ext_active or db_active or db_status != "error"):
                upd["status"] = ext_state
            cur_upd = float(conv.get("updated_at") or 0)
            if last_ts > 0 and abs(last_ts - cur_upd) > 1.0:
                upd["updated_at"] = last_ts
            if upd:
                STORE.update_conversation(conv_id, **upd)
        elif status_needs_sync:
            if (ext_active and db_status != ext_state) or ((not ext_active) and db_active):
                STORE.update_conversation(conv_id, status=ext_state)
        with _NATIVE_SYNC_LOCK:
            _NATIVE_SYNC_STATE[conv_id] = {"sig": sig, "state": ext_state, "running": ext_state == "running"}
        return bool((changed and msgs) or status_needs_sync), ext_state

    sig = get_native_transcript_sig(cli_type, ext_id)
    with _NATIVE_SYNC_LOCK:
        prev = _NATIVE_SYNC_STATE.get(conv_id) or {}
        prev_sig = prev.get("sig")
        prev_state = prev.get("state") or ("running" if prev.get("running") else "done")

    sig_changed = bool(sig is not None and sig != prev_sig)
    if not force and not sig_changed:
        ext_state = get_native_session_state(cli_type, ext_id)
        ext_active = ext_state in ("running", "waiting")
        status_needs_sync = (
            (ext_state != prev_state)
            or (ext_active and db_status != ext_state)
            or ((not ext_active) and db_active)
        )
        if status_needs_sync:
            with _NATIVE_SYNC_LOCK:
                _NATIVE_SYNC_STATE[conv_id] = {"sig": sig, "state": ext_state, "running": ext_state == "running"}
            if (ext_active and db_status != ext_state) or ((not ext_active) and db_active):
                STORE.update_conversation(conv_id, status=ext_state)
            return True, ext_state
        return False, ext_state

    native_msgs = load_native_messages(cli_type, ext_id)
    if not native_msgs and cli_type in ("agy", "agy-ark"):
        native_msgs = ENGINES.load_acp_history(cli_type, ext_id, conv.get("cwd"))
    ext_state = get_native_session_state(cli_type, ext_id, parsed_msgs=native_msgs)
    ext_active = ext_state in ("running", "waiting")
    status_needs_sync = (
        (ext_state != prev_state)
        or (ext_active and db_status != ext_state)
        or ((not ext_active) and db_active)
    )

    if native_msgs:
        STORE.seed_native_messages(conv_id, native_msgs, replace=True)
        # Use the exact completion timestamp of the last assistant reply (fallback to last message)
        asst_ts = max(
            (float(m.get("created_at") or 0) for m in native_msgs if m.get("role") == "assistant"),
            default=0.0,
        )
        last_ts = asst_ts or max((float(m.get("created_at") or 0) for m in native_msgs), default=0.0)
        upd = {}
        if db_status != ext_state and (ext_active or db_active or db_status != "error"):
            upd["status"] = ext_state
        cur_upd = float(conv.get("updated_at") or 0)
        if last_ts > 0 and abs(last_ts - cur_upd) > 1.0:
            upd["updated_at"] = last_ts
        if upd:
            STORE.update_conversation(conv_id, **upd)
            if "status" in upd:
                record_event(
                    "sync.status_change",
                    source="sync",
                    conv_id=conv_id,
                    sid=ext_id,
                    cli_type=cli_type,
                    prev_status=db_status,
                    status=upd["status"],
                    reason="transcript_sync",
                )
    elif status_needs_sync:
        if (ext_active and db_status != ext_state) or ((not ext_active) and db_active):
            STORE.update_conversation(conv_id, status=ext_state)
            record_event(
                "sync.status_change",
                source="sync",
                conv_id=conv_id,
                sid=ext_id,
                cli_type=cli_type,
                prev_status=db_status,
                status=ext_state,
                reason="state_poll",
            )

    with _NATIVE_SYNC_LOCK:
        _NATIVE_SYNC_STATE[conv_id] = {"sig": sig, "state": ext_state, "running": ext_state == "running"}
    return bool(native_msgs or status_needs_sync), ext_state


def _trigger_bg_native_sync(conv_id):
    """Run native CLI transcript sync in background and push conv_live_synced over WS if changed."""
    def _worker():
        try:
            conv = STORE.get_conversation(conv_id)
            if not conv or conv.get("is_main") or not conv.get("external_session_id"):
                return
            if ENGINES.get_active_turn(conv_id) is not None:
                return
            changed, ext_state = _sync_conv_if_native_changed(conv, force=False)
            if changed:
                fresh_conv = STORE.get_conversation(conv_id)
                msgs, has_more, oldest_cursor, total_count = STORE.list_messages_page(conv_id, limit=12)
                broadcast_event(
                    {
                        "type": "conv_live_synced",
                        "conv_id": conv_id,
                        "conversation": fresh_conv,
                        "messages": msgs,
                        "hasMore": has_more,
                        "oldestCursor": oldest_cursor,
                        "totalCount": total_count,
                        "externalRunning": ext_state == "running",
                        "externalState": ext_state,
                        "fleetStats": STORE.get_fleet_stats(),
                    }
                )
        except Exception:
            LOG.debug("Background native sync error for %s", conv_id, exc_info=True)
    threading.Thread(target=_worker, daemon=True).start()


def _native_live_tail_loop():
    """Lightweight live sync daemon for watched + running/waiting native/remote CLI sessions + periodic error reconciliation."""
    tick = 0
    while not _LIVE_TAIL_STOP.wait(1.2):
        tick += 1
        try:
            candidate_ids = {
                getattr(c, "watched_conv_id", None)
                for c in list(EVENT_CLIENTS)
                if getattr(c, "watched_conv_id", None)
            }
            # Reconcile all unwatched native/remote CLI sessions currently marked 'running' or 'waiting'
            # so waiting sessions automatically wake up into 'running' and finished sessions cleanly leave active top.
            for st_key in ("running", "waiting"):
                for rc in STORE.list_conversations(status=st_key, limit=100):
                    cid = rc.get("id")
                    if (
                        cid
                        and not rc.get("is_main")
                        and rc.get("external_session_id")
                        and ENGINES.get_active_turn(cid) is None
                    ):
                        candidate_ids.add(cid)
            # Every ~6s, also check recent 'error' sessions so any session that recovered or kept running
            # natively in agy/codex flips out of stale red-dot immediately without waiting for user click.
            if tick % 5 == 0:
                cutoff = time.time() - 86400.0
                for ec in STORE.list_conversations(status="error", limit=40):
                    cid = ec.get("id")
                    if (
                        cid
                        and not ec.get("is_main")
                        and ec.get("external_session_id")
                        and not is_remote_cli_type(ec.get("cli_type") or "")
                        and float(ec.get("updated_at") or 0) >= cutoff
                        and ENGINES.get_active_turn(cid) is None
                    ):
                        candidate_ids.add(cid)

            for conv_id in candidate_ids:
                conv = STORE.get_conversation(conv_id)
                if not conv or conv.get("is_main") or not conv.get("external_session_id"):
                    continue
                if ENGINES.get_active_turn(conv_id) is not None:
                    continue
                # Poll remote Worker sessions every ~2.4s (every 2nd tick) using lightweight prev_sig check
                if is_remote_cli_type(conv.get("cli_type") or "") and (tick % 2 != 0):
                    continue
                changed, ext_state = _sync_conv_if_native_changed(conv, force=False)
                if changed:
                    fresh_conv = STORE.get_conversation(conv_id)
                    msgs, has_more, oldest_cursor, total_count = STORE.list_messages_page(conv_id, limit=12)
                    broadcast_event(
                        {
                            "type": "conv_live_synced",
                            "conv_id": conv_id,
                            "conversation": fresh_conv,
                            "messages": msgs,
                            "hasMore": has_more,
                            "oldestCursor": oldest_cursor,
                            "totalCount": total_count,
                            "externalRunning": ext_state == "running",
                            "externalState": ext_state,
                            "fleetStats": STORE.get_fleet_stats(),
                        }
                    )
            # Every ~24s, pull new/updated session headers from online remote Workers (e.g. MacBook Codex)
            if tick % 20 == 0:
                _, any_changed = WORKER_HUB.sync_worker_histories(limit_per_cli=25)
                if any_changed:
                    ORCH.invalidate_world_state()
                    broadcast_event({"type": "fleet_reloaded"})
        except Exception:
            LOG.warning("Live tail sync iteration error", exc_info=True)


def _ensure_internal_token():
    tok_path = DATA_DIR / "internal_token"
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if tok_path.is_file():
        tok = tok_path.read_text(encoding="utf-8").strip()
        if len(tok) >= 32:
            return tok
    tok = secrets.token_hex(32)
    fd = os.open(str(tok_path), os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(tok + "\n")
    os.chmod(str(tok_path), 0o600)
    return tok


INTERNAL_TOKEN = _ensure_internal_token()


def _safe_ws_write(client, payload):
    """Write to a WebSocket client and swallow async WebSocketClosedError on the returned Future."""
    try:
        if getattr(client, "ws_connection", None) is None or client.ws_connection.is_closing():
            EVENT_CLIENTS.discard(client)
            return False
        fut = client.write_message(payload)
        if fut is not None and hasattr(fut, "add_done_callback"):
            def _on_done(f, cl=client):
                try:
                    f.result()
                except Exception:
                    EVENT_CLIENTS.discard(cl)
            fut.add_done_callback(_on_done)
        return True
    except Exception:
        EVENT_CLIENTS.discard(client)
        return False


def broadcast_event(event):
    payload = json.dumps(event, ensure_ascii=False)

    def _send():
        for c in list(EVENT_CLIENTS):
            _safe_ws_write(c, payload)

    if IO_LOOP is not None:
        IO_LOOP.add_callback(_send)


API_URL = f"http://127.0.0.1:{PORT}"
ENGINES = EngineManager(STORE, broadcast_event, STATE_DIR, BIN_DIR, API_URL, max_concurrent=MAX_CONCURRENT, internal_token=INTERNAL_TOKEN)
ORCH = Orchestrator(STORE, ENGINES, broadcast_event)
FRONTDESK = DotFrontdesk(STORE, ENGINES, ORCH, broadcast_event)
ORCH.attach_frontdesk(FRONTDESK)
RADAR = ProactiveRadar(STORE, ORCH, broadcast_event)
FEISHU = FeishuBridge(STORE, ORCH, broadcast_event)
ORCH.attach_feishu(FEISHU)
WORKER_HUB = WorkerHub(
    STORE,
    broadcast_event,
    cli_health_fn=lambda: _cli_health(),
    cli_catalog_fn=lambda: get_cli_profiles(allow_probe=False),
)
ENGINES.attach_worker_hub(WORKER_HUB)
ORCH.attach_worker_hub(WORKER_HUB)
MEMORY_WIKI = MemoryWikiManager(STORE, STATE_DIR, APP_DIR)
ORCH.attach_memory_wiki(MEMORY_WIKI)
WORKTREES = WorktreeManager(STORE, broadcast_event)
ORCH.attach_worktrees(WORKTREES)
ISSUES = IssueTracker(STORE, ORCH, WORKTREES, broadcast_event)
ORCH.attach_issues(ISSUES)


def _merged_cli_catalog(allow_probe=False):
    r_order, r_profiles, r_health = WORKER_HUB.get_remote_cli_catalog()
    if get_local_worker_enabled():
        local_order = get_active_cli_order()
        local_disabled = WORKER_HUB.get_local_disabled_clis()
        local_profiles = get_cli_profiles(allow_probe=allow_probe)
        local_health = _cli_health()
        enabled_local = [c for c in local_order if c in local_profiles and c not in local_disabled]
        order = enabled_local + r_order
        profiles = {k: v for k, v in local_profiles.items() if k in local_order}
        health = {k: v for k, v in local_health.items() if k in local_order}
    else:
        order = list(r_order)
        profiles = {}
        health = {}
    profiles.update(r_profiles)
    health.update(r_health)
    return order, profiles, health


def _on_worker_catalog_changed():
    ORCH.invalidate_world_state()
    order, profiles, health = _merged_cli_catalog(allow_probe=False)
    broadcast_event(
        {
            "type": "cli_profiles_updated",
            "cliOrder": order,
            "cliProfiles": profiles,
            "cliHealth": health,
        }
    )


WORKER_HUB.on_catalog_changed = _on_worker_catalog_changed


def _on_worker_online(node_id):
    def _bg_sync():
        try:
            counts, any_changed = WORKER_HUB.sync_worker_histories(node_id=node_id, limit_per_cli=30)
            if any_changed:
                ORCH.invalidate_world_state()
                broadcast_event({"type": "fleet_reloaded"})
                LOG.info("Auto-synced remote Worker %s histories: %s", node_id, counts)
        except Exception:
            LOG.debug("Auto-sync remote Worker %s histories failed", node_id, exc_info=True)
    threading.Thread(target=_bg_sync, daemon=True, name=f"worker-sync-{node_id}").start()


WORKER_HUB.on_worker_online = _on_worker_online


def _ark_proxy_healthy():
    try:
        token = json.loads((pathlib.Path.home() / ".config/antigravity-ark/local_token.json").read_text())["local_token"]
        req = urllib.request.Request("http://127.0.0.1:18750/v1beta/models", headers={"x-goog-api-key": token})
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        with opener.open(req, timeout=1.2) as resp:
            return resp.status == 200
    except Exception:
        return False


def _cli_health():
    home = HOME_DIR
    out = {
        "agy": {"ok": bool(find_binary("agy")), "detail": "OAuth ACP"},
        "codex": {"ok": bool(find_binary("codex") and (home / ".codex/auth.json").is_file()), "detail": "~/.codex"},
        "claude": {"ok": bool(find_binary("claude")), "detail": "Claude Code"},
    }
    if (home / ".config/antigravity-ark/local_token.json").is_file() or "agy-ark" in (get_config().get("cli_profiles") or {}):
        out["agy-ark"] = {"ok": _ark_proxy_healthy(), "detail": "Custom Proxy"}
    if (home / ".codex-ark/config.toml").is_file() or "codex-ark" in (get_config().get("cli_profiles") or {}):
        out["codex-ark"] = {"ok": (home / ".codex-ark/config.toml").is_file(), "detail": "~/.codex-ark"}
    return out


def _memory_wiki_status():
    return MEMORY_WIKI.get_status()


def _safe_resolve_under(root_str, rel_str):
    root = pathlib.Path(root_str).resolve()
    rel = (rel_str or "").lstrip("/")
    target = (root / rel).resolve()
    target.relative_to(root)
    return root, target


def _is_loopback(request):
    ip = (request.remote_ip or "").strip()
    return ip in ("127.0.0.1", "::1", "::ffff:127.0.0.1")


def _is_internal_authed(request):
    if not _is_loopback(request):
        return False
    hdr = (request.headers.get("X-PA-Internal-Token") or "").strip()
    return bool(hdr and hmac.compare_digest(hdr, INTERNAL_TOKEN))


def _is_authed(handler):
    if AUTH.verify_token(handler.get_cookie(COOKIE_NAME)):
        return True
    return _is_internal_authed(handler.request)


def _client_ip(request):
    fwd = request.headers.get("X-Forwarded-For", "").split(",")[0].strip()
    return fwd or request.remote_ip or "unknown"


def _is_https(request):
    return request.protocol == "https" or request.headers.get("X-Forwarded-Proto", "").lower() == "https"


class BaseJsonHandler(tornado.web.RequestHandler):
    def send_json(self, obj, status=200):
        if status >= 400 and not (status == 401 and self.request.path == "/api/state"):
            err_detail = obj.get("error") if isinstance(obj, dict) else ""
            record_event(
                "api.error",
                level="error" if status >= 500 else "warn",
                source="backend",
                method=self.request.method,
                path=self.request.path,
                status=status,
                error=str(err_detail or ""),
                ip=_client_ip(self.request),
            )
        self.set_status(status)
        self.set_header("Content-Type", "application/json; charset=utf-8")
        self.set_header("Cache-Control", "no-store")
        self.finish(json.dumps(obj, ensure_ascii=False))

    def read_json(self):
        if not self.request.body:
            return {}
        return json.loads(self.request.body.decode("utf-8"))


class JsonHandler(BaseJsonHandler):
    def prepare(self):
        if self.request.method in ("POST", "PATCH", "PUT", "DELETE") and not _is_internal_authed(self.request) and not same_origin_ok(self.request):
            self.send_json({"error": "Cross-origin request blocked"}, status=403)
            return
        if not _is_authed(self):
            self.send_json({"error": "Unauthorized"}, status=401)
            return


class LoginPageHandler(tornado.web.RequestHandler):
    def get(self):
        if AUTH.verify_token(self.get_cookie(COOKIE_NAME)):
            self.redirect("/")
            return
        self.set_header("Cache-Control", "no-store, must-revalidate")
        self.set_header("Content-Type", "text/html; charset=utf-8")
        configured = AUTH.is_configured()
        html = (STATIC_DIR / "login.html").read_text(encoding="utf-8")
        html = html.replace("__SETUP_CLASS__", "hidden" if configured else "")
        html = html.replace("__FORM_CLASS__", "" if configured else "hidden")
        self.finish(html)


class AuthSetupHandler(BaseJsonHandler):
    """First-run onboarding setup: lets the user set the initial passphrase cleanly from Web UI."""

    def post(self):
        if not same_origin_ok(self.request):
            return self.send_json({"error": "Cross-origin request blocked"}, status=403)
        if AUTH.is_configured():
            return self.send_json({"error": "Passphrase already configured"}, status=409)
        try:
            body = self.read_json()
        except Exception:
            return self.send_json({"error": "Invalid JSON"}, status=400)
        pwd = str(body.get("password") or "").strip()
        if len(pwd) < 6:
            return self.send_json({"error": "Passphrase must be at least 6 characters"}, status=400)
        save_new_password(DATA_DIR / "auth.json", pwd)
        token = AUTH.issue_token()
        self.set_cookie(
            COOKIE_NAME,
            token,
            max_age=SESSION_TTL_SECONDS,
            path="/",
            httponly=True,
            samesite="Lax",
            secure=_is_https(self.request),
        )
        self.send_json({"ok": True})


class AuthLoginHandler(BaseJsonHandler):
    def post(self):
        if not same_origin_ok(self.request):
            return self.send_json({"error": "Cross-origin request blocked"}, status=403)
        if not AUTH.is_configured():
            return self.send_json({"error": "Passphrase not configured yet. Set one on this page or run `./bin/pa-ctl passwd`."}, status=503)
        ip = _client_ip(self.request)
        ok_rl, retry_after = AUTH.check_rate_limit(ip)
        if not ok_rl:
            self.set_header("Retry-After", str(retry_after))
            return self.send_json({"error": f"尝试次数过多，请 {retry_after} 秒后再试"}, status=429)
        try:
            body = self.read_json()
        except Exception:
            return self.send_json({"error": "Invalid JSON"}, status=400)
        password = body.get("password") or ""
        if not AUTH.verify_password(password):
            AUTH.record_failure(ip)
            time.sleep(0.25)
            return self.send_json({"error": "口令不正确"}, status=401)
        AUTH.clear_failures(ip)
        token = AUTH.issue_token()
        self.set_cookie(
            COOKIE_NAME,
            token,
            max_age=SESSION_TTL_SECONDS,
            path="/",
            httponly=True,
            samesite="Lax",
            secure=_is_https(self.request),
        )
        self.send_json({"ok": True})


class AuthLogoutHandler(BaseJsonHandler):
    def post(self):
        if not same_origin_ok(self.request):
            return self.send_json({"error": "Cross-origin request blocked"}, status=403)
        self.clear_cookie(COOKIE_NAME, path="/")
        self.send_json({"ok": True})


class ManifestHandler(tornado.web.RequestHandler):
    def get(self):
        self.set_header("Content-Type", "application/manifest+json; charset=utf-8")
        self.set_header("Cache-Control", "no-store")
        self.finish((STATIC_DIR / "manifest.webmanifest").read_text(encoding="utf-8"))


class IndexHandler(tornado.web.RequestHandler):
    def get(self):
        if not AUTH.verify_token(self.get_cookie(COOKIE_NAME)):
            self.redirect("/login")
            return
        self.set_header("Cache-Control", "no-store, must-revalidate")
        self.set_header("Content-Type", "text/html; charset=utf-8")
        css_v = int((STATIC_DIR / "app.css").stat().st_mtime)
        js_v = int((STATIC_DIR / "app.js").stat().st_mtime)
        i18n_path = STATIC_DIR / "i18n.js"
        i18n_v = int(i18n_path.stat().st_mtime) if i18n_path.is_file() else js_v
        html = (STATIC_DIR / "index.html").read_text(encoding="utf-8")
        html = html.replace("/static/app.css", f"/static/app.css?v={css_v}")
        html = html.replace("/static/i18n.js", f"/static/i18n.js?v={i18n_v}")
        html = html.replace("/static/app.js", f"/static/app.js?v={js_v}")
        self.finish(html)


class NoCacheStaticHandler(tornado.web.StaticFileHandler):
    def set_extra_headers(self, path):
        if path in ("app.css", "app.js", "i18n.js"):
            self.set_header("Cache-Control", "no-store, must-revalidate")


class StateHandler(JsonHandler):
    def get(self):
        cli_order, cli_profiles, cli_health = _merged_cli_catalog(allow_probe=False)
        cfg = get_config()
        self.send_json(
            {
                "mainConvId": MAIN_CONV_ID,
                "homeDir": str(HOME_DIR),
                "defaultCodeDir": str(DEFAULT_CODE_DIR),
                "localWorkerEnabled": get_local_worker_enabled(),
                "defaultLanguage": cfg.get("default_language") or "en",
                "cliLogoOverrides": STORE.get_setting("cli_logo_overrides", {}) or {},
                "integrations": {
                    "feishu": FEISHU.is_available(),
                    "radar": bool(cfg.get("integrations", {}).get("radar", {}).get("enabled", True)),
                    "memoryWiki": True,
                    "llmConfigured": resolve_llm_provider()["configured"],
                },
                "cliOrder": cli_order,
                "cliProfiles": cli_profiles,
                "cliHealth": cli_health,
                "defaultPurposes": DEFAULT_PURPOSES,
                "projects": STORE.list_projects(),
                "conversations": STORE.list_conversations(limit=500),
                "fleetStats": STORE.get_fleet_stats(),
                "todos": STORE.list_todos(),
                "todoMdPath": str(STORE.todo_md_path),
                "watches": STORE.list_watches(),
                "radarRecent": STORE.list_radar_recent(30),
                "feishuMessages": STORE.list_feishu_messages(60),
                "pendingPermissions": ENGINES.list_pending_permissions(),
                "queues": ENGINES.list_all_queues(),
                "memoryWiki": _memory_wiki_status(),
                "dotDispatchConfig": STORE.get_dot_dispatch_config(),
                "dotBgJobs": FRONTDESK.list_active_jobs(),
                "dotRecentDone": FRONTDESK.list_recent_done(12),
                "dotSeenDoneIds": _get_dot_seen_done_ids(),
                "frontdeskBusy": FRONTDESK.is_busy(),
                "agyCommands": ENGINES.get_acp_commands(),
                "nodes": WORKER_HUB.list_nodes(),
                "workerJobs": STORE.list_worker_jobs(limit=30),
                "worktreeConfig": WORKTREES.get_config(),
                "issues": STORE.list_issues(limit=120),
                "issueConfig": ISSUES.get_public_config(),
            }
        )


class ModelsRefreshHandler(JsonHandler):
    def post(self):
        refresh_all_catalogs(probe_acp=True)
        cli_order, cli_profiles, cli_health = _merged_cli_catalog(allow_probe=False)
        broadcast_event(
            {
                "type": "cli_profiles_updated",
                "cliOrder": cli_order,
                "cliProfiles": cli_profiles,
                "cliHealth": cli_health,
            }
        )
        self.send_json({"ok": True, "cliOrder": cli_order, "cliProfiles": cli_profiles, "cliHealth": cli_health})


class HistorySyncHandler(JsonHandler):
    async def post(self):
        body = self.read_json()
        limit = max(5, min(int(body.get("limit_per_cli") or 20), 80))
        loop = tornado.ioloop.IOLoop.current()

        def _do_sync():
            counts = sync_native_histories_to_store(STORE, limit_per_cli=limit)
            w_counts, _ = WORKER_HUB.sync_worker_histories(limit_per_cli=limit)
            counts.update(w_counts)
            return counts

        counts = await loop.run_in_executor(None, _do_sync)
        ORCH.invalidate_world_state()
        broadcast_event({"type": "fleet_reloaded"})
        self.send_json({"ok": True, "counts": counts, "fleetStats": STORE.get_fleet_stats()})


class ProjectsHandler(JsonHandler):
    def get(self):
        self.send_json({"projects": STORE.list_projects()})

    def post(self):
        try:
            body = self.read_json()
            proj = STORE.add_project(body.get("path", ""), body.get("name"), body.get("prefix"))
            broadcast_event({"type": "projects_changed", "projects": STORE.list_projects()})
            self.send_json({"project": proj}, status=201)
        except Exception as exc:
            self.send_json({"error": str(exc)}, status=400)


class ProjectItemHandler(JsonHandler):
    def delete(self, project_id):
        try:
            STORE.delete_project(project_id)
            broadcast_event({"type": "projects_changed", "projects": STORE.list_projects()})
            self.send_json({"ok": True})
        except Exception as exc:
            self.send_json({"error": str(exc)}, status=400)


class FsDirsHandler(JsonHandler):
    def get(self):
        raw_path = self.get_query_argument("path", str(DEFAULT_CODE_DIR))
        p = pathlib.Path(raw_path).expanduser()
        if not p.exists():
            p = HOME_DIR
        p = p.resolve()
        dirs = []
        try:
            for entry in sorted(os.scandir(p), key=lambda e: e.name.lower()):
                if entry.name.startswith("."):
                    continue
                try:
                    if entry.is_dir():
                        dirs.append({"name": entry.name, "path": str(pathlib.Path(entry.path).resolve())})
                except OSError:
                    continue
        except OSError as exc:
            return self.send_json({"error": str(exc)}, status=400)
        parent = str(p.parent) if p.parent != p else ""
        self.send_json({"path": str(p), "parent": parent, "dirs": dirs[:200]})


class ConversationsHandler(JsonHandler):
    def get(self):
        cli = self.get_query_argument("cli", "all")
        purpose = self.get_query_argument("purpose", "all")
        status = self.get_query_argument("status", "all")
        q = self.get_query_argument("q", "")
        limit = int(self.get_query_argument("limit", "500"))
        self.send_json(
            {
                "conversations": STORE.list_conversations(cli_type=cli, purpose=purpose, status=status, q=q, limit=limit),
                "fleetStats": STORE.get_fleet_stats(),
            }
        )

    def post(self):
        try:
            body = self.read_json()
            conv = STORE.create_conversation(
                project_id=body.get("project_id"),
                title=(body.get("title") or "New Session").strip(),
                cli_type=body.get("cli_type") or "agy",
                purpose=body.get("purpose") or "开发实现",
                project_prefix=body.get("project_prefix") or "",
                project_name=body.get("project_name"),
                cwd=body.get("cwd") or "",
                permission_mode=body.get("permission_mode") or "auto",
                model_id=body.get("model_id"),
                thought_level=body.get("thought_level") or "high",
            )
            broadcast_event({"type": "conversation_created", "conversation": conv})
            broadcast_event({"type": "fleet_stats", "stats": STORE.get_fleet_stats()})
            self.send_json({"conversation": conv}, status=201)
        except Exception as exc:
            self.send_json({"error": str(exc)}, status=400)


class PinnedOrderHandler(JsonHandler):
    def post(self):
        try:
            body = self.read_json()
            ids = body.get("ids") or []
            if not isinstance(ids, list):
                return self.send_json({"error": "ids must be a list"}, status=400)
            ordered = STORE.reorder_pinned(ids)
            broadcast_event({"type": "pinned_order_updated", "ids": ordered})
            self.send_json({"ok": True, "ids": ordered})
        except Exception as exc:
            self.send_json({"error": str(exc)}, status=400)


class ConversationItemHandler(JsonHandler):
    async def get(self, conv_id):
        conv = STORE.get_conversation(conv_id)
        if not conv:
            return self.send_json({"error": "Not found"}, status=404)
        limit = int(self.get_query_argument("limit", "50"))
        before_raw = self.get_query_argument("before", "").strip()
        force_sync = self.get_query_argument("sync", "0") == "1"
        before_rowid = int(before_raw) if before_raw.isdigit() else None
        messages, has_more, oldest_cursor, total_count = STORE.list_messages_page(
            conv_id, limit=limit, before_rowid=before_rowid
        )
        ext_state = "done"
        # Fast-path: return cached SQLite page immediately (<5ms) and sync changed native transcripts in background!
        # Only block inline (in executor, never blocking IOLoop!) when this native session has zero cached messages yet (or explicit sync=1).
        if before_rowid is None and conv.get("external_session_id") and not conv["is_main"]:
            is_remote = is_remote_cli_type(conv["cli_type"])
            if total_count == 0 or force_sync:
                loop = tornado.ioloop.IOLoop.current()
                changed, ext_state = await loop.run_in_executor(
                    None, lambda: _sync_conv_if_native_changed(conv, force=True)
                )
                if changed:
                    conv = STORE.get_conversation(conv_id) or conv
                    messages, has_more, oldest_cursor, total_count = STORE.list_messages_page(conv_id, limit=limit)
            elif is_remote:
                _trigger_bg_native_sync(conv_id)
            else:
                ext_state = get_native_session_state(conv["cli_type"], conv["external_session_id"])
                db_st = conv.get("status") or "done"
                sig = get_native_transcript_sig(conv["cli_type"], conv["external_session_id"])
                with _NATIVE_SYNC_LOCK:
                    prev_sig = (_NATIVE_SYNC_STATE.get(conv_id) or {}).get("sig")
                sig_changed = sig is not None and sig != prev_sig
                status_mismatch = (
                    (ext_state in ("running", "waiting") and db_st != ext_state)
                    or (ext_state == "done" and db_st in ("running", "waiting"))
                )
                # For actively running native/woken-up sessions with new transcript bytes on disk,
                # sync inline (~10-30ms in executor) so live To-Do steps & active tool progress appear
                # immediately in the initial response instead of showing a blank gap for 1-3 seconds!
                if (
                    ENGINES.get_active_turn(conv_id) is None
                    and (ext_state == "running" or db_st == "running")
                    and (sig_changed or status_mismatch)
                ):
                    loop = tornado.ioloop.IOLoop.current()
                    changed, ext_state = await loop.run_in_executor(
                        None, lambda: _sync_conv_if_native_changed(conv, force=False)
                    )
                    if changed:
                        conv = STORE.get_conversation(conv_id) or conv
                        messages, has_more, oldest_cursor, total_count = STORE.list_messages_page(conv_id, limit=limit)
                elif sig_changed or status_mismatch:
                    _trigger_bg_native_sync(conv_id)
        if before_rowid is not None:
            return self.send_json(
                {"messages": messages, "hasMore": has_more, "oldestCursor": oldest_cursor, "totalCount": total_count}
            )
        active = ENGINES.get_active_turn(conv_id)
        if active:
            messages.append(active)
        payload = {
            "conversation": conv,
            "messages": messages,
            "hasMore": has_more,
            "oldestCursor": oldest_cursor,
            "totalCount": total_count,
            "pendingPermissions": ENGINES.list_pending_permissions(conv_id),
            "queue": ENGINES.list_queue(conv_id),
            "externalRunning": ext_state == "running",
            "externalState": ext_state,
        }
        if conv.get("is_main"):
            payload["dotBgJobs"] = FRONTDESK.list_active_jobs()
            payload["dotRecentDone"] = FRONTDESK.list_recent_done(12)
            payload["dotSeenDoneIds"] = _get_dot_seen_done_ids()
            payload["frontdeskBusy"] = FRONTDESK.is_busy()
        self.send_json(payload)

    def patch(self, conv_id):
        conv = STORE.get_conversation(conv_id)
        if not conv:
            return self.send_json({"error": "Not found"}, status=404)
        body = self.read_json()
        updates = {}
        for k in ("title", "pinned", "archived", "permission_mode", "model_id", "thought_level", "unread", "cli_type", "purpose", "project_prefix", "project_name", "project_id", "cwd"):
            if k in body:
                updates[k] = body[k]
        updated = STORE.update_conversation(conv_id, **updates)
        broadcast_event({"type": "conversation_updated", "conversation": updated})
        broadcast_event({"type": "fleet_stats", "stats": STORE.get_fleet_stats()})
        self.send_json({"conversation": updated})

    def delete(self, conv_id):
        conv = STORE.get_conversation(conv_id)
        if not conv:
            return self.send_json({"error": "Not found"}, status=404)
        if conv["is_main"]:
            return self.send_json({"error": "主 Agent 不可删除"}, status=403)
        ENGINES.clear_queue(conv_id)
        ENGINES.cancel_turn(conv_id)
        STORE.delete_conversation(conv_id)
        broadcast_event({"type": "conversation_deleted", "id": conv_id})
        broadcast_event({"type": "fleet_stats", "stats": STORE.get_fleet_stats()})
        self.send_json({"ok": True})


class ConversationSuggestNextHandler(JsonHandler):
    async def get(self, conv_id):
        if not conv_id or conv_id.startswith("__"):
            return self.send_json({"ok": True, "conv_id": conv_id, "last_msg_id": "", "suggestion": "", "cached": True})
        only_cached = self.get_argument("only_cached", "0") in ("1", "true", "yes")
        try:
            res = await tornado.ioloop.IOLoop.current().run_in_executor(
                None, ENGINES.predict_next_prompt, conv_id, only_cached
            )
            self.send_json(
                {
                    "ok": True,
                    "conv_id": conv_id,
                    "last_msg_id": res.get("last_msg_id", ""),
                    "suggestion": res.get("suggestion", ""),
                    "cached": bool(res.get("cached")),
                    "model": "gemini-helium",
                }
            )
        except Exception as exc:
            LOG.warning("ConversationSuggestNextHandler failed for %s: %s", conv_id, exc)
            self.send_json({"ok": False, "conv_id": conv_id, "last_msg_id": "", "suggestion": "", "error": str(exc)})


class ConversationPromptHandler(JsonHandler):
    def post(self, conv_id):
        try:
            body = self.read_json()
            text = (body.get("text") or "").strip()
            images = body.get("images") or []
            mentions = body.get("mentions") or []
            codex_opts = body.get("codex_opts") or {}
            mode = body.get("mode") or "queue"
            reply_to = body.get("reply_to")
            if not text and not images and not mentions:
                return self.send_json({"error": "Empty prompt"}, status=400)
            extra_ctx = ""
            attachments = []
            if isinstance(mentions, list) and mentions:
                m_lines = ["<mentioned_context>"]
                for m in mentions[:20]:
                    if not isinstance(m, dict):
                        continue
                    mt = m.get("type") or "file"
                    lbl = m.get("label") or m.get("rel") or ""
                    pth = m.get("path") or m.get("rel") or ""
                    if mt == "conversation" and m.get("conv_id"):
                        c_obj = STORE.get_conversation(m["conv_id"])
                        c_msgs, _, _, _ = STORE.list_messages_page(m["conv_id"], limit=4)
                        snip = " | ".join(
                            (b.get("text") or "").strip()[:180]
                            for cm in c_msgs
                            for b in (cm.get("blocks") or [])
                            if b.get("type") == "text" and b.get("text")
                        )[:600]
                        m_lines.append(f"- [Conversation: {(c_obj or {}).get('title') or lbl}] {snip}")
                    elif pth:
                        m_lines.append(f"- [{mt}: {lbl}] {pth}")
                        if m.get("uploaded"):
                            try:
                                sz = int(m.get("size") or 0)
                            except (TypeError, ValueError):
                                sz = 0
                            attachments.append(
                                {
                                    "name": lbl or pathlib.Path(pth).name,
                                    "path": pth,
                                    "size": sz,
                                }
                            )
                m_lines.append("</mentioned_context>")
                if len(m_lines) > 2:
                    extra_ctx = "\n".join(m_lines)
            if conv_id == MAIN_CONV_ID:
                result = FRONTDESK.handle_user_message(
                    text,
                    images=images,
                    reply_to=reply_to,
                    attachments=attachments,
                    extra_context=extra_ctx,
                )
            else:
                result = ENGINES.start_prompt(
                    conv_id,
                    text,
                    images=images,
                    mode=mode,
                    extra_context=extra_ctx,
                    codex_opts=codex_opts if isinstance(codex_opts, dict) else {},
                    attachments=attachments,
                )
            self.send_json({"ok": True, **result})
        except Exception as exc:
            self.send_json({"error": str(exc)}, status=400)


class ConversationForkHandler(JsonHandler):
    """Fork a conversation into a new branch session in the same workspace (for Codex /fork)."""

    def post(self, conv_id):
        src = STORE.get_conversation(conv_id)
        if not src or src.get("is_main") or src.get("is_side_chat"):
            return self.send_json({"error": "Cannot fork this conversation"}, status=400)
        cli_type = src.get("cli_type") or "codex"
        cwd = src.get("cwd") or str(HOME_DIR)
        new_title = f"{src.get('title') or 'Session'} (分支)"
        new_conv = STORE.create_conversation(
            title=new_title,
            cli_type=cli_type,
            purpose=src.get("purpose") or "开发实现",
            project_prefix=src.get("project_prefix") or "",
            cwd=cwd,
            parent_conv_id=src["id"],
            model_id=src.get("model_id"),
            thought_level=src.get("thought_level") or "high",
            permission_mode=src.get("permission_mode") or "auto",
            status="idle",
        )
        # Carry recent transcript context summary into the forked branch so it starts informed
        recent_msgs, _, _, _ = STORE.list_messages_page(conv_id, limit=6)
        for rm in recent_msgs:
            STORE.add_message(new_conv["id"], rm["role"], rm.get("blocks") or [], source=rm.get("source") or "chat", meta=rm.get("meta") or {})
        broadcast_event({"type": "conversation_created", "conversation": new_conv})
        broadcast_event({"type": "fleet_stats", "stats": STORE.get_fleet_stats()})
        self.send_json({"ok": True, "conversation": new_conv}, status=201)


@tornado.web.stream_request_body
class UploadAttachmentHandler(JsonHandler):
    """Save uploaded non-image files (video, code, docs, archives, etc.) via streaming binary upload with no size cap."""

    UPLOAD_DIR = get_tmp_dir() / "uploads"
    _STREAM_MAX_BODY_BYTES = 1024 * 1024 * 1024 * 1024  # 1 TiB — effectively unlimited (streamed directly to disk)

    @staticmethod
    def _sanitize_name(raw_name: str, default: str = "attachment.bin") -> str:
        base = pathlib.Path((raw_name or "").strip()).name
        return re.sub(r"[^a-zA-Z0-9._\-\u4e00-\u9fff]+", "_", base)[:120] or default

    def prepare(self):
        self._is_json = False
        self._json_chunks: list[bytes] = []
        self._upload_fh = None
        self._upload_target: Optional[pathlib.Path] = None
        self._upload_name = "attachment.bin"
        self._upload_size = 0
        self._upload_done = False
        self._upload_err: Optional[str] = None

        super().prepare()
        if self._finished:
            return
        if self.request.connection is not None:
            self.request.connection.set_max_body_size(self._STREAM_MAX_BODY_BYTES)

        ct = (self.request.headers.get("Content-Type") or "").lower()
        self._is_json = ct.startswith("application/json")
        if not self._is_json:
            q_name = self.get_query_argument("name", default="")
            h_name = urllib.parse.unquote(self.request.headers.get("X-File-Name") or "")
            self._upload_name = self._sanitize_name(q_name or h_name or "attachment.bin")
            try:
                self.UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
                self._upload_target = self.UPLOAD_DIR / f"{uuid.uuid4().hex[:8]}_{self._upload_name}"
                self._upload_fh = open(self._upload_target, "wb")
            except Exception as exc:
                self._upload_err = str(exc)

    def data_received(self, chunk: bytes):
        if self._finished or self._upload_err or not chunk:
            return
        if self._is_json:
            self._json_chunks.append(chunk)
            return
        if self._upload_fh is not None:
            try:
                self._upload_fh.write(chunk)
                self._upload_size += len(chunk)
            except Exception as exc:
                self._upload_err = str(exc)

    def _cleanup_partial(self):
        fh = getattr(self, "_upload_fh", None)
        if fh is not None:
            self._upload_fh = None
            try:
                fh.close()
            except Exception:
                pass
        target = getattr(self, "_upload_target", None)
        if target is not None and not getattr(self, "_upload_done", False):
            try:
                target.unlink(missing_ok=True)
            except Exception:
                pass

    def on_connection_close(self):
        self._cleanup_partial()

    def on_finish(self):
        self._cleanup_partial()

    def post(self):
        try:
            if self._upload_err:
                self._cleanup_partial()
                return self.send_json({"error": self._upload_err}, status=500)

            if self._is_json:
                raw_body = b"".join(self._json_chunks)
                self._json_chunks.clear()
                body = json.loads(raw_body.decode("utf-8")) if raw_body else {}
                safe_name = self._sanitize_name(body.get("name") or "attachment.txt", default="attachment.txt")
                data_b64 = (body.get("data") or "").strip()
                if not data_b64:
                    return self.send_json({"error": "Empty file"}, status=400)
                raw = base64.b64decode(data_b64)
                self.UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
                target = self.UPLOAD_DIR / f"{uuid.uuid4().hex[:8]}_{safe_name}"
                target.write_bytes(raw)
                return self.send_json({"ok": True, "path": str(target), "name": safe_name, "size": len(raw)}, status=201)

            if self._upload_fh is not None:
                self._upload_fh.close()
                self._upload_fh = None
            if self._upload_size <= 0 or self._upload_target is None:
                self._cleanup_partial()
                return self.send_json({"error": "Empty file"}, status=400)
            self._upload_done = True
            self.send_json(
                {"ok": True, "path": str(self._upload_target), "name": self._upload_name, "size": self._upload_size},
                status=201,
            )
        except Exception as exc:
            self._cleanup_partial()
            self.send_json({"error": str(exc)}, status=400)


class FsSearchHandler(JsonHandler):
    """Fast fuzzy file/folder search under a conversation's working directory for `@` mentions."""

    def get(self):
        cwd = (self.get_query_argument("cwd", str(HOME_DIR)) or str(HOME_DIR)).strip()
        q = (self.get_query_argument("q", "") or "").strip().lower()
        try:
            root = pathlib.Path(cwd).resolve()
            if not root.is_dir():
                return self.send_json({"items": []})
        except Exception:
            return self.send_json({"items": []})

        results = []
        if not q:
            try:
                for entry in os.scandir(root):
                    name = entry.name
                    if name.startswith(".") or name in SKIP_DIRS:
                        continue
                    try:
                        is_dir = entry.is_dir(follow_symlinks=False)
                    except OSError:
                        continue
                    results.append({"name": name, "rel": name, "path": str(root / name), "isDir": is_dir})
            except OSError:
                pass
            results.sort(key=lambda x: (not x["isDir"], x["name"].lower()))
            return self.send_json({"items": results[:30]})

        scanned = 0
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames[:] = [d for d in dirnames if not d.startswith(".") and d not in SKIP_DIRS]
            for d in dirnames:
                scanned += 1
                if q in d.lower():
                    full = pathlib.Path(dirpath) / d
                    try:
                        rel = str(full.relative_to(root))
                    except ValueError:
                        continue
                    results.append({"name": d, "rel": rel, "path": str(full), "isDir": True})
                    if len(results) >= 40:
                        break
            if len(results) >= 40 or scanned > 12000:
                break
            for fn in filenames:
                scanned += 1
                if scanned > 12000:
                    break
                if q in fn.lower():
                    full = pathlib.Path(dirpath) / fn
                    try:
                        rel = str(full.relative_to(root))
                    except ValueError:
                        continue
                    results.append({"name": fn, "rel": rel, "path": str(full), "isDir": False})
                    if len(results) >= 40:
                        break
            if len(results) >= 40 or scanned > 12000:
                break
        results.sort(key=lambda x: (not x["isDir"], len(x["rel"]), x["name"].lower()))
        self.send_json({"items": results[:25]})


class FsRulesHandler(JsonHandler):
    """Discover real workspace & global rules (AGENTS.md, CLAUDE.md, GEMINI.md, rules dirs) for `@Rules`."""

    def get(self):
        cwd = (self.get_query_argument("cwd", str(HOME_DIR)) or str(HOME_DIR)).strip()
        root = pathlib.Path(cwd).resolve()
        home = HOME_DIR
        seen = set()
        items = []

        def _add(scope, name, rel, p):
            rp = str(p.resolve())
            if rp in seen or not p.is_file():
                return
            seen.add(rp)
            preview = ""
            try:
                for line in p.read_text(encoding="utf-8", errors="replace").splitlines():
                    line = line.strip().lstrip("#").strip()
                    if line:
                        preview = line[:70]
                        break
            except OSError:
                pass
            items.append({"scope": scope, "name": name, "rel": rel, "path": rp, "preview": preview})

        for fname in ("AGENTS.md", "CLAUDE.md", "GEMINI.md"):
            _add("project", fname, fname, root / fname)
        for rdir in (root / ".agents/rules", root / ".gemini/rules", root / ".cursor/rules"):
            if rdir.is_dir():
                for f in sorted(rdir.glob("*.md"))[:20]:
                    _add("project", f.name, str(f.relative_to(root)), f)
        _add("global", "Global AGENTS.md", "~/.gemini/config/AGENTS.md", home / ".gemini/config/AGENTS.md")
        self.send_json({"items": items})


class CodexMcpHandler(JsonHandler):
    """Return real `codex mcp list` status for Codex `/mcp` command."""

    def get(self):
        cli_type = (self.get_query_argument("cli_type", "codex") or "codex").strip().lower()
        home = HOME_DIR
        codex_bin = find_binary("codex") or str(home / ".local/bin/codex")
        env = os.environ.copy()
        env["CODEX_HOME"] = str(home / (".codex-ark" if cli_type == "codex-ark" else ".codex"))
        try:
            proc = subprocess.run(
                [codex_bin, "mcp", "list"],
                capture_output=True,
                text=True,
                timeout=12,
                env=env,
            )
            lines = []
            for raw in (proc.stdout or "").splitlines():
                raw = raw.strip()
                if not raw or raw.startswith("Name "):
                    continue
                parts = raw.split()
                if len(parts) >= 2:
                    status = "enabled" if "enabled" in raw else ("disabled" if "disabled" in raw else "unknown")
                    lines.append({"name": parts[0], "status": status})
            self.send_json({"ok": True, "cli_type": cli_type, "servers": lines})
        except Exception as exc:
            self.send_json({"ok": False, "error": str(exc), "servers": []})


class MessageReactionHandler(JsonHandler):
    def post(self, msg_id):
        try:
            body = self.read_json()
            emoji = (body.get("emoji") or "").strip()
            if not emoji:
                return self.send_json({"error": "Missing emoji"}, status=400)
            conv_id, reactions = STORE.toggle_message_reaction(msg_id, emoji)
            if not conv_id:
                return self.send_json({"error": "Message not found"}, status=404)
            broadcast_event(
                {
                    "type": "message_reaction",
                    "conv_id": conv_id,
                    "message_id": msg_id,
                    "reactions": reactions,
                }
            )
            self.send_json({"ok": True, "reactions": reactions})
        except Exception as exc:
            self.send_json({"error": str(exc)}, status=400)


class DotDispatchConfigHandler(JsonHandler):
    def get(self):
        self.send_json({"config": STORE.get_dot_dispatch_config()})

    def patch(self):
        try:
            body = self.read_json()
            cfg = STORE.set_dot_dispatch_config(
                cli_type=body.get("cli_type"),
                model_id=body.get("model_id"),
                thought_level=body.get("thought_level"),
            )
            broadcast_event({"type": "dot_dispatch_config_updated", "config": cfg})
            self.send_json({"ok": True, "config": cfg})
        except Exception as exc:
            self.send_json({"error": str(exc)}, status=400)


_DOT_SEEN_LOCK = threading.Lock()
_DOT_SEEN_SETTING_KEY = "dot_seen_done_ids"
_DOT_SEEN_MAX = 160


def _get_dot_seen_done_ids():
    raw = STORE.get_setting(_DOT_SEEN_SETTING_KEY, [])
    if not isinstance(raw, list):
        return []
    out = []
    seen = set()
    for x in raw:
        s = str(x or "").strip()
        if s and s not in seen:
            seen.add(s)
            out.append(s)
    return out[-_DOT_SEEN_MAX:]


def _mark_dot_seen_done_ids(ids=None, mark_all=False):
    add_list = [str(x).strip() for x in (ids or []) if str(x or "").strip()]
    if mark_all:
        for it in FRONTDESK.list_recent_done(24):
            if it.get("id"):
                add_list.append(str(it["id"]).strip())
    with _DOT_SEEN_LOCK:
        cur = _get_dot_seen_done_ids()
        cur_set = set(cur)
        changed = False
        for s in add_list:
            if s and s not in cur_set:
                cur.append(s)
                cur_set.add(s)
                changed = True
        merged = cur[-_DOT_SEEN_MAX:]
        if changed:
            STORE.set_setting(_DOT_SEEN_SETTING_KEY, merged)
    if changed:
        broadcast_event({"type": "dot_seen_done_updated", "dotSeenDoneIds": merged})
    return merged


class DotBgJobsHandler(JsonHandler):
    def get(self):
        self.send_json(
            {
                "jobs": FRONTDESK.list_active_jobs(),
                "recentDone": FRONTDESK.list_recent_done(12),
                "seenDoneIds": _get_dot_seen_done_ids(),
                "frontdeskBusy": FRONTDESK.is_busy(),
            }
        )


class DotInboxSeenHandler(JsonHandler):
    """Cross-device synchronized read state for Main Agent background task inbox."""

    def get(self):
        self.send_json({"ok": True, "dotSeenDoneIds": _get_dot_seen_done_ids()})

    def post(self):
        try:
            body = self.read_json()
            ids = body.get("ids") if isinstance(body.get("ids"), list) else []
            mark_all = bool(body.get("all", False))
            merged = _mark_dot_seen_done_ids(ids=ids, mark_all=mark_all)
            self.send_json({"ok": True, "dotSeenDoneIds": merged})
        except Exception as exc:
            self.send_json({"error": str(exc)}, status=400)


class DotDigestHandler(JsonHandler):
    """Create a persistent multi-tab Batch Digest Card inside Main Agent bundling multiple completed tasks (Plan C)."""

    def post(self):
        try:
            body = self.read_json()
            req_ids = body.get("ids") if isinstance(body.get("ids"), list) else []
            limit = max(2, min(8, int(body.get("limit") or 6)))
            recent = FRONTDESK.list_recent_done(12)
            if req_ids:
                id_set = set(str(x) for x in req_ids)
                picked = [it for it in recent if it["id"] in id_set or it["msg_id"] in id_set]
            else:
                picked = recent[:limit]
            if not picked:
                return self.send_json({"error": "当前暂无可汇总的已完成后台任务"}, status=400)
            titles_line = " · ".join(f"{it['emoji']} {it['title']}" for it in picked[:4])
            if len(picked) > 4:
                titles_line += f" 等 {len(picked)} 项"
            msg = ORCH.speak_proactively(
                kind="batch_digest",
                title=f"多任务结果汇总（{len(picked)} 项）",
                markdown_text=f"已为你聚合 **{len(picked)} 项**后台任务结果（{titles_line}），点击下方标签页横向切换查看，或点右上角进入右侧精读抽屉。",
                meta={
                    "kind": "batch_digest",
                    "emoji": "📑",
                    "items": picked,
                },
            )
            self.send_json({"ok": True, "message": msg, "count": len(picked)}, status=201)
        except Exception as exc:
            self.send_json({"error": str(exc)}, status=400)


class DotBgJobCancelHandler(JsonHandler):
    def post(self, job_id):
        ok = FRONTDESK.cancel_job(job_id)
        self.send_json({"ok": ok})


class DotBgJobPromoteHandler(JsonHandler):
    def post(self, job_id):
        conv = FRONTDESK.promote_job_to_session(job_id)
        if not conv:
            return self.send_json({"error": "Job not found"}, status=404)
        self.send_json({"ok": True, "conversation": conv})


class DotRadarDispatchHandler(JsonHandler):
    def post(self):
        try:
            body = self.read_json()
            item = body.get("item") if isinstance(body.get("item"), dict) else body
            res = FRONTDESK.dispatch_radar_item(item)
            self.send_json(res, status=201)
        except Exception as exc:
            self.send_json({"error": str(exc)}, status=400)


class ConversationCancelHandler(JsonHandler):
    def post(self, conv_id):
        ok = ENGINES.cancel_turn(conv_id)
        self.send_json({"ok": ok})


class ConversationQueueItemHandler(JsonHandler):
    def patch(self, conv_id, item_id):
        try:
            body = self.read_json()
            item, snap = ENGINES.update_queued(conv_id, item_id, body.get("text") or "")
            if item is None:
                return self.send_json({"error": "Queued item not found"}, status=404)
            self.send_json({"ok": True, "item": item, "queue": snap})
        except Exception as exc:
            self.send_json({"error": str(exc)}, status=400)

    def delete(self, conv_id, item_id):
        ok = ENGINES.remove_queued(conv_id, item_id)
        self.send_json({"ok": ok, "queue": ENGINES.list_queue(conv_id)})


class ConversationQueuePinHandler(JsonHandler):
    def post(self, conv_id, item_id):
        ok, snap = ENGINES.pin_queued(conv_id, item_id)
        if not ok:
            return self.send_json({"error": "Queued item not found"}, status=404)
        self.send_json({"ok": True, "queue": snap})


class ConversationQueueSendNowHandler(JsonHandler):
    def post(self, conv_id, item_id):
        ok = ENGINES.send_queued_now(conv_id, item_id)
        if not ok:
            return self.send_json({"error": "Queued item not found"}, status=404)
        self.send_json({"ok": True, "queue": ENGINES.list_queue(conv_id)})


class ConversationSideChatHandler(JsonHandler):
    def get(self, parent_conv_id):
        sc = STORE.get_side_chat(parent_conv_id)
        if not sc:
            return self.send_json({"conversation": None, "messages": []})
        msgs, _, _, _ = STORE.list_messages_page(sc["id"], limit=60)
        active = ENGINES.get_active_turn(sc["id"])
        if active:
            msgs.append(active)
        self.send_json({"conversation": sc, "messages": msgs})

    def post(self, parent_conv_id):
        try:
            body = self.read_json()
            reset = bool(body.get("reset"))
            if reset:
                old = STORE.get_side_chat(parent_conv_id)
                if old:
                    ENGINES.clear_queue(old["id"])
                    ENGINES.cancel_turn(old["id"])
            sc = STORE.create_or_get_side_chat(parent_conv_id, reset=reset)
            msgs, _, _, _ = STORE.list_messages_page(sc["id"], limit=60)
            active = ENGINES.get_active_turn(sc["id"])
            if active:
                msgs.append(active)
            self.send_json({"conversation": sc, "messages": msgs}, status=201 if reset else 200)
        except Exception as exc:
            self.send_json({"error": str(exc)}, status=400)

    def delete(self, parent_conv_id):
        old = STORE.get_side_chat(parent_conv_id)
        if old:
            ENGINES.clear_queue(old["id"])
            ENGINES.cancel_turn(old["id"])
            STORE.delete_conversation(old["id"])
        self.send_json({"ok": True})


class DispatchHandler(JsonHandler):
    def post(self):
        try:
            body = self.read_json()
            auto_wt = body.get("auto_worktree") if "auto_worktree" in body else None
            res = ORCH.dispatch_task(
                prompt=body.get("prompt") or "",
                title=body.get("title") or "",
                cli_type=body.get("cli_type") or "agy",
                purpose=body.get("purpose") or "开发实现",
                project_prefix=body.get("project_prefix") or "",
                cwd=body.get("cwd") or "",
                model_id=body.get("model_id"),
                thought_level=body.get("thought_level") or "high",
                create_todo=body.get("create_todo", True),
                auto_start=body.get("auto_start", True),
                images=body.get("images") or [],
                auto_worktree=auto_wt,
                base_ref=body.get("base_ref") or "",
            )
            self.send_json({"ok": True, **res}, status=201)
        except Exception as exc:
            self.send_json({"error": str(exc)}, status=400)


class MainSpeakHandler(JsonHandler):
    def post(self):
        try:
            body = self.read_json()
            text = (body.get("text") or "").strip()
            if not text:
                return self.send_json({"error": "Empty text"}, status=400)
            msg = ORCH.speak_proactively(
                kind=body.get("kind") or "proactive",
                title=body.get("title") or "Personal Agent 主动消息",
                markdown_text=text,
                meta=body.get("meta") or {},
            )
            self.send_json({"ok": True, "message": msg}, status=201)
        except Exception as exc:
            self.send_json({"error": str(exc)}, status=400)


class FleetDemoHandler(JsonHandler):
    def post(self):
        body = self.read_json()
        action = body.get("action") or "seed"
        if action == "clear":
            removed = STORE.clear_demo_sessions()
            broadcast_event({"type": "fleet_reloaded"})
            return self.send_json({"ok": True, "removed": removed, "fleetStats": STORE.get_fleet_stats()})
        count = int(body.get("count") or 120)
        created = STORE.seed_demo_fleet(count=count)
        broadcast_event({"type": "fleet_reloaded"})
        self.send_json({"ok": True, "created": created, "fleetStats": STORE.get_fleet_stats()})


class TodosHandler(JsonHandler):
    def get(self):
        status = self.get_query_argument("status", "all")
        self.send_json(
            {
                "todos": STORE.list_todos(status=status),
                "markdown": STORE.get_todo_markdown(),
                "path": str(STORE.todo_md_path),
            }
        )

    def post(self):
        try:
            body = self.read_json()
            todo = STORE.create_todo(
                title=body.get("title") or "Untitled Task",
                purpose=body.get("purpose") or "开发实现",
                project_prefix=body.get("project_prefix") or "",
                cli_type=body.get("cli_type") or "agy",
                linked_conv_id=body.get("linked_conv_id") or "",
                cwd=body.get("cwd") or "",
                status=body.get("status") or "todo",
                progress=body.get("progress") or 0,
                priority=body.get("priority") or "normal",
                source=body.get("source") or "manual",
                summary=body.get("summary") or "",
            )
            ORCH.invalidate_world_state()
            broadcast_event({"type": "todos_changed", "todos": STORE.list_todos()})
            self.send_json({"todo": todo}, status=201)
        except Exception as exc:
            self.send_json({"error": str(exc)}, status=400)


class TodoItemHandler(JsonHandler):
    def patch(self, todo_id):
        body = self.read_json()
        updated = STORE.update_todo(todo_id, **body)
        if not updated:
            return self.send_json({"error": "Not found"}, status=404)
        ORCH.invalidate_world_state()
        broadcast_event({"type": "todos_changed", "todos": STORE.list_todos()})
        self.send_json({"todo": updated})

    def delete(self, todo_id):
        STORE.delete_todo(todo_id)
        ORCH.invalidate_world_state()
        broadcast_event({"type": "todos_changed", "todos": STORE.list_todos()})
        self.send_json({"ok": True})


class TodoDispatchHandler(JsonHandler):
    def post(self, todo_id):
        try:
            res = FRONTDESK.dispatch_todo_item(todo_id)
            self.send_json(res, status=201)
        except Exception as exc:
            self.send_json({"error": str(exc)}, status=400)


class RadarHandler(JsonHandler):
    def get(self):
        self.send_json({"watches": STORE.list_watches(), "recent": STORE.list_radar_recent(40)})


class RadarWatchesHandler(JsonHandler):
    def post(self):
        try:
            body = self.read_json()
            w = STORE.add_watch(
                topic=body.get("topic") or body.get("query") or "",
                kind=body.get("kind") or "arxiv",
                query=body.get("query") or body.get("topic") or "",
                interval_min=body.get("interval_min") or 120,
            )
            broadcast_event({"type": "radar_updated", "watches": STORE.list_watches(), "recent": STORE.list_radar_recent(30)})
            self.send_json({"watch": w}, status=201)
        except Exception as exc:
            self.send_json({"error": str(exc)}, status=400)


class RadarWatchItemHandler(JsonHandler):
    def patch(self, watch_id):
        body = self.read_json()
        w = STORE.update_watch(watch_id, **body)
        if not w:
            return self.send_json({"error": "Not found"}, status=404)
        broadcast_event({"type": "radar_updated", "watches": STORE.list_watches(), "recent": STORE.list_radar_recent(30)})
        self.send_json({"watch": w})

    def delete(self, watch_id):
        STORE.delete_watch(watch_id)
        broadcast_event({"type": "radar_updated", "watches": STORE.list_watches(), "recent": STORE.list_radar_recent(30)})
        self.send_json({"ok": True})


class RadarCheckHandler(JsonHandler):
    def post(self):
        body = self.read_json()
        watch_id = body.get("watch_id")
        speak = body.get("speak", True)
        if body.get("async", False):
            threading.Thread(target=RADAR.check_now, args=(watch_id, speak), daemon=True).start()
            return self.send_json({"ok": True, "started": True})
        res = RADAR.check_now(watch_id=watch_id, speak=speak)
        ORCH.invalidate_world_state()
        self.send_json({"ok": True, **res})


class FeishuChatsHandler(JsonHandler):
    def get(self):
        limit = int(self.get_query_argument("limit", "30"))
        self.send_json(FEISHU.list_chats(limit=limit))


class FeishuMessagesHandler(JsonHandler):
    def get(self):
        q = self.get_query_argument("q", "")
        limit = int(self.get_query_argument("limit", "60"))
        self.send_json({"messages": STORE.list_feishu_messages(limit=limit, q=q)})


class FeishuSyncHandler(JsonHandler):
    def post(self):
        body = self.read_json()
        res = FEISHU.sync_messages(
            query=body.get("query") or "",
            chat_id=body.get("chat_id") or "",
            is_at_me=bool(body.get("is_at_me", False)),
            limit=int(body.get("limit") or 20),
            notify_main=bool(body.get("notify_main", True)),
        )
        ORCH.invalidate_world_state()
        self.send_json(res)


class FeishuToTodoHandler(JsonHandler):
    def post(self, message_id):
        msgs = STORE.list_feishu_messages(limit=200)
        target = next((m for m in msgs if m["message_id"] == message_id), None)
        if not target:
            return self.send_json({"error": "Message not found"}, status=404)
        title = f"[飞书·{target['chat_name']}] {target['sender_name']}: {target['content'][:50]}"
        todo = STORE.create_todo(
            title=title,
            purpose="文档与纪要",
            project_prefix="Feishu",
            cli_type="agy",
            status="todo",
            progress=0,
            source="feishu",
            summary=target["content"][:400],
        )
        STORE.link_feishu_todo(message_id, todo["id"])
        broadcast_event({"type": "todos_changed", "todos": STORE.list_todos()})
        broadcast_event({"type": "feishu_updated", "messages": STORE.list_feishu_messages(60)})
        self.send_json({"ok": True, "todo": todo}, status=201)


class MemoryWikiHandler(JsonHandler):
    def get(self):
        rel = self.get_query_argument("rel", "").strip()
        if rel:
            try:
                _, target = _safe_resolve_under(str(MEMORY_WIKI.get_root()), rel)
                if not target.is_file():
                    return self.send_json({"error": "Not found"}, status=404)
                return self.send_json({"rel": rel, "content": target.read_text(encoding="utf-8", errors="replace")[:65536]})
            except Exception as exc:
                return self.send_json({"error": str(exc)}, status=400)
        self.send_json(_memory_wiki_status())


class MemoryWikiConfigHandler(JsonHandler):
    def post(self):
        body = self.read_json()
        try:
            res = MEMORY_WIKI.update_config(
                enabled=body.get("enabled") if "enabled" in body else None,
                root=body.get("root") if "root" in body else None,
                auto_curate=body.get("autoCurate") if "autoCurate" in body else None,
                curate_hour=body.get("curateHour") if "curateHour" in body else None,
                archive_dir=body.get("archiveDir") if "archiveDir" in body else None,
                init_if_missing=bool(body.get("initIfMissing", True)),
                sync_hooks=bool(body.get("syncHooks", True)),
            )
        except ValueError as exc:
            return self.send_json({"ok": False, "error": str(exc)}, status=400)
        except Exception as exc:
            return self.send_json({"ok": False, "error": str(exc)}, status=500)
        ORCH.invalidate_world_state()
        status = _memory_wiki_status()
        broadcast_event({"type": "memory_updated", "memoryWiki": status})
        self.send_json({"ok": True, "memoryWiki": status, "init": res.get("init"), "hookSync": res.get("hookSync")})


class MemoryWikiHooksSyncHandler(JsonHandler):
    def post(self):
        res = MEMORY_WIKI.sync_cli_hooks(enabled=MEMORY_WIKI.is_enabled())
        status = _memory_wiki_status()
        broadcast_event({"type": "memory_updated", "memoryWiki": status})
        self.send_json({"ok": bool(res.get("ok")), "hookSync": res, "memoryWiki": status})


class MemoryWikiLintHandler(JsonHandler):
    def post(self):
        res = lint_wiki(MEMORY_WIKI.get_root())
        status = _memory_wiki_status()
        broadcast_event({"type": "memory_updated", "memoryWiki": status})
        self.send_json({"ok": res["ok"], "lint": res, "memoryWiki": status})


class MemoryWikiCurateHandler(JsonHandler):
    def post(self):
        body = self.read_json()
        res = MEMORY_WIKI.trigger_curate(ORCH, force=bool(body.get("force", False)))
        status = _memory_wiki_status()
        broadcast_event({"type": "memory_updated", "memoryWiki": status})
        self.send_json({**res, "memoryWiki": status}, status=200 if res.get("ok") else 400)


class MemoryWikiInboxHandler(JsonHandler):
    def post(self):
        body = self.read_json()
        title = str(body.get("title") or "").strip()
        content = str(body.get("content") or "").strip()
        if not content:
            return self.send_json({"ok": False, "error": "便签内容不能为空"}, status=400)
        res = MEMORY_WIKI.add_inbox_note(title or "快速便签", content, engine="miko")
        status = _memory_wiki_status()
        broadcast_event({"type": "memory_updated", "memoryWiki": status})
        self.send_json({**res, "memoryWiki": status}, status=201)


# ---------- Git Worktree Management ----------
class WorktreesHandler(JsonHandler):
    async def get(self):
        include_main = self.get_query_argument("include_main", "0") in ("1", "true", "yes")
        force = self.get_query_argument("force", "0") in ("1", "true", "yes")
        loop = tornado.ioloop.IOLoop.current()
        try:
            items = await loop.run_in_executor(None, lambda: WORKTREES.list_worktrees(include_main=include_main, force=force))
            self.send_json({"worktrees": items, "config": WORKTREES.get_config()})
        except Exception as exc:
            self.send_json({"error": str(exc)}, status=400)

    async def post(self):
        try:
            body = self.read_json()
            repo_cwd = (body.get("cwd") or body.get("repo_cwd") or "").strip()
            title = (body.get("title") or "").strip()
            branch = (body.get("branch") or "").strip()
            base_ref = (body.get("base_ref") or "").strip()
            create_session = bool(body.get("create_session", False))
            loop = tornado.ioloop.IOLoop.current()
            meta = await loop.run_in_executor(
                None,
                lambda: WORKTREES.create_worktree(repo_cwd=repo_cwd, title=title, branch_name=branch, base_ref=base_ref),
            )
            conv = None
            if create_session:
                main_proj = STORE.add_project(meta["repo_root"])
                conv = STORE.create_conversation(
                    project_id=main_proj["id"] if main_proj else None,
                    title=title or f"Worktree · {meta['branch']}",
                    cli_type=body.get("cli_type") or "agy",
                    purpose=body.get("purpose") or "开发实现",
                    project_prefix=body.get("project_prefix") or "",
                    project_name=meta["repo_name"],
                    cwd=meta["path"],
                    permission_mode=body.get("permission_mode") or "auto",
                    model_id=body.get("model_id"),
                    thought_level=body.get("thought_level") or "high",
                )
                WORKTREES.bind_conversation(meta["path"], conv["id"])
                broadcast_event({"type": "conversation_created", "conversation": conv})
            self.send_json({"ok": True, "worktree": meta, "conversation": conv}, status=201)
        except Exception as exc:
            self.send_json({"error": str(exc)}, status=400)


class WorktreeConfigHandler(JsonHandler):
    def get(self):
        self.send_json({"config": WORKTREES.get_config()})

    def patch(self):
        try:
            body = self.read_json()
            cfg = WORKTREES.update_config(body)
            self.send_json({"ok": True, "config": cfg})
        except Exception as exc:
            self.send_json({"error": str(exc)}, status=400)


class WorktreeDiffHandler(JsonHandler):
    async def get(self):
        cwd = self.get_query_argument("cwd", "").strip()
        conv_id = self.get_query_argument("conv_id", "").strip()
        base_ref = self.get_query_argument("base", "").strip()
        if not cwd and conv_id:
            conv = STORE.get_conversation(conv_id)
            if conv:
                cwd = (conv.get("cwd") or "").strip()
        if not cwd:
            return self.send_json({"error": "Missing cwd or conv_id"}, status=400)
        loop = tornado.ioloop.IOLoop.current()
        try:
            diff_data = await loop.run_in_executor(None, WORKTREES.get_worktree_diff, cwd, base_ref)
            self.send_json(diff_data)
        except Exception as exc:
            self.send_json({"error": str(exc)}, status=400)


class WorktreePrHandler(JsonHandler):
    async def post(self):
        try:
            body = self.read_json()
            wt_path = (body.get("path") or body.get("cwd") or "").strip()
            if not wt_path:
                return self.send_json({"error": "Missing worktree path"}, status=400)
            loop = tornado.ioloop.IOLoop.current()
            res = await loop.run_in_executor(
                None,
                lambda: WORKTREES.create_pr_or_mr(
                    wt_path=wt_path,
                    title=body.get("title") or "",
                    body=body.get("body") or "",
                    target_branch=body.get("target_branch") or "",
                    commit_message=body.get("commit_message") or "",
                    auto_commit=bool(body.get("auto_commit", True)),
                    push=bool(body.get("push", True)),
                ),
            )
            pr_url = res.get("pr_url") or ""
            conv_id = (body.get("conv_id") or "").strip()
            if pr_url and conv_id:
                iss = STORE.get_issue_by_conv(conv_id)
                if iss:
                    STORE.update_issue(iss["id"], pr_url=pr_url)
                    broadcast_event({"type": "issues_updated", "issues": STORE.list_issues(limit=120)})
            self.send_json(res)
        except Exception as exc:
            self.send_json({"error": str(exc)}, status=400)


class WorktreeRemoveHandler(JsonHandler):
    async def post(self):
        try:
            body = self.read_json()
            wt_path = (body.get("path") or "").strip()
            if not wt_path:
                return self.send_json({"error": "Missing worktree path"}, status=400)
            force = bool(body.get("force", False))
            delete_branch = bool(body.get("delete_branch", True))
            loop = tornado.ioloop.IOLoop.current()
            res = await loop.run_in_executor(
                None,
                lambda: WORKTREES.remove_worktree(wt_path, force=force, delete_branch=delete_branch),
            )
            self.send_json(res)
        except Exception as exc:
            self.send_json({"error": str(exc)}, status=400)


# ---------- Bidirectional External Issue Tracker ----------
class IssuesHandler(JsonHandler):
    def get(self):
        provider = self.get_query_argument("provider", "all")
        state = self.get_query_argument("state", "all")
        self.send_json({"issues": STORE.list_issues(provider=provider, state=state, limit=120), "config": ISSUES.get_public_config()})


class IssueConfigHandler(JsonHandler):
    def get(self):
        self.send_json({"config": ISSUES.get_public_config()})

    def patch(self):
        try:
            body = self.read_json()
            cfg = ISSUES.update_config(body)
            self.send_json({"ok": True, "config": cfg})
        except Exception as exc:
            self.send_json({"error": str(exc)}, status=400)


class IssueSyncHandler(JsonHandler):
    async def post(self):
        try:
            body = self.read_json()
            provider = (body.get("provider") or "all").strip()
            repo = (body.get("repo") or "").strip()
            loop = tornado.ioloop.IOLoop.current()
            res = await loop.run_in_executor(None, ISSUES.sync_provider, provider, repo)
            self.send_json(res)
        except Exception as exc:
            self.send_json({"error": str(exc)}, status=400)


class IssueImportHandler(JsonHandler):
    async def post(self):
        try:
            body = self.read_json()
            loop = tornado.ioloop.IOLoop.current()
            res = await loop.run_in_executor(
                None,
                lambda: ISSUES.import_issue(
                    url=body.get("url") or "",
                    title=body.get("title") or "",
                    description=body.get("description") or "",
                    provider=body.get("provider") or "",
                    issue_key=body.get("issue_key") or "",
                    repo=body.get("repo") or "",
                    cwd=body.get("cwd") or "",
                ),
            )
            self.send_json(res, status=201)
        except Exception as exc:
            self.send_json({"error": str(exc)}, status=400)


class IssueItemHandler(JsonHandler):
    def patch(self, issue_id):
        try:
            body = self.read_json()
            updated = STORE.update_issue(issue_id, **body)
            if not updated:
                return self.send_json({"error": "Issue not found"}, status=404)
            broadcast_event({"type": "issues_updated", "issues": STORE.list_issues(limit=120)})
            self.send_json({"ok": True, "issue": updated})
        except Exception as exc:
            self.send_json({"error": str(exc)}, status=400)

    def delete(self, issue_id):
        ok = STORE.delete_issue(issue_id)
        if not ok:
            return self.send_json({"error": "Issue not found"}, status=404)
        broadcast_event({"type": "issues_updated", "issues": STORE.list_issues(limit=120)})
        self.send_json({"ok": True})


class IssueDispatchHandler(JsonHandler):
    async def post(self, issue_id):
        try:
            body = self.read_json()
            loop = tornado.ioloop.IOLoop.current()
            res = await loop.run_in_executor(
                None,
                lambda: ISSUES.dispatch_issue(
                    issue_id=issue_id,
                    cli_type=body.get("cli_type") or "agy",
                    cwd=body.get("cwd") or "",
                    model_id=body.get("model_id"),
                    thought_level=body.get("thought_level") or "high",
                    auto_worktree=bool(body.get("auto_worktree", True)),
                ),
            )
            self.send_json(res, status=201)
        except Exception as exc:
            self.send_json({"error": str(exc)}, status=400)


class IssueCommentHandler(JsonHandler):
    async def post(self, issue_id):
        try:
            body = self.read_json()
            loop = tornado.ioloop.IOLoop.current()
            res = await loop.run_in_executor(
                None,
                lambda: ISSUES.post_comment_to_issue(
                    issue_id=issue_id,
                    body=body.get("body") or "",
                    close_issue=bool(body.get("close_issue", False)),
                ),
            )
            self.send_json(res)
        except Exception as exc:
            self.send_json({"error": str(exc)}, status=400)


class PermissionResolveHandler(JsonHandler):
    def post(self, perm_id):
        body = self.read_json()
        ok = ENGINES.resolve_permission(perm_id, body.get("decision", "allow"))
        self.send_json({"ok": ok}, status=200 if ok else 404)


class ProjectTreeHandler(JsonHandler):
    def get(self):
        cwd = self.get_query_argument("cwd", str(HOME_DIR))
        rel = self.get_query_argument("rel", "")
        try:
            root, target = _safe_resolve_under(cwd, rel)
            if not target.is_dir():
                return self.send_json({"error": "Not a directory"}, status=400)
            items = []
            for entry in os.scandir(target):
                name = entry.name
                if name.startswith(".") or name in SKIP_DIRS:
                    continue
                low = name.lower()
                if any(s in low for s in LocalFileHandler._BLOCKED_NAME_SUBSTRS):
                    continue
                try:
                    is_dir = entry.is_dir(follow_symlinks=False)
                    size = 0 if is_dir else entry.stat(follow_symlinks=False).st_size
                except OSError:
                    continue
                try:
                    rel_path = str(pathlib.Path(entry.path).resolve().relative_to(root))
                except ValueError:
                    rel_path = os.path.relpath(entry.path, str(root))
                items.append({"name": name, "rel": rel_path, "isDir": is_dir, "size": size})
            items.sort(key=lambda x: (not x["isDir"], x["name"].lower()))
            self.send_json({"cwd": str(root), "rel": rel, "items": items[:400]})
        except Exception as exc:
            self.send_json({"error": str(exc)}, status=400)


class ProjectFileHandler(JsonHandler):
    def get(self):
        cwd = self.get_query_argument("cwd", str(HOME_DIR))
        rel = self.get_query_argument("rel", "")
        try:
            _, target = _safe_resolve_under(cwd, rel)
            if not target.is_file():
                return self.send_json({"error": "Not a file"}, status=404)
            raw = target.read_bytes()[:MAX_FILE_BYTES]
            if b"\x00" in raw[:4096]:
                return self.send_json({"rel": rel, "name": target.name, "binary": True, "content": ""})
            self.send_json({"rel": rel, "name": target.name, "binary": False, "content": raw.decode("utf-8", errors="replace")})
        except Exception as exc:
            self.send_json({"error": str(exc)}, status=400)


@tornado.web.stream_request_body
class FsUploadHandler(JsonHandler):
    """Stream-upload files directly into an allowed workspace folder with atomic rename and zero size cap."""

    _STREAM_MAX_BODY_BYTES = 1024 * 1024 * 1024 * 1024  # 1 TiB — effectively unlimited

    @staticmethod
    def _is_allowed_dir(path: pathlib.Path) -> bool:
        if not any(path == r or r in path.parents for r in LocalFileHandler._ALLOWED_ROOTS):
            return False
        if any(p in LocalFileHandler._BLOCKED_DIRS for p in path.parts):
            return False
        return True

    @staticmethod
    def _clean_segment(seg: str) -> str:
        s = (seg or "").strip().replace("\x00", "").replace("/", "_").replace("\\", "_")
        if not s or s in (".", ".."):
            return ""
        return s[:200]

    @staticmethod
    def _pick_non_colliding(dest_dir: pathlib.Path, filename: str, overwrite: bool) -> pathlib.Path:
        candidate = dest_dir / filename
        if overwrite or not candidate.exists():
            return candidate
        stem = candidate.stem
        suffix = candidate.suffix
        for idx in range(1, 10000):
            alt = dest_dir / f"{stem} ({idx}){suffix}"
            if not alt.exists():
                return alt
        return dest_dir / f"{stem}_{uuid.uuid4().hex[:6]}{suffix}"

    def prepare(self):
        self._upload_fh = None
        self._part_path: Optional[pathlib.Path] = None
        self._dest_dir: Optional[pathlib.Path] = None
        self._final_name = ""
        self._overwrite = False
        self._upload_size = 0
        self._upload_done = False
        self._upload_err: Optional[str] = None
        self._upload_err_status = 400

        super().prepare()
        if self._finished:
            return
        if self.request.connection is not None:
            self.request.connection.set_max_body_size(self._STREAM_MAX_BODY_BYTES)

        raw_dir = (self.get_query_argument("dir", "") or "").strip()
        if not raw_dir:
            self.send_json({"error": "Missing target directory"}, status=400)
            return
        try:
            base_dir = pathlib.Path(raw_dir).expanduser().resolve()
        except Exception:
            self.send_json({"error": "Invalid target directory"}, status=400)
            return
        if not self._is_allowed_dir(base_dir):
            self.send_json({"error": "Access denied"}, status=403)
            return
        if not base_dir.is_dir():
            self.send_json({"error": "Target directory not found"}, status=404)
            return

        q_name = self.get_query_argument("name", default="")
        h_name = urllib.parse.unquote(self.request.headers.get("X-File-Name") or "")
        q_rel = (self.get_query_argument("rel", default="") or "").strip().replace("\\", "/")
        self._overwrite = self.get_query_argument("overwrite", default="0") in ("1", "true", "yes")

        sub_parts: list[str] = []
        if q_rel:
            raw_parts = [p for p in q_rel.split("/") if p]
            if any(p in (".", "..") for p in raw_parts):
                self.send_json({"error": "Invalid relative path"}, status=400)
                return
            if len(raw_parts) > 1:
                for p in raw_parts[:-1]:
                    clean_p = self._clean_segment(p)
                    if not clean_p or clean_p in LocalFileHandler._BLOCKED_DIRS:
                        self.send_json({"error": "Blocked directory segment"}, status=403)
                        return
                    sub_parts.append(clean_p)
            leaf_name = self._clean_segment(raw_parts[-1]) if raw_parts else ""
        else:
            leaf_name = self._clean_segment(pathlib.Path(q_name or h_name).name)

        if not leaf_name:
            leaf_name = "upload.bin"

        low_leaf = leaf_name.lower()
        if any(s in low_leaf for s in LocalFileHandler._BLOCKED_NAME_SUBSTRS):
            self.send_json({"error": "Protected filename cannot be uploaded"}, status=403)
            return

        dest_dir = base_dir
        for sp in sub_parts:
            dest_dir = dest_dir / sp
        try:
            dest_dir.mkdir(parents=True, exist_ok=True)
            resolved_dest = dest_dir.resolve()
            if resolved_dest != base_dir and base_dir not in resolved_dest.parents:
                self.send_json({"error": "Path escapes target directory"}, status=403)
                return
            if not self._is_allowed_dir(resolved_dest):
                self.send_json({"error": "Access denied"}, status=403)
                return
            self._dest_dir = resolved_dest
            self._final_name = leaf_name
            self._part_path = resolved_dest / f".miko-upload-{uuid.uuid4().hex[:10]}.part"
            self._upload_fh = open(self._part_path, "wb")
        except Exception as exc:
            self._upload_err = str(exc)
            self._upload_err_status = 500

    def data_received(self, chunk: bytes):
        if self._finished or self._upload_err or not chunk:
            return
        if self._upload_fh is not None:
            try:
                self._upload_fh.write(chunk)
                self._upload_size += len(chunk)
            except Exception as exc:
                self._upload_err = str(exc)
                self._upload_err_status = 500

    def _cleanup_partial(self):
        fh = getattr(self, "_upload_fh", None)
        if fh is not None:
            self._upload_fh = None
            try:
                fh.close()
            except Exception:
                pass
        part = getattr(self, "_part_path", None)
        if part is not None and not getattr(self, "_upload_done", False):
            try:
                part.unlink(missing_ok=True)
            except Exception:
                pass

    def on_connection_close(self):
        self._cleanup_partial()

    def on_finish(self):
        self._cleanup_partial()

    def post(self):
        try:
            if self._upload_err:
                self._cleanup_partial()
                return self.send_json({"error": self._upload_err}, status=self._upload_err_status)
            if self._upload_fh is not None:
                self._upload_fh.close()
                self._upload_fh = None
            if self._part_path is None or self._dest_dir is None:
                self._cleanup_partial()
                return self.send_json({"error": "Upload not initialized"}, status=400)
            final_path = self._pick_non_colliding(self._dest_dir, self._final_name, self._overwrite)
            os.replace(self._part_path, final_path)
            self._upload_done = True
            self.send_json(
                {
                    "ok": True,
                    "path": str(final_path),
                    "dir": str(self._dest_dir),
                    "name": final_path.name,
                    "size": self._upload_size,
                },
                status=201,
            )
        except Exception as exc:
            self._cleanup_partial()
            self.send_json({"error": str(exc)}, status=500)


class FsDownloadDirHandler(tornado.web.RequestHandler):
    """Authenticated streaming folder download as a .zip archive."""

    _CHUNK_BYTES = 512 * 1024
    _SKIP_ARCHIVE_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", ".mypy_cache", ".pytest_cache"}
    _STORE_ONLY_EXTS = {
        ".mp4", ".mov", ".mkv", ".avi", ".webm", ".m4v",
        ".png", ".jpg", ".jpeg", ".webp", ".gif", ".avif", ".heic",
        ".mp3", ".m4a", ".ogg", ".flac", ".aac",
        ".zip", ".gz", ".tgz", ".bz2", ".xz", ".7z", ".rar", ".zst",
        ".pdf", ".woff2", ".blend", ".exr", ".glb",
    }

    @classmethod
    def _build_zip(cls, target_dir: pathlib.Path, out_zip: pathlib.Path) -> tuple[int, int]:
        file_count = 0
        with zipfile.ZipFile(out_zip, mode="w", compression=zipfile.ZIP_DEFLATED, allowZip64=True) as zf:
            for cur_root, dirnames, filenames in os.walk(target_dir, followlinks=False):
                cur_path = pathlib.Path(cur_root)
                # Filter out blocked / VCS / cache directories in-place
                kept_dirs = []
                for d in sorted(dirnames):
                    if d in cls._SKIP_ARCHIVE_DIRS or d in LocalFileHandler._BLOCKED_DIRS:
                        continue
                    d_path = cur_path / d
                    if d_path.is_symlink():
                        continue
                    kept_dirs.append(d)
                dirnames[:] = kept_dirs

                rel_dir = cur_path.relative_to(target_dir)
                if rel_dir != pathlib.Path(".") and not filenames and not kept_dirs:
                    zf.writestr(zipfile.ZipInfo(rel_dir.as_posix().rstrip("/") + "/"), b"")

                for fname in sorted(filenames):
                    if fname.startswith(".miko-upload-") and fname.endswith(".part"):
                        continue
                    low = fname.lower()
                    if any(s in low for s in LocalFileHandler._BLOCKED_NAME_SUBSTRS):
                        continue
                    fpath = cur_path / fname
                    if fpath.is_symlink():
                        try:
                            resolved = fpath.resolve()
                            if not any(resolved == r or r in resolved.parents for r in LocalFileHandler._ALLOWED_ROOTS):
                                continue
                            if not resolved.is_file():
                                continue
                        except OSError:
                            continue
                    elif not fpath.is_file():
                        continue
                    arcname = (rel_dir / fname).as_posix() if rel_dir != pathlib.Path(".") else fname
                    compress = zipfile.ZIP_STORED if fpath.suffix.lower() in cls._STORE_ONLY_EXTS else zipfile.ZIP_DEFLATED
                    try:
                        zf.write(fpath, arcname=arcname, compress_type=compress)
                        file_count += 1
                    except OSError:
                        continue
        return out_zip.stat().st_size, file_count

    async def get(self):
        if not _is_authed(self):
            self.set_status(401)
            self.finish("Unauthorized")
            return
        raw_path = (self.get_query_argument("path", "") or "").strip()
        if not raw_path:
            self.set_status(400)
            self.finish("Missing path")
            return
        try:
            target = pathlib.Path(raw_path).expanduser().resolve()
        except Exception:
            self.set_status(400)
            self.finish("Invalid path")
            return
        if not any(target == r or r in target.parents for r in LocalFileHandler._ALLOWED_ROOTS):
            self.set_status(403)
            self.finish("Access denied")
            return
        if any(p in LocalFileHandler._BLOCKED_DIRS for p in target.parts):
            self.set_status(403)
            self.finish("Protected directory cannot be downloaded")
            return
        if not target.is_dir():
            self.set_status(404)
            self.finish("Directory not found")
            return

        dl_tmp_dir = get_tmp_dir() / "downloads"
        dl_tmp_dir.mkdir(parents=True, exist_ok=True)
        zip_path = dl_tmp_dir / f"miko_dir_{uuid.uuid4().hex[:10]}.zip"
        try:
            zip_size, _ = await asyncio.to_thread(self._build_zip, target, zip_path)
            arc_name = (target.name or "folder") + ".zip"
            quoted = urllib.parse.quote(arc_name)
            self.set_header("Content-Type", "application/zip")
            self.set_header("Content-Disposition", f"attachment; filename*=UTF-8''{quoted}")
            self.set_header("Content-Length", str(zip_size))
            self.set_header("X-Content-Type-Options", "nosniff")
            self.set_header("Cache-Control", "no-store")
            with zip_path.open("rb") as fp:
                while True:
                    chunk = fp.read(self._CHUNK_BYTES)
                    if not chunk:
                        break
                    self.write(chunk)
                    await self.flush()
            self.finish()
        except tornado.iostream.StreamClosedError:
            pass
        except Exception as exc:
            if not self._headers_written:
                self.set_status(500)
                self.finish(f"Archive failed: {exc}")
        finally:
            try:
                zip_path.unlink(missing_ok=True)
            except Exception:
                pass


class LocalFileHandler(JsonHandler):
    """Authenticated read-only local source code viewer for file:// links inside chat messages."""

    _ALLOWED_ROOTS = tuple(
        dict.fromkeys(
            [*(pathlib.Path(p).resolve() for p in get_home_variants()), (get_tmp_dir() / "uploads").resolve()]
        )
    )
    _BLOCKED_NAME_SUBSTRS = (
        "auth.json",
        "local_token",
        "-api-key",
        "api_key",
        "oauth-token",
        "kubeconfig",
        "id_rsa",
        "id_ed25519",
        ".env",
        "secret",
        "credentials",
    )
    _BLOCKED_DIRS = {".ssh", ".kube", ".gnupg"}
    _PROJECT_MARKERS = (".git", "go.mod", "package.json", "pyproject.toml", "Cargo.toml", "Makefile")

    @classmethod
    def _detect_project_root(cls, target: pathlib.Path) -> pathlib.Path:
        cur = target.parent
        best = cur
        for _ in range(12):
            if any((cur / m).exists() for m in cls._PROJECT_MARKERS):
                return cur
            if any(cur == r for r in cls._ALLOWED_ROOTS) or cur.parent == cur:
                break
            if not any(r in cur.parent.parents or cur.parent == r for r in cls._ALLOWED_ROOTS):
                break
            cur = cur.parent
        return best

    def get(self):
        raw_path = (self.get_query_argument("path", "") or "").strip()
        if not raw_path:
            return self.send_json({"error": "Missing path"}, status=400)
        try:
            target = pathlib.Path(raw_path).resolve()
        except Exception:
            return self.send_json({"error": "Invalid path"}, status=400)

        if not any(target == r or r in target.parents for r in self._ALLOWED_ROOTS):
            return self.send_json({"error": "Access denied"}, status=403)

        lower_name = target.name.lower()
        if any(p in self._BLOCKED_DIRS for p in target.parts) or any(
            s in lower_name for s in self._BLOCKED_NAME_SUBSTRS
        ):
            return self.send_json({"error": "Protected credential file cannot be opened"}, status=403)

        if not target.is_file():
            return self.send_json({"error": "File not found"}, status=404)

        proj_root = self._detect_project_root(target)
        try:
            rel_path = str(target.relative_to(proj_root))
        except ValueError:
            rel_path = target.name

        try:
            size = target.stat().st_size
            limit = 1024 * 1024
            raw = target.read_bytes()
            truncated = len(raw) > limit
            if truncated:
                raw = raw[:limit]
            if b"\x00" in raw[:4096]:
                return self.send_json(
                    {
                        "path": str(target),
                        "name": target.name,
                        "ext": target.suffix.lower(),
                        "projectRoot": str(proj_root),
                        "projectName": proj_root.name or str(proj_root),
                        "relPath": rel_path,
                        "size": size,
                        "binary": True,
                        "truncated": False,
                        "content": "",
                    }
                )
            text = raw.decode("utf-8", errors="replace")
            self.send_json(
                {
                    "path": str(target),
                    "name": target.name,
                    "ext": target.suffix.lower(),
                    "projectRoot": str(proj_root),
                    "projectName": proj_root.name or str(proj_root),
                    "relPath": rel_path,
                    "size": size,
                    "binary": False,
                    "truncated": truncated,
                    "content": text,
                }
            )
        except Exception as exc:
            self.send_json({"error": str(exc)}, status=500)


class LocalImageHandler(tornado.web.RequestHandler):
    """Authenticated read-only image streamer for synced user-uploaded CLI attachments."""

    def get(self):
        if not _is_authed(self):
            self.set_status(401)
            self.finish("Unauthorized")
            return
        raw_path = (self.get_query_argument("path", "") or "").strip()
        if not raw_path:
            self.set_status(400)
            self.finish("Missing path")
            return
        try:
            target = pathlib.Path(raw_path).resolve()
        except Exception:
            self.set_status(400)
            self.finish("Invalid path")
            return
        ext = target.suffix.lower()
        mime = _IMAGE_MIME_BY_EXT.get(ext)
        if not mime:
            self.set_status(403)
            self.finish("Unsupported image type")
            return
        allowed = False
        for root in _ALLOWED_IMAGE_ROOTS:
            try:
                target.relative_to(root)
                allowed = True
                break
            except ValueError:
                continue
        if not allowed or not target.is_file():
            self.set_status(404)
            self.finish("Not found")
            return
        try:
            if target.stat().st_size > 20 * 1024 * 1024:
                self.set_status(413)
                self.finish("Image too large")
                return
            data = target.read_bytes()
        except OSError:
            self.set_status(404)
            self.finish("Read failed")
            return
        self.set_header("Content-Type", mime)
        self.set_header("Cache-Control", "private, max-age=3600")
        self.finish(data)


class LocalRawAssetHandler(tornado.web.RequestHandler):
    """Authenticated read-only streaming raw file server with HTTP Range support (images, HTML + relative assets, Markdown media, PDF, video/audio, downloads)."""

    _MAX_STREAM_BYTES = 10 * 1024 * 1024 * 1024  # 10 GiB (streamed in 512 KiB chunks)
    _CHUNK_BYTES = 512 * 1024

    _EXTRA_MIME = {
        ".html": "text/html; charset=utf-8",
        ".htm": "text/html; charset=utf-8",
        ".svg": "image/svg+xml",
        ".png": "image/png",
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
        ".webp": "image/webp",
        ".gif": "image/gif",
        ".avif": "image/avif",
        ".ico": "image/x-icon",
        ".bmp": "image/bmp",
        ".pdf": "application/pdf",
        ".mp4": "video/mp4",
        ".webm": "video/webm",
        ".mov": "video/quicktime",
        ".mp3": "audio/mpeg",
        ".wav": "audio/wav",
        ".m4a": "audio/mp4",
        ".ogg": "audio/ogg",
        ".css": "text/css; charset=utf-8",
        ".js": "application/javascript; charset=utf-8",
        ".mjs": "application/javascript; charset=utf-8",
        ".json": "application/json; charset=utf-8",
        ".md": "text/markdown; charset=utf-8",
        ".woff2": "font/woff2",
        ".woff": "font/woff",
        ".zip": "application/zip",
        ".blend": "application/octet-stream",
        ".exr": "image/x-exr",
        ".glb": "model/gltf-binary",
        ".gltf": "model/gltf+json",
    }

    def _resolve_target(self, subpath):
        if not _is_authed(self):
            self.set_status(401)
            self.finish("Unauthorized")
            return None
        raw = urllib.parse.unquote(subpath or "").lstrip("/")
        if not raw:
            self.set_status(400)
            self.finish("Missing path")
            return None
        try:
            target = pathlib.Path("/" + raw).resolve()
        except Exception:
            self.set_status(400)
            self.finish("Invalid path")
            return None
        if not any(target == r or r in target.parents for r in LocalFileHandler._ALLOWED_ROOTS):
            self.set_status(403)
            self.finish("Access denied")
            return None
        lower_name = target.name.lower()
        if any(p in LocalFileHandler._BLOCKED_DIRS for p in target.parts) or any(
            s in lower_name for s in LocalFileHandler._BLOCKED_NAME_SUBSTRS
        ):
            self.set_status(403)
            self.finish("Protected file cannot be accessed")
            return None
        if not target.is_file():
            self.set_status(404)
            self.finish("Not found")
            return None
        return target

    def _apply_common_headers(self, target: pathlib.Path):
        ext = target.suffix.lower()
        mime = self._EXTRA_MIME.get(ext) or mimetypes.guess_type(str(target))[0] or "application/octet-stream"
        self.set_header("Content-Type", mime)
        self.set_header("Accept-Ranges", "bytes")
        self.set_header("X-Content-Type-Options", "nosniff")
        self.set_header("Cache-Control", "private, max-age=300")
        if self.get_query_argument("download", "") in ("1", "true", "yes"):
            quoted = urllib.parse.quote(target.name)
            self.set_header("Content-Disposition", f"attachment; filename*=UTF-8''{quoted}")

    def head(self, subpath):
        target = self._resolve_target(subpath)
        if target is None:
            return
        try:
            size = target.stat().st_size
        except OSError:
            self.set_status(404)
            self.finish()
            return
        self._apply_common_headers(target)
        self.set_header("Content-Length", str(size))
        self.finish()

    async def get(self, subpath):
        target = self._resolve_target(subpath)
        if target is None:
            return
        try:
            size = target.stat().st_size
        except OSError:
            self.set_status(404)
            self.finish("Read failed")
            return
        if size > self._MAX_STREAM_BYTES:
            self.set_status(413)
            self.finish("File too large to serve")
            return

        self._apply_common_headers(target)
        start = 0
        end = size - 1
        range_hdr = (self.request.headers.get("Range") or "").strip()
        if range_hdr and size > 0:
            m = re.match(r"^bytes=(\d*)-(\d*)$", range_hdr)
            if not m or (m.group(1) == "" and m.group(2) == ""):
                self.set_status(416)
                self.set_header("Content-Range", f"bytes */{size}")
                self.finish()
                return
            if m.group(1) == "":
                suffix_len = int(m.group(2))
                start = max(0, size - suffix_len)
                end = size - 1
            else:
                start = int(m.group(1))
                end = int(m.group(2)) if m.group(2) else size - 1
            if start >= size or start > end:
                self.set_status(416)
                self.set_header("Content-Range", f"bytes */{size}")
                self.finish()
                return
            end = min(end, size - 1)
            self.set_status(206)
            self.set_header("Content-Range", f"bytes {start}-{end}/{size}")

        remaining = (end - start + 1) if size > 0 else 0
        self.set_header("Content-Length", str(remaining))
        if remaining == 0:
            self.finish()
            return

        try:
            with target.open("rb") as fp:
                if start > 0:
                    fp.seek(start)
                while remaining > 0:
                    chunk = fp.read(min(self._CHUNK_BYTES, remaining))
                    if not chunk:
                        break
                    self.write(chunk)
                    remaining -= len(chunk)
                    await self.flush()
            self.finish()
        except tornado.iostream.StreamClosedError:
            return
        except OSError:
            if not self._headers_written:
                self.set_status(404)
                self.finish("Read failed")


def _extract_bearer_token(request):
    auth_hdr = (request.headers.get("Authorization") or "").strip()
    if auth_hdr.lower().startswith("bearer "):
        return auth_hdr[7:].strip()
    return ""


def _resolve_master_base_url(request):
    proto = "https" if _is_https(request) else "http"
    host = (request.host or "").strip()
    if not host or host.startswith("127.0.0.1") or host.startswith("localhost"):
        # Provide reachable Hub LAN IP if called via loopback
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("10.0.0.1", 80))
            lan_ip = s.getsockname()[0]
            s.close()
            if lan_ip and not lan_ip.startswith("127."):
                host = f"{lan_ip}:{PORT}"
        except Exception:
            host = host or f"127.0.0.1:{PORT}"
    return f"{proto}://{host}"


class NodesHandler(JsonHandler):
    def get(self):
        self.send_json(
            {
                "nodes": WORKER_HUB.list_nodes(),
                "jobs": STORE.list_worker_jobs(limit=30),
            }
        )


class NodeTokensHandler(JsonHandler):
    def post(self):
        body = self.read_json()
        name = (body.get("name") or "").strip()
        if not name:
            return self.send_json({"error": "节点名称不能为空"}, status=400)
        node, raw_token = WORKER_HUB.create_node_token(name)
        base_url = (body.get("master_url") or "").strip() or _resolve_master_base_url(self.request)
        pairing = WORKER_HUB.build_pairing_info(base_url, raw_token, node["name"])
        self.send_json(
            {
                "ok": True,
                "node": node,
                "token": raw_token,
                "masterUrl": base_url,
                "pairing": pairing,
                "nodes": WORKER_HUB.list_nodes(),
            },
            status=201,
        )


class NodeItemHandler(JsonHandler):
    def delete(self, node_id):
        ok = WORKER_HUB.revoke_node(node_id)
        if not ok:
            return self.send_json({"error": "Node not found"}, status=404)
        self.send_json({"ok": True, "nodes": WORKER_HUB.list_nodes()})


class NodeCliConfigHandler(JsonHandler):
    def patch(self, node_id):
        body = self.read_json()
        cli_id = (body.get("cli_id") or "").strip().lower()
        enabled = bool(body.get("enabled", True))
        if not cli_id:
            return self.send_json({"error": "cli_id 不能为空"}, status=400)
        node = WORKER_HUB.set_node_cli_enabled(node_id, cli_id, enabled)
        if not node:
            return self.send_json({"error": "Node not found"}, status=404)
        order, profiles, health = _merged_cli_catalog(allow_probe=False)
        self.send_json(
            {
                "ok": True,
                "node": node,
                "nodes": WORKER_HUB.list_nodes(),
                "cliOrder": order,
                "cliProfiles": profiles,
                "cliHealth": health,
            }
        )


class NodeExecHandler(JsonHandler):
    async def post(self, node_id):
        body = self.read_json()
        kind = (body.get("kind") or "exec").strip()
        wait = bool(body.get("wait", True))
        timeout = max(1.0, min(float(body.get("timeout") or 120.0), 3600.0))
        payload = {}
        if kind == "exec":
            if isinstance(body.get("argv"), list):
                payload["argv"] = body["argv"]
            if body.get("command"):
                payload["command"] = str(body["command"])
            if body.get("shell"):
                payload["shell"] = True
            if body.get("cwd"):
                payload["cwd"] = str(body["cwd"])
            if isinstance(body.get("env"), dict):
                payload["env"] = body["env"]
            payload["timeout"] = timeout
        elif kind == "file_read":
            payload["path"] = str(body.get("path") or "")
        elif kind == "file_write":
            payload["path"] = str(body.get("path") or "")
            payload["content_b64"] = str(body.get("content_b64") or "")
        elif kind == "rescan":
            payload = {}
        else:
            return self.send_json({"error": f"Unsupported kind: {kind}"}, status=400)

        loop = tornado.ioloop.IOLoop.current()
        try:
            job = await loop.run_in_executor(
                None,
                lambda: WORKER_HUB.dispatch_job(node_id, kind, payload, wait=wait, timeout=timeout),
            )
            self.send_json({"ok": True, "job": job})
        except LookupError as exc:
            self.send_json({"error": str(exc)}, status=404)
        except ValueError as exc:
            self.send_json({"error": str(exc)}, status=400)
        except RuntimeError as exc:
            self.send_json({"error": str(exc)}, status=409)
        except Exception as exc:
            self.send_json({"error": str(exc)}, status=500)


class NodeJobsHandler(JsonHandler):
    def get(self):
        node_id = self.get_query_argument("node_id", "").strip()
        limit = int(self.get_query_argument("limit", "30"))
        self.send_json({"jobs": STORE.list_worker_jobs(node_id=node_id, limit=limit)})


class NodeJobItemHandler(JsonHandler):
    def get(self, job_id):
        job = STORE.get_worker_job(job_id)
        if not job:
            return self.send_json({"error": "Job not found"}, status=404)
        self.send_json({"job": job})


class NodeJobCancelHandler(JsonHandler):
    def post(self, job_id):
        ok = WORKER_HUB.cancel_job(job_id)
        self.send_json({"ok": ok})


class NodeClientDownloadHandler(tornado.web.RequestHandler):
    def get(self):
        authed = _is_authed(self)
        if not authed:
            tok = _extract_bearer_token(self.request) or self.get_query_argument("token", "").strip()
            if tok and WORKER_HUB.authenticate_token(tok):
                authed = True
        if not authed:
            self.set_status(401)
            self.finish("Unauthorized")
            return
        script_path = APP_DIR / "worker" / "pa_worker.py"
        if not script_path.is_file():
            self.set_status(404)
            self.finish("Worker client not found")
            return
        self.set_header("Content-Type", "text/x-python; charset=utf-8")
        self.set_header("Content-Disposition", 'attachment; filename="pa_worker.py"')
        self.set_header("Cache-Control", "no-store")
        self.finish(script_path.read_text(encoding="utf-8"))


class WorkerWebSocket(tornado.websocket.WebSocketHandler):
    def check_origin(self, origin):
        # Worker clients are non-browser daemons authenticated via Bearer token.
        return True

    def prepare(self):
        tok = _extract_bearer_token(self.request) or self.get_query_argument("token", "").strip()
        node = WORKER_HUB.authenticate_token(tok)
        if not node:
            self.set_status(401)
            self.finish("Invalid or revoked worker token")
            return
        self._worker_node = node

    def open(self):
        WORKER_HUB.attach_ioloop(tornado.ioloop.IOLoop.current())
        WORKER_HUB.register_connection(self._worker_node, self, remote_ip=_client_ip(self.request))

    def on_message(self, message):
        WORKER_HUB.handle_message(self._worker_node["id"], message)

    def on_close(self):
        node = getattr(self, "_worker_node", None)
        if node:
            WORKER_HUB.unregister_connection(node["id"], self)


class EventsWebSocket(tornado.websocket.WebSocketHandler):
    def check_origin(self, origin):
        return same_origin_ok(self.request)

    def prepare(self):
        if not AUTH.verify_token(self.get_cookie(COOKIE_NAME)):
            self.set_status(401)
            self.finish("Unauthorized")
            return

    def open(self):
        self.watched_conv_id = None
        EVENT_CLIENTS.add(self)
        # Immediately push authoritative live DOT frontdesk/bg-job state on every connect/reconnect
        # so stale background-job pills never survive a WS blip or service restart.
        _safe_ws_write(
            self,
            json.dumps(
                {
                    "type": "dot_bg_jobs",
                    "jobs": FRONTDESK.list_active_jobs(),
                    "recentDone": FRONTDESK.list_recent_done(12),
                    "frontdeskBusy": FRONTDESK.is_busy(),
                },
                ensure_ascii=False,
            ),
        )

    def on_close(self):
        EVENT_CLIENTS.discard(self)

    def on_message(self, message):
        try:
            obj = json.loads(message)
            if not isinstance(obj, dict):
                return
            mtype = obj.get("type")
            if mtype == "ping":
                _safe_ws_write(self, json.dumps({"type": "pong", "ts": time.time()}))
                return
            if mtype == "watch_conv":
                cid = (obj.get("conv_id") or "").strip()
                self.watched_conv_id = cid if (cid and not cid.startswith("__")) else None
        except Exception:
            pass


class CliLogosHandler(JsonHandler):
    """Persist per-CLI custom logo image & monochrome single-color tint overrides."""

    def get(self):
        overrides = STORE.get_setting("cli_logo_overrides", {}) or {}
        self.send_json({"ok": True, "cliLogoOverrides": overrides})

    def post(self):
        body = self.read_json()
        cli_id = (body.get("cli_id") or "").strip()
        if not cli_id:
            return self.send_json({"error": "Missing cli_id"}, status=400)
        overrides = dict(STORE.get_setting("cli_logo_overrides", {}) or {})
        if body.get("reset"):
            overrides.pop(cli_id, None)
        else:
            cur = dict(overrides.get(cli_id) or {})
            if "customImageUrl" in body:
                cur["customImageUrl"] = str(body.get("customImageUrl") or "").strip()[:300]
            if "monochrome" in body:
                cur["monochrome"] = bool(body.get("monochrome"))
            if "monoColor" in body:
                col = str(body.get("monoColor") or "").strip()
                if col == "" or col == "currentColor" or re.match(r"^#[0-9a-fA-F]{3,8}$", col):
                    cur["monoColor"] = col
            if "variant" in body:
                v = str(body.get("variant") or "auto").strip().lower()
                if v in ("auto", "official", "blue", "mono", "custom"):
                    cur["variant"] = v
            if not cur.get("customImageUrl") and not cur.get("monochrome") and cur.get("variant", "auto") == "auto":
                overrides.pop(cli_id, None)
            else:
                overrides[cli_id] = cur
        STORE.set_setting("cli_logo_overrides", overrides)
        broadcast_event({"type": "cli_logos_updated", "cliLogoOverrides": overrides})
        self.send_json({"ok": True, "cliLogoOverrides": overrides})


class CliLogoUploadHandler(JsonHandler):
    """Upload a custom logo image (PNG/SVG/WEBP/JPG, <=2MB) for any CLI."""

    LOGO_DIR = DATA_DIR / "cli-logos"
    ALLOWED_EXTS = {".png", ".svg", ".webp", ".jpg", ".jpeg", ".gif"}

    def post(self):
        try:
            body = self.read_json()
            cli_id = (body.get("cli_id") or "").strip()
            name = (body.get("name") or "logo.png").strip()
            data_b64 = (body.get("data") or "").strip()
            if not cli_id or not data_b64:
                return self.send_json({"error": "Missing cli_id or image data"}, status=400)
            if "," in data_b64 and data_b64.startswith("data:"):
                data_b64 = data_b64.split(",", 1)[1]
            raw = base64.b64decode(data_b64)
            if len(raw) > 2 * 1024 * 1024:
                return self.send_json({"error": "Logo image exceeds 2MB limit"}, status=413)
            ext = pathlib.Path(name).suffix.lower()
            if ext not in self.ALLOWED_EXTS:
                ext = ".png"
            safe_cid = re.sub(r"[^a-zA-Z0-9_-]+", "_", cli_id)[:40]
            fname = f"{safe_cid}_{uuid.uuid4().hex[:8]}{ext}"
            self.LOGO_DIR.mkdir(parents=True, exist_ok=True)
            (self.LOGO_DIR / fname).write_bytes(raw)
            url = f"/api/cli-logos/file/{fname}"
            overrides = dict(STORE.get_setting("cli_logo_overrides", {}) or {})
            cur = dict(overrides.get(cli_id) or {})
            cur["customImageUrl"] = url
            cur["variant"] = "custom"
            overrides[cli_id] = cur
            STORE.set_setting("cli_logo_overrides", overrides)
            broadcast_event({"type": "cli_logos_updated", "cliLogoOverrides": overrides})
            self.send_json({"ok": True, "url": url, "cliLogoOverrides": overrides}, status=201)
        except Exception as exc:
            self.send_json({"error": str(exc)}, status=400)


class CliLogoFileHandler(tornado.web.RequestHandler):
    def get(self, filename):
        if not AUTH.verify_token(self.get_cookie(COOKIE_NAME)):
            self.set_status(401)
            self.finish("Unauthorized")
            return
        safe = pathlib.Path(filename).name
        target = (DATA_DIR / "cli-logos" / safe).resolve()
        root = (DATA_DIR / "cli-logos").resolve()
        try:
            target.relative_to(root)
        except ValueError:
            self.set_status(403)
            self.finish("Forbidden")
            return
        if not target.is_file():
            self.set_status(404)
            self.finish("Not found")
            return
        mime, _ = mimetypes.guess_type(str(target))
        self.set_header("Content-Type", mime or "application/octet-stream")
        self.set_header("Cache-Control", "private, max-age=86400")
        self.finish(target.read_bytes())


class ProjectTermManager(UniqueTermManager):
    def new_terminal(self, **kwargs):
        cwd = kwargs.pop("cwd", str(HOME_DIR))
        self.term_settings = {"cwd": cwd}
        return super().new_terminal(**kwargs)


class ProjectTermSocket(TermSocket):
    def check_origin(self, origin):
        return same_origin_ok(self.request)

    def prepare(self):
        if not AUTH.verify_token(self.get_cookie(COOKIE_NAME)):
            self.set_status(401)
            self.finish("Unauthorized")
            return

    def open(self, *args, **kwargs):
        cwd = self.get_query_argument("cwd", str(HOME_DIR))
        if not os.path.isdir(cwd):
            cwd = str(HOME_DIR)
        self.term_manager.term_settings = {"cwd": cwd}
        super().open(*args, **kwargs)


class ClientLogsHandler(JsonHandler):
    """Receive batched browser UI interaction breadcrumbs and JS/WS/API errors for diagnostics."""

    def post(self):
        try:
            body = self.read_json()
            events = body.get("events") if isinstance(body, dict) else None
            if not isinstance(events, list):
                return self.send_json({"error": "events array required"}, status=400)
            ip = _client_ip(self.request)
            ua = (self.request.headers.get("User-Agent") or "")[:160]
            accepted = 0
            for item in events[:50]:
                if not isinstance(item, dict):
                    continue
                ev_name = str(item.get("event") or "ui.event")[:80]
                lvl = str(item.get("level") or "info").lower()
                conv_id = str(item.get("conv_id") or "")[:64]
                raw_detail = item.get("detail") if isinstance(item.get("detail"), dict) else {}
                detail = {
                    k: v
                    for k, v in raw_detail.items()
                    if k not in ("event", "level", "source", "conv_id", "sid")
                }
                detail["ip"] = ip
                if lvl in ("warn", "error") and ua:
                    detail["ua"] = ua
                record_event(ev_name, level=lvl, source="client", conv_id=conv_id, **detail)
                accepted += 1
            self.send_json({"ok": True, "accepted": accepted})
        except Exception as exc:
            self.send_json({"error": str(exc)}, status=400)


class DiagnosticsLogsHandler(JsonHandler):
    """Query recent structured diagnostic events (`events.jsonl`) and log file paths."""

    def get(self):
        limit = int(self.get_query_argument("limit", "200") or 200)
        level = self.get_query_argument("level", "")
        source = self.get_query_argument("source", "")
        conv_id = self.get_query_argument("conv_id", "")
        event_prefix = self.get_query_argument("event", "")
        q = self.get_query_argument("q", "")
        items = tail_events(
            limit=limit,
            level=level,
            source=source,
            conv_id=conv_id,
            event_prefix=event_prefix,
            q=q,
        )
        log_dir = get_logs_dir()
        self.send_json(
            {
                "ok": True,
                "logDir": str(log_dir),
                "appLog": str(log_dir / "miko.log"),
                "eventsLog": str(log_dir / "events.jsonl"),
                "count": len(items),
                "events": items,
            }
        )


def make_app():
    shell_bin = os.environ.get("SHELL") or "/bin/bash"
    term_manager = ProjectTermManager(
        shell_command=[shell_bin, "-l"],
        term_settings={"cwd": str(HOME_DIR)},
    )
    return tornado.web.Application(
        [
            (r"/", IndexHandler),
            (r"/login", LoginPageHandler),
            (r"/manifest\.webmanifest", ManifestHandler),
            (r"/api/auth/setup", AuthSetupHandler),
            (r"/api/auth/login", AuthLoginHandler),
            (r"/api/auth/logout", AuthLogoutHandler),
            (r"/api/state", StateHandler),
            (r"/api/client-logs", ClientLogsHandler),
            (r"/api/logs", DiagnosticsLogsHandler),
            (r"/api/cli-logos", CliLogosHandler),
            (r"/api/cli-logos/upload", CliLogoUploadHandler),
            (r"/api/cli-logos/file/([^/]+)", CliLogoFileHandler),
            (r"/api/models/refresh", ModelsRefreshHandler),
            (r"/api/history/sync", HistorySyncHandler),
            (r"/api/projects", ProjectsHandler),
            (r"/api/projects/([^/]+)", ProjectItemHandler),
            (r"/api/fs/dirs", FsDirsHandler),
            (r"/api/fs/search", FsSearchHandler),
            (r"/api/fs/rules", FsRulesHandler),
            (r"/api/fs/tree", ProjectTreeHandler),
            (r"/api/fs/file", ProjectFileHandler),
            (r"/api/fs/upload", FsUploadHandler),
            (r"/api/fs/download-dir", FsDownloadDirHandler),
            (r"/api/uploads", UploadAttachmentHandler),
            (r"/api/codex/mcp", CodexMcpHandler),
            (r"/api/local-file", LocalFileHandler),
            (r"/api/local-image", LocalImageHandler),
            (r"/api/local-raw/(.+)", LocalRawAssetHandler),
            (r"/api/conversations", ConversationsHandler),
            (r"/api/conversations/pinned-order", PinnedOrderHandler),
            (r"/api/conversations/([^/]+)", ConversationItemHandler),
            (r"/api/conversations/([^/]+)/suggest-next", ConversationSuggestNextHandler),
            (r"/api/conversations/([^/]+)/prompt", ConversationPromptHandler),
            (r"/api/conversations/([^/]+)/fork", ConversationForkHandler),
            (r"/api/messages/([^/]+)/reaction", MessageReactionHandler),
            (r"/api/conversations/([^/]+)/cancel", ConversationCancelHandler),
            (r"/api/conversations/([^/]+)/queue/([^/]+)/pin", ConversationQueuePinHandler),
            (r"/api/conversations/([^/]+)/queue/([^/]+)/send-now", ConversationQueueSendNowHandler),
            (r"/api/conversations/([^/]+)/queue/([^/]+)", ConversationQueueItemHandler),
            (r"/api/conversations/([^/]+)/side-chat", ConversationSideChatHandler),
            (r"/api/dot/dispatch-config", DotDispatchConfigHandler),
            (r"/api/dot/jobs", DotBgJobsHandler),
            (r"/api/dot/inbox/seen", DotInboxSeenHandler),
            (r"/api/dot/digest", DotDigestHandler),
            (r"/api/dot/jobs/([^/]+)/promote", DotBgJobPromoteHandler),
            (r"/api/dot/jobs/([^/]+)/cancel", DotBgJobCancelHandler),
            (r"/api/dot/radar-dispatch", DotRadarDispatchHandler),
            (r"/api/dispatch", DispatchHandler),
            (r"/api/main/speak", MainSpeakHandler),
            (r"/api/fleet/demo", FleetDemoHandler),
            (r"/api/todos", TodosHandler),
            (r"/api/todos/([^/]+)/dispatch", TodoDispatchHandler),
            (r"/api/todos/([^/]+)", TodoItemHandler),
            (r"/api/radar", RadarHandler),
            (r"/api/radar/watches", RadarWatchesHandler),
            (r"/api/radar/watches/([^/]+)", RadarWatchItemHandler),
            (r"/api/radar/check", RadarCheckHandler),
            (r"/api/feishu/chats", FeishuChatsHandler),
            (r"/api/feishu/messages", FeishuMessagesHandler),
            (r"/api/feishu/sync", FeishuSyncHandler),
            (r"/api/feishu/messages/([^/]+)/todo", FeishuToTodoHandler),
            (r"/api/memory", MemoryWikiHandler),
            (r"/api/memory/config", MemoryWikiConfigHandler),
            (r"/api/memory/hooks/sync", MemoryWikiHooksSyncHandler),
            (r"/api/memory/lint", MemoryWikiLintHandler),
            (r"/api/memory/curate", MemoryWikiCurateHandler),
            (r"/api/memory/inbox", MemoryWikiInboxHandler),
            (r"/api/worktrees", WorktreesHandler),
            (r"/api/worktrees/config", WorktreeConfigHandler),
            (r"/api/worktrees/diff", WorktreeDiffHandler),
            (r"/api/worktrees/pr", WorktreePrHandler),
            (r"/api/worktrees/remove", WorktreeRemoveHandler),
            (r"/api/issues", IssuesHandler),
            (r"/api/issues/config", IssueConfigHandler),
            (r"/api/issues/sync", IssueSyncHandler),
            (r"/api/issues/import", IssueImportHandler),
            (r"/api/issues/([^/]+)/dispatch", IssueDispatchHandler),
            (r"/api/issues/([^/]+)/comment", IssueCommentHandler),
            (r"/api/issues/([^/]+)", IssueItemHandler),
            (r"/api/permissions/([^/]+)", PermissionResolveHandler),
            (r"/api/nodes", NodesHandler),
            (r"/api/nodes/tokens", NodeTokensHandler),
            (r"/api/nodes/client/pa_worker\.py", NodeClientDownloadHandler),
            (r"/api/nodes/jobs", NodeJobsHandler),
            (r"/api/nodes/jobs/([^/]+)/cancel", NodeJobCancelHandler),
            (r"/api/nodes/jobs/([^/]+)", NodeJobItemHandler),
            (r"/api/nodes/([^/]+)/clis", NodeCliConfigHandler),
            (r"/api/nodes/([^/]+)/exec", NodeExecHandler),
            (r"/api/nodes/([^/]+)", NodeItemHandler),
            (r"/ws/worker", WorkerWebSocket),
            (r"/ws/events", EventsWebSocket),
            (r"/ws/term", ProjectTermSocket, {"term_manager": term_manager}),
            (r"/static/(.*)", NoCacheStaticHandler, {"path": str(STATIC_DIR)}),
        ],
        compress_response=True,
        websocket_ping_interval=25,
        websocket_ping_timeout=20,
        websocket_max_message_size=20 * 1024 * 1024,
    ), term_manager


def _recover_interrupted_sessions_on_startup():
    """Report conversations interrupted when the previous Miko process exited.

    IMPORTANT: Because Miko owns its child `agy acp --process-per-session` process, restarting
    Miko kills all Miko-owned ACP workers and their in-flight background commands / timers,
    while `agy`'s SQLite DB leaves a stale `not_fully_idle = 1` row on disk.
    We guard those stale pre-restart rows via `mark_stale_waiting_session` so Miko NEVER shows
    a dead background timer as fake `待唤醒` (waiting), and only restores sessions whose
    transcript is genuinely being written right now by an independent external process.
    """
    try:
        interrupted = getattr(STORE, "interrupted_on_boot", None) or []
        if not interrupted:
            return
        running_names = []
        waiting_names = []
        restored = []
        now = time.time()
        for c in interrupted:
            cid = c["id"]
            prev_status = c.get("status") or "running"
            cli_type = c.get("cli_type") or ""
            ext_id = c.get("external_session_id") or ""
            title = c.get("title") or cid[:8]
            if ext_id and not is_remote_cli_type(cli_type):
                # Only trust an external daemon as still alive if its transcript file was actively
                # written in the last 5 seconds (independent of Miko's now-dead ACP worker).
                sig = get_native_transcript_sig(cli_type, ext_id)
                mtime_age = (now - float(sig[1])) if sig and len(sig) >= 2 else 9999.0
                if mtime_age <= 5.0:
                    try:
                        native_state = get_native_session_state(cli_type, ext_id)
                    except Exception:
                        native_state = "done"
                    if native_state in ("running", "waiting"):
                        STORE.update_conversation(cid, status=native_state)
                        restored.append((title, native_state))
                        record_event(
                            "boot.session_restored",
                            source="backend",
                            conv_id=cid,
                            sid=ext_id,
                            cli_type=cli_type,
                            prev_status=prev_status,
                            status=native_state,
                            mtime_age=round(mtime_age, 2),
                        )
                        continue
                # Guard stale `not_fully_idle = 1` in agy DB so dead timers never masquerade as `waiting`
                if cli_type in ("agy", "agy-ark"):
                    mark_stale_waiting_session(cli_type, ext_id)

            record_event(
                "boot.session_interrupted",
                level="warn",
                source="backend",
                conv_id=cid,
                sid=ext_id,
                cli_type=cli_type,
                prev_status=prev_status,
                title=title,
            )
            if prev_status == "waiting":
                waiting_names.append(title)
            else:
                running_names.append(title)
            todo = STORE.get_todo_by_conv(cid)
            if todo and todo.get("status") == "in_progress":
                STORE.update_todo(todo["id"], status="todo", summary="服务重启导致中途中断，可发「继续」恢复")

        if restored:
            LOG.info("Restored %d externally active sessions across restart: %s", len(restored), restored)
        main = STORE.get_main_conversation()
        if main and (running_names or waiting_names):
            parts = []
            if running_names:
                parts.append("以下正在运行中的任务被服务重启中断：\n" + "\n".join(f"- **{n}**" for n in running_names[:8]))
            if waiting_names:
                parts.append(
                    "以下处于「等待后台任务/定时器唤醒」的会话，其本地唤醒定时器已随重启中止（远端独立渲染进程通常不受影响）：\n"
                    + "\n".join(f"- **{n}**" for n in waiting_names[:8])
                )
            parts.append("进入对应会话回复「继续」，或告诉我，我可以马上接着帮你重新接续监控与执行。")
            STORE.add_message(
                main["id"],
                "assistant",
                [{"type": "text", "text": "刚才后端服务重启：\n\n" + "\n\n".join(parts)}],
                source="system",
                meta={"kind": "restart_recovery"},
            )
            STORE.update_conversation(main["id"], unread=True)
        if running_names or waiting_names:
            LOG.warning(
                "Recovered interrupted sessions after restart: running=%s waiting=%s",
                running_names,
                waiting_names,
            )
    except Exception:
        LOG.exception("Failed recovering interrupted sessions on startup")


def main():
    global IO_LOOP, HOST, PORT
    parser = argparse.ArgumentParser(description="Miko Hub Server (Personal Agent Studio)")
    parser.add_argument("--host", default=HOST, help="Bind host (default: 127.0.0.1, or 'dual' for all interfaces)")
    parser.add_argument("--port", type=int, default=PORT, help="Listen port (default: 14500)")
    parser.add_argument("--no-local-worker", action="store_true", help="Disable built-in LocalWorker (run as pure cloud Hub)")
    args, _ = parser.parse_known_args()
    HOST = args.host
    PORT = args.port
    if args.no_local_worker:
        set_cli_override("local_worker_enabled", False)

    _recover_interrupted_sessions_on_startup()
    if get_local_worker_enabled():
        try:
            backfilled = sync_native_projects_and_backfill(STORE)
            LOG.info("Synced native CLI projects (backfilled %d conversations)", backfilled)
        except Exception:
            LOG.exception("Native project sync on startup failed")
    app, term_manager = make_app()
    bind_addr = HOST if HOST and HOST != "dual" else None
    app.listen(PORT, address=bind_addr)
    IO_LOOP = tornado.ioloop.IOLoop.current()
    WORKER_HUB.attach_ioloop(IO_LOOP)
    ORCH.start()
    RADAR.start()
    _LIVE_TAIL_STOP.clear()
    threading.Thread(target=_native_live_tail_loop, daemon=True, name="native-live-tail").start()
    if get_local_worker_enabled():
        # Pre-warm Main Agent's persistent ACP process & session immediately on startup
        threading.Thread(target=ENGINES.prewarm_main_session, daemon=True, name="main-prewarm").start()
        # Warm up real live ACP model catalogs in background right on startup
        def _warmup_catalogs():
            try:
                refresh_all_catalogs(probe_acp=True)
                order, profs, health = _merged_cli_catalog(allow_probe=False)
                broadcast_event({"type": "cli_profiles_updated", "cliOrder": order, "cliProfiles": profs, "cliHealth": health})
                LOG.info("Synced live model catalogs: %s", {k: len(v.get("models", [])) for k, v in profs.items()})
            except Exception:
                LOG.exception("Background catalog warmup failed")
        threading.Thread(target=_warmup_catalogs, daemon=True, name="catalog-warmup").start()
    LOG.info(
        "Miko Hub listening on http://%s:%d (local_worker=%s)",
        bind_addr or "*",
        PORT,
        "enabled" if get_local_worker_enabled() else "disabled",
    )
    try:
        IO_LOOP.start()
    finally:
        _LIVE_TAIL_STOP.set()
        ORCH.stop()
        RADAR.stop()
        term_manager.shutdown()
        ENGINES.shutdown()


if __name__ == "__main__":
    main()
