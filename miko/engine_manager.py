"""Unified Multi-CLI Engine Manager for Miko (Personal Agent Studio).

Supports local and remote Worker CLIs concurrently with unified streaming events:
  1. agy       -> official `agy acp --process-per-session` (OAuth ACP)
  2. codex     -> official `codex exec --json` / `codex exec resume --json`
  3. claude    -> official `claude -p --output-format stream-json`
  4. custom    -> configured non-official/proxy profiles (e.g. agy-ark, codex-ark)
  5. remote    -> any connected Worker node CLI (`w:<node_id>:<base_cli>`)

Designed for high concurrency (can queue & schedule hundreds of concurrent sessions cleanly).
"""
import base64
import json
import logging
import os
import pathlib
import re
import subprocess
import threading
import time
import uuid

from miko.cli_registry import (
    CLI_PROFILES,
    format_prefixed_title,
    get_cli_profiles,
    is_remote_cli_type,
    normalize_cli_type,
    parse_remote_cli_type,
    update_acp_catalog_from_config_options,
)
from miko.config import find_binary, get_home_dir, get_tmp_dir
from miko.diagnostics import record_event
from miko.history_sync import clean_user_message_text, get_native_session_state, is_native_session_running

LOG = logging.getLogger("personal-agent.engines")

REAL_HOME = get_home_dir()
ARK_HOME = REAL_HOME / ".local/share/agy-ark-home"
AGY_BIN = pathlib.Path(find_binary("agy") or str(REAL_HOME / ".local/bin/agy"))
CODEX_BIN = pathlib.Path(find_binary("codex") or str(REAL_HOME / ".local/bin/codex"))
CLAUDE_BIN = pathlib.Path(find_binary("claude") or str(REAL_HOME / ".local/bin/claude"))
TOKEN_FILE = REAL_HOME / ".config/antigravity-ark/local_token.json"
TMP_IMAGE_DIR = get_tmp_dir() / "images"

DEFAULT_AGY_COMMANDS = [
    {"name": "goal", "description": "持续自主推进直到目标完整达成并验证通过"},
    {"name": "plan", "description": "先拆解完整执行方案，确认后再动手实现"},
    {"name": "compact", "description": "压缩总结当前对话上下文以释放窗口"},
    {"name": "grill-me", "description": "通过多轮问答把方案边界和设计细节对齐"},
    {"name": "boost", "description": "深度思考、多视角分析与严格验证模式"},
    {"name": "teamwork", "description": "多智能体协同拆解复杂大任务"},
    {"name": "browser", "description": "使用浏览器访问、调研或交互验证网页"},
    {"name": "schedule", "description": "设置定时任务或周期巡检提醒"},
    {"name": "learn", "description": "沉淀经验与规则以便后续任务复用"},
]


def _save_temp_images(images):
    """Write base64 images to VDB tmp files for CLIs (e.g. `codex exec -i <file>`). Returns list of Paths."""
    paths = []
    if not images:
        return paths
    TMP_IMAGE_DIR.mkdir(parents=True, exist_ok=True)
    ext_map = {"image/jpeg": ".jpg", "image/jpg": ".jpg", "image/png": ".png", "image/webp": ".webp", "image/gif": ".gif"}
    for img in images:
        raw_b64 = (img.get("data") or "").strip()
        if not raw_b64:
            continue
        mime = (img.get("mimeType") or "image/png").lower()
        ext = ext_map.get(mime, ".png")
        p = TMP_IMAGE_DIR / f"{uuid.uuid4().hex}{ext}"
        try:
            p.write_bytes(base64.b64decode(raw_b64))
            paths.append(p)
        except Exception:
            LOG.warning("Failed to decode temp image for codex", exc_info=True)
    return paths


def _extract_acp_tool_output(update):
    raw_out = update.get("rawOutput")
    if isinstance(raw_out, dict) and isinstance(raw_out.get("output"), str):
        return raw_out["output"]
    parts = []
    for item in update.get("content") or []:
        if not isinstance(item, dict):
            continue
        t = item.get("type")
        if t == "content" and isinstance(item.get("content"), dict):
            txt = item["content"].get("text")
            if txt:
                parts.append(txt)
        elif t == "diff":
            path = item.get("path", "")
            old = item.get("oldText", "")
            new = item.get("newText", "")
            parts.append(f"--- {path}\n+++ {path}\n- {old[:500]}\n+ {new[:500]}")
        elif isinstance(item.get("text"), str):
            parts.append(item["text"])
    if parts:
        return "\n".join(parts)
    if raw_out is not None:
        return json.dumps(raw_out, ensure_ascii=False, indent=2)[:4000]
    return ""


class AcpEngineClient:
    """Persistent ACP JSON-RPC client for either `agy` or `agy-ark` (uses official `agy acp`)."""

    def __init__(self, cli_type, state_dir, extra_path, api_url, on_update, on_permission, internal_token="", on_reset=None):
        self.cli_type = cli_type
        self.state_dir = pathlib.Path(state_dir)
        self.extra_path = str(extra_path)
        self.api_url = api_url
        self.internal_token = internal_token
        self.on_update = on_update
        self.on_permission = on_permission
        self.on_reset = on_reset
        self._proc = None
        self._init_lock = threading.Lock()
        self._write_lock = threading.Lock()
        self._state_lock = threading.RLock()
        self._rpc_id = 0
        self._pending_rpc = {}
        self._last_activity_by_sid = {}
        self._last_any_activity = 0.0
        self._initialized = False

    def _build_env(self):
        env = os.environ.copy()
        env["PA_API_URL"] = self.api_url
        if self.internal_token:
            env["PA_INTERNAL_TOKEN"] = self.internal_token
        env["PATH"] = f"{self.extra_path}:{REAL_HOME / '.local/bin'}:{env.get('PATH', '')}"
        env.pop("DBUS_SESSION_BUS_ADDRESS", None)
        no_proxy = env.get("NO_PROXY", "")
        parts = [p for p in no_proxy.split(",") if p]
        for host in ("127.0.0.1", "localhost"):
            if host not in parts:
                parts.insert(0, host)
        env["NO_PROXY"] = ",".join(parts)
        env["no_proxy"] = env["NO_PROXY"]

        if self.cli_type == "agy-ark":
            # Share the exact ARK_HOME used by terminal `~/.local/bin/agy-ark` for 2-way history sync!
            ark_home = ARK_HOME
            self._prepare_ark_home(ark_home)
            token = json.loads(TOKEN_FILE.read_text())["local_token"]
            env["HOME"] = str(ark_home)
            env["GEMINI_API_KEY"] = token
            env["GOOGLE_GEMINI_BASE_URL"] = "http://127.0.0.1:18750"
            env.pop("GOOGLE_API_KEY", None)
        else:
            # Official OAuth agy uses real HOME and clears Ark overrides
            env["HOME"] = str(REAL_HOME)
            env.pop("GEMINI_API_KEY", None)
            env.pop("GOOGLE_GEMINI_BASE_URL", None)
            env.pop("GOOGLE_API_KEY", None)
        return env

    def _prepare_ark_home(self, ark_home):
        cfg_dir = ark_home / ".gemini/config"
        cfg_dir.mkdir(parents=True, exist_ok=True)
        # Symlink shared user configs (including shared-wiki SessionStart hook & AGENTS.md)
        real_cfg = REAL_HOME / ".gemini/config"
        for name in ("AGENTS.md", "hooks.json", "skills"):
            src = real_cfg / name
            dst = cfg_dir / name
            if src.exists() and not dst.exists():
                try:
                    dst.symlink_to(src)
                except OSError:
                    pass

    def ensure_proc(self):
        with self._state_lock:
            if self._proc is not None and self._proc.poll() is None and self._initialized:
                return
        with self._init_lock:
            with self._state_lock:
                if self._proc is not None and self._proc.poll() is None and self._initialized:
                    return
                self._initialized = False
                if self._proc is not None and self._proc.poll() is None:
                    try:
                        self._proc.terminate()
                    except Exception:
                        pass
                LOG.info("Starting %s ACP worker...", self.cli_type)
                self._proc = subprocess.Popen(
                    [str(AGY_BIN), "acp", "--process-per-session"],
                    stdin=subprocess.PIPE,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    text=True,
                    bufsize=1,
                    cwd=str(REAL_HOME),
                    env=self._build_env(),
                )
                threading.Thread(target=self._read_stdout, args=(self._proc,), daemon=True).start()
                threading.Thread(target=self._read_stderr, args=(self._proc,), daemon=True).start()
            if self.on_reset:
                try:
                    self.on_reset(self.cli_type)
                except Exception:
                    pass

            res = self.call_rpc("initialize", {"protocolVersion": 1, "clientCapabilities": {}}, timeout=25, skip_ensure=True)
            if "error" in res:
                raise RuntimeError(f"{self.cli_type} ACP initialize failed: {res['error']}")
            with self._state_lock:
                self._initialized = True
            LOG.info("%s ACP initialized", self.cli_type)

    def _read_stderr(self, proc):
        try:
            for line in proc.stderr:
                line = line.rstrip()
                if line:
                    LOG.debug("[%s stderr] %s", self.cli_type, line[:260])
        except Exception:
            pass

    def _read_stdout(self, proc):
        try:
            for raw in proc.stdout:
                raw = raw.strip()
                if not raw:
                    continue
                try:
                    msg = json.loads(raw)
                except ValueError:
                    continue
                self._dispatch(msg)
        except Exception as exc:
            LOG.warning("%s stdout exited: %s", self.cli_type, exc)
        finally:
            reset_needed = False
            with self._state_lock:
                if self._proc is proc:
                    self._initialized = False
                    reset_needed = True
                    for _, (ev, box) in list(self._pending_rpc.items()):
                        box["resp"] = {"error": {"code": -32000, "message": f"{self.cli_type} ACP process exited"}}
                        ev.set()
                    self._pending_rpc.clear()
            if reset_needed and self.on_reset:
                record_event(
                    "acp.proc_exit",
                    level="warn",
                    source="acp",
                    cli_type=self.cli_type,
                    returncode=proc.poll(),
                )
                try:
                    self.on_reset(self.cli_type)
                except Exception:
                    pass

    def send_raw(self, obj):
        data = json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "\n"
        with self._write_lock:
            if not self._proc or self._proc.poll() is not None:
                raise RuntimeError(f"{self.cli_type} ACP process is not running")
            self._proc.stdin.write(data)
            self._proc.stdin.flush()

    def _touch_activity(self, sid=None):
        now = time.monotonic()
        self._last_any_activity = now
        if sid:
            self._last_activity_by_sid[sid] = now

    def call_rpc(self, method, params, timeout=60, skip_ensure=False, idle_timeout=None, sid=None):
        if not skip_ensure:
            self.ensure_proc()
        with self._state_lock:
            self._rpc_id += 1
            rid = self._rpc_id
            ev = threading.Event()
            box = {}
            self._pending_rpc[rid] = (ev, box)
        start = time.monotonic()
        if sid:
            self._last_activity_by_sid[sid] = start
        self.send_raw({"jsonrpc": "2.0", "id": rid, "method": method, "params": params})

        if idle_timeout is None:
            if not ev.wait(timeout=timeout):
                with self._state_lock:
                    self._pending_rpc.pop(rid, None)
                return {"error": {"code": -32001, "message": f"RPC timeout: {method}"}}
            return box.get("resp", {"error": {"code": -32000, "message": "Empty RPC response"}})

        # Activity-aware wait for long-running turns (e.g. session/prompt):
        # never cuts off an actively streaming turn at a fixed 15-minute wall clock.
        hard_deadline = start + max(float(timeout or 0), float(idle_timeout))
        while True:
            if ev.wait(timeout=5.0):
                return box.get("resp", {"error": {"code": -32000, "message": "Empty RPC response"}})
            now = time.monotonic()
            proc = self._proc
            if not proc or proc.poll() is not None:
                with self._state_lock:
                    self._pending_rpc.pop(rid, None)
                return {"error": {"code": -32000, "message": f"{self.cli_type} ACP process exited"}}
            if now >= hard_deadline:
                with self._state_lock:
                    self._pending_rpc.pop(rid, None)
                return {"error": {"code": -32001, "message": f"RPC timeout: {method}"}}
            last_act = self._last_activity_by_sid.get(sid, start) if sid else max(start, self._last_any_activity)
            if (now - last_act) >= float(idle_timeout):
                # Double-check native session state before timing out (e.g. long silent render/command)
                if sid:
                    try:
                        if get_native_session_state(self.cli_type, sid) == "running":
                            self._last_activity_by_sid[sid] = now - float(idle_timeout) + 60.0
                            continue
                    except Exception:
                        pass
                with self._state_lock:
                    self._pending_rpc.pop(rid, None)
                return {"error": {"code": -32001, "message": f"RPC idle timeout: {method}"}}

    def _dispatch(self, msg):
        if "method" not in msg and "id" in msg:
            rid = msg["id"]
            with self._state_lock:
                entry = self._pending_rpc.pop(rid, None)
            if entry:
                ev, box = entry
                box["resp"] = msg
                ev.set()
            return

        if "method" in msg and "id" in msg:
            if msg["method"] == "session/request_permission":
                params = msg.get("params") or {}
                self._touch_activity(params.get("sessionId"))
                self.on_permission(self, msg)
            else:
                self.send_raw(
                    {
                        "jsonrpc": "2.0",
                        "id": msg["id"],
                        "error": {"code": -32601, "message": f"Unsupported client method: {msg['method']}"},
                    }
                )
            return

        if msg.get("method") == "session/update":
            params = msg.get("params") or {}
            sid = params.get("sessionId")
            self._touch_activity(sid)
            self.on_update(self.cli_type, sid, params.get("update") or {})

    def attach_worker_hub(self, worker_hub):
        self._worker_hub = worker_hub

    def shutdown(self):
        with self._state_lock:
            if self._proc and self._proc.poll() is None:
                try:
                    self._proc.terminate()
                    self._proc.wait(timeout=2)
                except Exception:
                    try:
                        self._proc.kill()
                    except Exception:
                        pass


class EngineManager:
    """Unified multi-CLI execution engine with concurrency pool and DOT completion callbacks."""

    WAKEUP_POLL_SEC = 1.2
    WAKEUP_QUIET_WITH_TEXT_SEC = 3.5
    WAKEUP_QUIET_NO_TEXT_SEC = 10.0
    WAKEUP_HARD_IDLE_SEC = 45.0

    def __init__(self, store, broadcast_fn, state_dir, bin_dir, api_url, max_concurrent=24, internal_token=""):
        self.store = store
        self.broadcast = broadcast_fn
        self.state_dir = pathlib.Path(state_dir)
        self.bin_dir = pathlib.Path(bin_dir)
        self.api_url = api_url
        self.internal_token = internal_token
        self.on_turn_start = None  # callback(conv, prompt_text) for live Task Inbox tracking
        self.on_turn_done = None  # callback(conv, saved_msg, err_msg, elapsed)
        self.on_activity = None   # callback(conv_id, kind, detail) for live progress blackboard
        self.main_system_preamble_fn = None  # callback() -> str
        self.main_turn_context_fn = None  # callback() -> str (per-turn compact DOT world state + rules)

        self._lock = threading.RLock()
        self._sem = threading.BoundedSemaphore(max(2, int(max_concurrent)))
        self._acp_clients = {
            "agy": AcpEngineClient("agy", state_dir, bin_dir, api_url, self._handle_acp_update, self._handle_acp_permission, internal_token=internal_token, on_reset=self._on_acp_reset),
            "agy-ark": AcpEngineClient("agy-ark", state_dir, bin_dir, api_url, self._handle_acp_update, self._handle_acp_permission, internal_token=internal_token, on_reset=self._on_acp_reset),
        }
        self._session_to_conv = {}  # (cli_type, sid) -> conv_id
        self._applied_config = {}   # (cli_type, sid) -> (model_id, thought_level)
        self._session_setup_locks = {}  # conv_id -> threading.Lock
        self._replay_capture = {}   # (cli_type, sid) -> list[dict]
        self._frontdesk_capture = {}  # (cli_type, sid) -> dict
        self._acp_commands = []     # live slash commands reported by agy acp available_commands_update
        self._active_turns = {}     # conv_id -> dict
        self._active_procs = {}     # conv_id -> subprocess.Popen (for codex cancel)
        self._active_worker_jobs = {}  # conv_id -> worker job_id (for remote worker cancel)
        self._worker_hub = None
        self._queues = {}           # conv_id -> list[item]
        self._pending_perms = {}    # perm_id -> dict
        self._predict_lock = threading.Lock()
        self._predict_sid = ""
        self._predict_uses = 0
        self._predict_cache = {}    # (conv_id, last_msg_id) -> suggestion text
        self._predict_inflight = {}  # (conv_id, last_msg_id) -> threading.Event

    def _on_acp_reset(self, cli_type):
        with self._lock:
            for key in [k for k in self._session_to_conv if k[0] == cli_type]:
                self._session_to_conv.pop(key, None)
            for key in [k for k in self._applied_config if k[0] == cli_type]:
                self._applied_config.pop(key, None)
        if cli_type == "agy":
            self._predict_sid = ""
            self._predict_uses = 0

    def _get_session_setup_lock(self, conv_id):
        with self._lock:
            lk = self._session_setup_locks.get(conv_id)
            if lk is None:
                lk = threading.Lock()
                self._session_setup_locks[conv_id] = lk
            return lk

    def _ensure_acp_session_ready(self, conv, cli_type, cwd):
        """Ensure ACP worker is started, session is resumed/created, and model/effort config is synced."""
        client = self._acp_clients[cli_type]
        client.ensure_proc()
        setup_lock = self._get_session_setup_lock(conv["id"])
        with setup_lock:
            # Re-read latest external_session_id in case prewarm or another turn just created it
            fresh_conv = self.store.get_conversation(conv["id"]) or conv
            sid = fresh_conv.get("external_session_id") or ""
            if sid:
                with self._lock:
                    already = self._session_to_conv.get((cli_type, sid)) == conv["id"]
                if not already:
                    resumed = False
                    for method in ("session/resume", "session/load"):
                        res = client.call_rpc(method, {"sessionId": sid, "cwd": cwd, "mcpServers": []}, timeout=25)
                        if "result" in res:
                            with self._lock:
                                self._session_to_conv[(cli_type, sid)] = conv["id"]
                            resumed = True
                            break
                    if not resumed:
                        sid = ""
            if not sid:
                res = client.call_rpc("session/new", {"cwd": cwd, "mcpServers": []}, timeout=25)
                if "error" in res:
                    raise RuntimeError(f"session/new failed: {res['error']}")
                if res["result"].get("configOptions"):
                    update_acp_catalog_from_config_options(cli_type, res["result"]["configOptions"])
                sid = res["result"]["sessionId"]
                with self._lock:
                    self._session_to_conv[(cli_type, sid)] = conv["id"]
                self.store.update_conversation(conv["id"], external_session_id=sid)

            desired_model = fresh_conv.get("model_id") or ""
            desired_effort = fresh_conv.get("thought_level") or ""
            with self._lock:
                prev_cfg = self._applied_config.get((cli_type, sid))
            prev_model, prev_effort = prev_cfg if prev_cfg else (None, None)
            if desired_model and desired_model != prev_model:
                r = client.call_rpc("session/set_config_option", {"sessionId": sid, "configId": "model", "value": desired_model}, timeout=15)
                if "error" not in r:
                    prev_model = desired_model
            if desired_effort and desired_effort != prev_effort:
                r = client.call_rpc("session/set_config_option", {"sessionId": sid, "configId": "thought_level", "value": desired_effort}, timeout=15)
                if "error" not in r:
                    prev_effort = desired_effort
            with self._lock:
                self._applied_config[(cli_type, sid)] = (prev_model, prev_effort)
            return client, sid

    def get_acp_commands(self):
        with self._lock:
            if self._acp_commands:
                return list(self._acp_commands)
        return list(DEFAULT_AGY_COMMANDS)

    def _emit_activity(self, conv_id, kind, detail):
        if self.on_activity and detail:
            try:
                self.on_activity(conv_id, kind, detail)
            except Exception:
                pass

    def _record_internal_ignored_sid(self, sid):
        if not sid:
            return
        try:
            cur = list(self.store.get_setting("internal_ignored_sids", []) or [])
            if sid not in cur:
                cur.append(sid)
                self.store.set_setting("internal_ignored_sids", cur[-200:])
        except Exception:
            pass

    @staticmethod
    def _clean_predicted_prompt(raw_text):
        s = (raw_text or "").strip()
        if not s:
            return ""
        for ln in s.splitlines():
            cand = ln.strip()
            if not cand or cand.startswith("```"):
                continue
            s = cand
            break
        s = re.sub(r"^(?:建议回复|预测下一句|下一句|推荐回复|用户下一句|回复建议|Next\s*prompt)\s*[:：]\s*", "", s, flags=re.IGNORECASE).strip()
        s = re.sub(r"^(?:[-*•]\s*|\d+[.、]\s*)", "", s).strip()
        if len(s) >= 2 and ((s[0] == '"' and s[-1] == '"') or (s[0] == "“" and s[-1] == "”") or (s[0] == "「" and s[-1] == "」") or (s[0] == "`" and s[-1] == "`")):
            s = s[1:-1].strip()
        if s.lower() in ("none", "null", "n/a", "无", "(无)", "暂无"):
            return ""
        if len(s) > 68:
            s = s[:64].rstrip("，,、；;：: ") + "…"
        return s

    def _build_predict_context(self, conv, msgs):
        lines = []
        title = (conv.get("title") or "").strip()
        proj = (conv.get("project_name") or conv.get("project_prefix") or "").strip()
        if title:
            lines.append(f"会话标题：{title}" + (f"（项目：{proj}）" if proj else ""))
        for m in msgs[-5:]:
            role = "用户" if m.get("role") == "user" else "助手"
            parts = []
            tool_names = []
            for b in m.get("blocks") or []:
                if not isinstance(b, dict):
                    continue
                bt = b.get("type")
                if bt == "text" and b.get("text"):
                    parts.append(str(b["text"]).strip())
                elif bt == "error" and b.get("text"):
                    parts.append(f"[错误] {str(b['text']).strip()}")
                elif bt == "question" and isinstance(b.get("questions"), list):
                    q_txt = "；".join(str(q.get("question") or "") for q in b["questions"] if isinstance(q, dict))
                    if q_txt:
                        parts.append(f"[提问] {q_txt}")
                elif bt == "tool":
                    tn = b.get("title") or b.get("name") or ""
                    if tn:
                        tool_names.append(str(tn)[:32])
            body = "\n".join(parts).strip()
            if not body and tool_names:
                body = f"(执行了工具: {', '.join(tool_names[:4])})"
            if not body:
                continue
            limit = 900 if m is msgs[-1] else 360
            if len(body) > limit:
                body = body[:limit].rstrip() + "…"
            lines.append(f"{role}：{body}")
        return "\n\n".join(lines)

    def predict_next_prompt(self, conv_id, only_cached=False):
        """Predict the user's most likely next prompt using fast native `agy` / `gemini-helium` / `high`.
        Cached by (conv_id, last_msg_id), deduplicated across concurrent callers, and isolated from sidebar history.
        """
        conv = self.store.get_conversation(conv_id)
        if not conv or conv.get("is_bg_job") or conv.get("is_side_chat"):
            return {"suggestion": "", "last_msg_id": "", "cached": True}

        msgs, _, _, _ = self.store.list_messages_page(conv_id, limit=6)
        if not msgs:
            return {"suggestion": "", "last_msg_id": "", "cached": True}

        last_msg = msgs[-1]
        last_msg_id = last_msg.get("id") or ""
        if last_msg.get("role") != "assistant":
            return {"suggestion": "", "last_msg_id": last_msg_id, "cached": True}

        cache_key = (conv_id, last_msg_id)
        with self._lock:
            if cache_key in self._predict_cache:
                return {"suggestion": self._predict_cache[cache_key], "last_msg_id": last_msg_id, "cached": True}
            if only_cached:
                return {"suggestion": "", "last_msg_id": last_msg_id, "cached": False}
            inflight_ev = self._predict_inflight.get(cache_key)
            if inflight_ev is None:
                inflight_ev = threading.Event()
                self._predict_inflight[cache_key] = inflight_ev
                is_owner = True
            else:
                is_owner = False

        if not is_owner:
            inflight_ev.wait(timeout=18.0)
            with self._lock:
                return {
                    "suggestion": self._predict_cache.get(cache_key, ""),
                    "last_msg_id": last_msg_id,
                    "cached": True,
                }

        suggestion = ""
        try:
            ctx_text = self._build_predict_context(conv, msgs)
            if ctx_text:
                prompt_text = (
                    "<next_prompt_predictor>\n"
                    "你是对话输入框的「下一句话智能补全」预测器（类似 Codex 的灰色 ghost 补全）。\n"
                    "【严格要求】\n"
                    "1. 严禁调用任何工具！\n"
                    "2. 阅读下方最近对话，结合助手刚刚给出的结论、选项或追问，预测**用户下一句最可能发给助手的自然指令或回复**。\n"
                    "3. 贴合真实用户简洁直接的中文口吻，长度控制在 **8~32 个汉字**，拿来就能按 Tab/空格直接发出去。\n"
                    "4. **只输出那一句话本身**：不要加引号、不要加“建议回复：”等任何前缀、不要解释、不要多行、不要分点。\n"
                    "5. 如果助手最后一条本身是报错中断，可预测「继续」或「重试一下」。\n"
                    "</next_prompt_predictor>\n\n"
                    f"{ctx_text}\n\n"
                    "请直接输出预测的用户下一句话："
                )
                raw = self._run_predictor_acp(prompt_text)
                suggestion = self._clean_predicted_prompt(raw)
        except Exception as exc:
            LOG.warning("predict_next_prompt failed for conv=%s: %s", conv_id, exc)
        finally:
            with self._lock:
                if suggestion:
                    self._predict_cache[cache_key] = suggestion
                    if len(self._predict_cache) > 128:
                        oldest = next(iter(self._predict_cache))
                        self._predict_cache.pop(oldest, None)
                ev = self._predict_inflight.pop(cache_key, None)
                if ev:
                    ev.set()

        return {"suggestion": suggestion, "last_msg_id": last_msg_id, "cached": False}

    def _run_predictor_acp(self, prompt_text):
        """Run a fast zero-tool prediction on a dedicated internal `agy` / `gemini-helium` / `high` ACP session."""
        client = self._acp_clients["agy"]
        client.ensure_proc()
        with self._predict_lock:
            sid = self._predict_sid
            if not sid or self._predict_uses >= 18:
                res = client.call_rpc("session/new", {"cwd": str(REAL_HOME), "mcpServers": []}, timeout=20)
                if "error" in res:
                    raise RuntimeError(f"predictor session/new failed: {res['error']}")
                sid = res["result"]["sessionId"]
                self._predict_sid = sid
                self._predict_uses = 0
                self._record_internal_ignored_sid(sid)
                client.call_rpc("session/set_config_option", {"sessionId": sid, "configId": "model", "value": "gemini-helium"}, timeout=15)
                client.call_rpc("session/set_config_option", {"sessionId": sid, "configId": "thought_level", "value": "high"}, timeout=15)

            buf = []
            with self._lock:
                self._frontdesk_capture[("agy", sid)] = {"buf": buf, "on_delta": None}
            try:
                res = client.call_rpc(
                    "session/prompt",
                    {"sessionId": sid, "prompt": [{"type": "text", "text": prompt_text}]},
                    timeout=35,
                )
                self._predict_uses += 1
                if "error" in res:
                    self._predict_sid = ""
                    self._predict_uses = 0
                    raise RuntimeError(str(res["error"].get("message") or res["error"]))
                return "".join(buf).strip()
            finally:
                with self._lock:
                    self._frontdesk_capture.pop(("agy", sid), None)

    def schedule_predict_next_prompt(self, conv_id):
        """Non-blocking background prediction that pushes `prompt_suggestion` over WebSocket."""
        if not conv_id:
            return

        def _worker():
            try:
                res = self.predict_next_prompt(conv_id, only_cached=False)
                if res and res.get("suggestion") and res.get("last_msg_id"):
                    self.broadcast(
                        {
                            "type": "prompt_suggestion",
                            "conv_id": conv_id,
                            "last_msg_id": res["last_msg_id"],
                            "suggestion": res["suggestion"],
                        }
                    )
            except Exception:
                LOG.debug("schedule_predict_next_prompt skipped for %s", conv_id, exc_info=True)

        threading.Thread(target=_worker, daemon=True).start()

    def run_frontdesk_prompt(self, conv, prompt_text, images=None, on_text_delta=None):
        """Run a System-1 frontdesk prompt using Main Agent's chosen CLI/model/effort.
        Supports live streaming via `on_text_delta(chunk)` and native image attachments across all 4 CLIs!
        """
        cli_type = normalize_cli_type(conv.get("cli_type") or "agy")
        cwd = conv.get("cwd") or str(REAL_HOME)
        if not os.path.isdir(cwd):
            cwd = str(REAL_HOME)

        if (CLI_PROFILES.get(cli_type) or {}).get("protocol") == "acp":
            client, sid = self._ensure_acp_session_ready(conv, cli_type, cwd)
            buf = []
            with self._lock:
                self._frontdesk_capture[(cli_type, sid)] = {"buf": buf, "on_delta": on_text_delta}
            try:
                prompt_blocks = [{"type": "text", "text": prompt_text}]
                for img in images or []:
                    if img.get("data"):
                        prompt_blocks.append(
                            {
                                "type": "image",
                                "data": img.get("data", ""),
                                "mimeType": img.get("mimeType", "image/png"),
                            }
                        )
                res = client.call_rpc(
                    "session/prompt",
                    {"sessionId": sid, "prompt": prompt_blocks},
                    timeout=180,
                )
                if "error" in res:
                    raise RuntimeError(str(res["error"].get("message") or res["error"]))
                return "".join(buf).strip()
            finally:
                with self._lock:
                    self._frontdesk_capture.pop((cli_type, sid), None)

        env = os.environ.copy()
        env["CODEX_HOME"] = str(REAL_HOME / (".codex-ark" if cli_type == "codex-ark" else ".codex"))
        env["PATH"] = f"{self.bin_dir}:{REAL_HOME / '.local/bin'}:{env.get('PATH', '')}"
        no_proxy = env.get("NO_PROXY", "")
        parts = [p for p in no_proxy.split(",") if p]
        for host in ("127.0.0.1", "localhost"):
            if host not in parts:
                parts.insert(0, host)
        env["NO_PROXY"] = ",".join(parts)
        env["no_proxy"] = env["NO_PROXY"]

        live_profs = get_cli_profiles(allow_probe=False)
        model_id = conv.get("model_id") or live_profs[cli_type]["default_model"]
        effort = conv.get("thought_level") or "high"
        sid = conv.get("external_session_id") or ""
        img_paths = _save_temp_images(images)
        img_args = []
        for ip in img_paths:
            img_args.extend(["-i", str(ip)])
        if sid:
            cmd = [
                str(CODEX_BIN), "exec", "resume", sid, "--json",
                "--skip-git-repo-check", "-m", model_id,
                "-c", f'model_reasoning_effort="{effort}"',
                "-c", 'approval_policy="never"',
                *img_args,
                prompt_text,
            ]
        else:
            cmd = [
                str(CODEX_BIN), "exec", "--json", "--skip-git-repo-check",
                "-C", cwd, "-m", model_id,
                "-c", f'model_reasoning_effort="{effort}"',
                "-c", 'approval_policy="never"',
                *img_args,
                prompt_text,
            ]
        try:
            proc = subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, text=True, timeout=180)
        finally:
            for ip in img_paths:
                try:
                    ip.unlink(missing_ok=True)
                except OSError:
                    pass
        texts = []
        for raw in (proc.stdout or "").splitlines():
            raw = raw.strip()
            if not raw or not raw.startswith("{"):
                continue
            try:
                ev = json.loads(raw)
            except ValueError:
                continue
            if ev.get("type") == "thread.started" and ev.get("thread_id") and not sid:
                self.store.update_conversation(conv["id"], external_session_id=ev["thread_id"])
            elif ev.get("type") == "item.completed":
                item = ev.get("item") or {}
                if item.get("type") == "agent_message" and item.get("text"):
                    texts.append(item["text"])
        if texts:
            return "\n".join(texts).strip()
        if proc.returncode != 0:
            raise RuntimeError((proc.stderr or f"{cli_type} exited {proc.returncode}").strip()[:300])
        return ""

    def prewarm_main_session(self):
        """Pre-warm the Main Agent's persistent ACP process and session on startup so first turn has 0s cold start."""
        t0 = time.time()
        try:
            conv = self.store.get_main_conversation()
            if not conv:
                return
            cli_type = normalize_cli_type(conv.get("cli_type"))
            if (CLI_PROFILES.get(cli_type) or {}).get("protocol") != "acp":
                return
            cwd = conv.get("cwd") or str(REAL_HOME)
            if not os.path.isdir(cwd):
                cwd = str(REAL_HOME)
            _, sid = self._ensure_acp_session_ready(conv, cli_type, cwd)
            elapsed = round(time.time() - t0, 2)
            LOG.info(
                "Pre-warmed main-agent (%s / %s / %s, sid=%s) in %.2fs",
                cli_type,
                conv.get("model_id"),
                conv.get("thought_level"),
                sid[:8],
                elapsed,
            )
        except Exception:
            LOG.exception("Main Agent pre-warm failed (will retry lazily on first prompt)")

    def get_active_turn(self, conv_id):
        with self._lock:
            t = self._active_turns.get(conv_id)
            if not t:
                return None
            return {
                "id": t["id"],
                "conversation_id": conv_id,
                "role": "assistant",
                "source": "chat",
                "blocks": json.loads(json.dumps(t["blocks"])),
                "created_at": t["started_at"],
                "streaming": True,
            }

    def list_pending_permissions(self, conv_id=None):
        with self._lock:
            items = list(self._pending_perms.values())
        out = []
        for it in items:
            if conv_id and it["conv_id"] != conv_id:
                continue
            out.append(
                {
                    "id": it["id"],
                    "conv_id": it["conv_id"],
                    "tool_call": it["tool_call"],
                    "options": it["options"],
                    "created_at": it["created_at"],
                }
            )
        return out

    def resolve_permission(self, perm_id, decision):
        with self._lock:
            item = self._pending_perms.pop(perm_id, None)
        if not item:
            return False
        conv_id = item["conv_id"]
        options = item["options"] or []
        client = item["client"]
        if decision == "auto" and conv_id:
            self.store.update_conversation(conv_id, permission_mode="auto")
            self.broadcast({"type": "conversation_updated", "conversation": self.store.get_conversation(conv_id)})
            target_prefix = "allow"
        elif decision == "deny":
            target_prefix = "reject"
        else:
            target_prefix = "allow"
        opt_id = None
        for o in options:
            if (o.get("kind") or "").startswith(target_prefix):
                opt_id = o.get("optionId")
                break
        if not opt_id:
            opt_id = options[0].get("optionId") if (options and target_prefix == "allow") else "deny"
        client.send_raw(
            {
                "jsonrpc": "2.0",
                "id": item["rpc_id"],
                "result": {"outcome": {"outcome": "selected", "optionId": opt_id}},
            }
        )
        if conv_id:
            self.store.update_conversation(conv_id, status="running")
            self.broadcast({"type": "conversation_updated", "conversation": self.store.get_conversation(conv_id)})
        self.broadcast({"type": "permission_resolved", "id": perm_id, "conv_id": conv_id, "decision": decision})
        return True

    def _handle_acp_permission(self, client, msg):
        params = msg.get("params") or {}
        sid = params.get("sessionId", "")
        options = params.get("options") or []
        tool_call = params.get("toolCall") or {}
        with self._lock:
            conv_id = self._session_to_conv.get((client.cli_type, sid))
        conv = self.store.get_conversation(conv_id) if conv_id else None
        mode = conv["permission_mode"] if conv else "auto"

        if mode == "auto":
            opt_id = next((o.get("optionId") for o in options if (o.get("kind") or "").startswith("allow")), None)
            if not opt_id:
                opt_id = options[0].get("optionId") if options else "allow"
            client.send_raw(
                {
                    "jsonrpc": "2.0",
                    "id": msg["id"],
                    "result": {"outcome": {"outcome": "selected", "optionId": opt_id}},
                }
            )
            return

        perm_id = str(uuid.uuid4())
        item = {
            "id": perm_id,
            "rpc_id": msg["id"],
            "client": client,
            "conv_id": conv_id,
            "session_id": sid,
            "tool_call": tool_call,
            "options": options,
            "created_at": time.time(),
        }
        with self._lock:
            self._pending_perms[perm_id] = item
        if conv_id:
            updated = self.store.update_conversation(conv_id, status="needs_approval")
            self.broadcast({"type": "conversation_updated", "conversation": updated})
        self.broadcast(
            {
                "type": "permission_request",
                "permission": {
                    "id": perm_id,
                    "conv_id": conv_id,
                    "tool_call": tool_call,
                    "options": options,
                    "created_at": item["created_at"],
                },
            }
        )

    def _begin_unsolicited_wakeup_turn(self, conv_id, cli_type, sid):
        """Auto-takeover unsolicited ACP `session/update` notifications (e.g. reactive wakeup
        after a background `run_command` task, timer, or subagent completes) so `agy` sessions
        preserve full live streaming, persistence, and DOT callback semantics natively.
        Caller holds `self._lock`.
        """
        conv = self.store.get_conversation(conv_id)
        if not conv or conv.get("is_main"):
            return None
        now = time.time()
        turn_id = str(uuid.uuid4())
        turn = {
            "id": turn_id,
            "blocks": [],
            "started_at": now,
            "last_update_at": now,
            "tool_index": {},
            "cancel_reason": None,
            "is_wakeup": True,
        }
        self._active_turns[conv_id] = turn
        updated_conv = self.store.update_conversation(conv_id, status="running", unread=False)
        LOG.info("Auto-started unsolicited ACP wakeup turn for conv=%s (%s sid=%s)", conv_id, cli_type, (sid or "")[:8])
        record_event(
            "acp.wakeup_start",
            source="acp",
            conv_id=conv_id,
            sid=sid or "",
            cli_type=cli_type,
            title=conv.get("title") or "",
        )
        self.broadcast({"type": "conversation_updated", "conversation": updated_conv})
        self.broadcast({"type": "turn_start", "conv_id": conv_id, "turn_id": turn_id, "wakeup": True})
        if self.on_turn_start and updated_conv and not updated_conv.get("is_main") and not updated_conv.get("is_side_chat"):
            try:
                self.on_turn_start(updated_conv, "")
            except Exception:
                LOG.debug("on_turn_start hook error (wakeup) for conv=%s", conv_id, exc_info=True)
        self._emit_activity(conv_id, "step", "后台任务完成，正在自动续写...")
        threading.Thread(
            target=self._watch_wakeup_turn,
            args=(conv_id, turn_id, cli_type, sid),
            daemon=True,
        ).start()
        return turn

    def _watch_wakeup_turn(self, conv_id, turn_id, cli_type, sid):
        """Detect quiet completion of an unsolicited ACP wakeup turn and finalize it cleanly."""
        while True:
            time.sleep(self.WAKEUP_POLL_SEC)
            with self._lock:
                cur = self._active_turns.get(conv_id)
                if not cur or cur.get("id") != turn_id:
                    return
                last_upd = float(cur.get("last_update_at") or cur.get("started_at") or 0.0)
                blocks = list(cur.get("blocks") or [])
            idle_sec = time.time() - last_upd
            has_running_tool = any(
                b.get("type") == "tool" and str(b.get("status") or "").lower() in ("in_progress", "pending", "running")
                for b in blocks
            )
            if has_running_tool and idle_sec < 600.0:
                continue
            has_text = any(b.get("type") in ("text", "error") and (b.get("text") or "").strip() for b in blocks)
            min_quiet = self.WAKEUP_QUIET_WITH_TEXT_SEC if has_text else self.WAKEUP_QUIET_NO_TEXT_SEC
            if idle_sec < min_quiet:
                continue
            still_running = False
            if idle_sec < self.WAKEUP_HARD_IDLE_SEC:
                try:
                    still_running = is_native_session_running(cli_type, sid)
                except Exception:
                    still_running = False
            if still_running:
                continue
            with self._lock:
                cur2 = self._active_turns.get(conv_id)
                if not cur2 or cur2.get("id") != turn_id:
                    return
                if (time.time() - float(cur2.get("last_update_at") or 0.0)) < min_quiet:
                    continue
            LOG.info("Finalizing unsolicited ACP wakeup turn for conv=%s (blocks=%d, idle=%.1fs)", conv_id, len(blocks), idle_sec)
            record_event(
                "acp.wakeup_done",
                source="acp",
                conv_id=conv_id,
                sid=sid or "",
                cli_type=cli_type,
                blocks=len(blocks),
                idle_sec=round(idle_sec, 1),
            )
            self._finalize_turn(conv_id, None)
            return

    def _handle_acp_update(self, cli_type, sid, update):
        kind = update.get("sessionUpdate", "")
        if kind == "available_commands_update":
            cmds = update.get("availableCommands") or []
            norm = [
                {
                    "name": c.get("name") or "",
                    "description": c.get("description") or "",
                }
                for c in cmds
                if isinstance(c, dict) and c.get("name")
            ]
            if norm:
                with self._lock:
                    self._acp_commands = norm
                self.broadcast({"type": "acp_commands_updated", "commands": norm})
            return
        fd_delta_cb = None
        fd_chunk_text = ""
        with self._lock:
            fd_entry = self._frontdesk_capture.get((cli_type, sid))
            if fd_entry is not None:
                if kind == "agent_message_chunk":
                    text = (update.get("content") or {}).get("text", "")
                    if text:
                        fd_entry["buf"].append(text)
                        fd_delta_cb = fd_entry.get("on_delta")
                        fd_chunk_text = text
                else:
                    return
            else:
                cap = self._replay_capture.get((cli_type, sid))
                if cap is not None:
                    cap.append(update)
                    return
                conv_id = self._session_to_conv.get((cli_type, sid))
        if fd_entry is not None:
            if fd_delta_cb and fd_chunk_text:
                try:
                    fd_delta_cb(fd_chunk_text)
                except Exception:
                    LOG.debug("frontdesk on_delta callback error", exc_info=True)
            return
        if not conv_id:
            return

        if kind == "usage_update":
            usage = {
                "used": update.get("used", 0),
                "size": update.get("size", 1048576),
                "turnUsage": ((update.get("_meta") or {}).get("antigravity") or {}).get("turnUsage") or {},
            }
            self.store.update_conversation(conv_id, usage=usage)
            self.broadcast({"type": "usage_update", "conv_id": conv_id, "usage": usage})
            return

        with self._lock:
            turn = self._active_turns.get(conv_id)
            if not turn:
                if kind in ("agent_thought_chunk", "agent_message_chunk", "plan", "tool_call", "tool_call_update"):
                    turn = self._begin_unsolicited_wakeup_turn(conv_id, cli_type, sid)
                if not turn:
                    return
            turn["last_update_at"] = time.time()
            blocks = turn["blocks"]

            if kind == "agent_thought_chunk":
                text = (update.get("content") or {}).get("text", "")
                if not text:
                    return
                if blocks and blocks[-1]["type"] == "thought":
                    blocks[-1]["text"] += text
                else:
                    blocks.append({"type": "thought", "text": text})
                self.broadcast({"type": "thought_delta", "conv_id": conv_id, "text": text})
                first_line = (blocks[-1]["text"].strip().splitlines()[0] if blocks[-1]["text"].strip() else "").strip("*# ")
                if first_line:
                    self._emit_activity(conv_id, "thought", first_line[:90])
                return

            if kind == "agent_message_chunk":
                text = (update.get("content") or {}).get("text", "")
                if not text:
                    return
                if blocks and blocks[-1]["type"] == "text":
                    blocks[-1]["text"] += text
                else:
                    blocks.append({"type": "text", "text": text})
                self.broadcast({"type": "text_delta", "conv_id": conv_id, "text": text})
                return

            if kind == "plan":
                entries = update.get("entries") or []
                if isinstance(entries, list) and entries:
                    status_map = {"completed": "done", "done": "done", "in_progress": "in_progress", "pending": "pending", "failed": "failed", "skipped": "skipped"}
                    steps_list = [
                        {
                            "title": str(e.get("content") or e.get("title") or ""),
                            "status": status_map.get(str(e.get("status") or "pending").lower(), "pending"),
                        }
                        for e in entries
                        if isinstance(e, dict)
                    ]
                    existing_idx = next((i for i, b in enumerate(blocks) if b.get("type") == "steps"), None)
                    step_block = {"type": "steps", "steps": steps_list}
                    if existing_idx is not None:
                        blocks[existing_idx] = step_block
                    else:
                        blocks.append(step_block)
                    self.broadcast({"type": "steps_update", "conv_id": conv_id, "steps": steps_list})
                    cur_step = next((s["title"] for s in steps_list if s.get("status") == "in_progress"), "")
                    if cur_step:
                        self._emit_activity(conv_id, "step", cur_step[:90])
                return

            if kind in ("tool_call", "tool_call_update"):
                tc_id = update.get("toolCallId") or str(uuid.uuid4())
                name = update.get("name") or "tool"
                args = update.get("args") or update.get("rawInput") or {}

                # 1. Special handling for Agy `update_steps` live checklist (with checkmarks!)
                if name == "update_steps" or (tc_id and tc_id in turn.get("steps_call_ids", set())):
                    turn.setdefault("steps_call_ids", set()).add(tc_id)
                    if isinstance(args, dict) and isinstance(args.get("steps"), list):
                        steps_list = [
                            {
                                "title": str(s.get("title") or ""),
                                "status": str(s.get("status") or "pending"),
                            }
                            for s in args["steps"]
                            if isinstance(s, dict)
                        ]
                        existing_idx = next((i for i, b in enumerate(blocks) if b.get("type") == "steps"), None)
                        step_block = {"type": "steps", "steps": steps_list}
                        if existing_idx is not None:
                            blocks[existing_idx] = step_block
                        else:
                            blocks.append(step_block)
                        self.broadcast({"type": "steps_update", "conv_id": conv_id, "steps": steps_list})
                        cur_step = next((s["title"] for s in steps_list if s.get("status") == "in_progress"), "")
                        if cur_step:
                            self._emit_activity(conv_id, "step", cur_step[:90])
                    return

                # 2. Special handling for Agy `ask_question` interactive multiple-choice options!
                if name == "ask_question" and isinstance(args, dict) and isinstance(args.get("questions"), list):
                    q_status = update.get("status") or "pending"
                    q_block = {
                        "type": "question",
                        "toolCallId": tc_id,
                        "status": q_status,
                        "questions": args["questions"],
                    }
                    idx = turn["tool_index"].get(tc_id)
                    if idx is None:
                        turn["tool_index"][tc_id] = len(blocks)
                        blocks.append(q_block)
                    else:
                        blocks[idx] = q_block
                    self.broadcast({"type": "question_update", "conv_id": conv_id, "question": dict(q_block)})
                    return

                idx = turn["tool_index"].get(tc_id)
                output_text = _extract_acp_tool_output(update)
                if idx is None:
                    tc_block = {
                        "type": "tool",
                        "toolCallId": tc_id,
                        "name": name,
                        "title": update.get("title") or name or "Tool",
                        "kind": update.get("kind") or "other",
                        "status": update.get("status") or "in_progress",
                        "args": args,
                        "output": output_text,
                    }
                    turn["tool_index"][tc_id] = len(blocks)
                    blocks.append(tc_block)
                else:
                    tc_block = blocks[idx]
                    for field in ("name", "title", "kind", "status"):
                        if update.get(field):
                            tc_block[field] = update[field]
                    if args:
                        tc_block["args"] = args
                    if output_text:
                        tc_block["output"] = output_text
                self.broadcast({"type": "tool_update", "conv_id": conv_id, "tool": dict(tc_block)})
                self._emit_activity(conv_id, "tool", (tc_block.get("title") or tc_block.get("name") or "执行工具")[:90])

    def load_acp_history(self, cli_type, sid, cwd):
        """Replay a persisted native agy/agy-ark conversation via ACP session/load."""
        if cli_type not in self._acp_clients or not sid:
            return []
        client = self._acp_clients[cli_type]
        client.ensure_proc()
        events = []
        with self._lock:
            self._replay_capture[(cli_type, sid)] = events
        try:
            res = client.call_rpc(
                "session/load",
                {"sessionId": sid, "cwd": cwd or str(REAL_HOME), "mcpServers": []},
                timeout=25,
            )
            if "error" in res:
                return []
        finally:
            with self._lock:
                self._replay_capture.pop((cli_type, sid), None)

        msgs = []
        cur_role = None
        cur_blocks = []

        def flush():
            nonlocal cur_role, cur_blocks
            if cur_role and cur_blocks:
                if cur_role == "user":
                    joined = "".join(b.get("text", "") for b in cur_blocks if b.get("type") == "text")
                    cleaned = clean_user_message_text(joined)
                    if cleaned:
                        msgs.append({"role": "user", "blocks": [{"type": "text", "text": cleaned}]})
                else:
                    msgs.append({"role": cur_role, "blocks": cur_blocks})
            cur_role = None
            cur_blocks = []

        for upd in events:
            su = upd.get("sessionUpdate") or ""
            if su == "user_message_chunk":
                txt = (upd.get("content") or {}).get("text", "")
                if not txt:
                    continue
                if cur_role != "user":
                    flush()
                    cur_role = "user"
                if cur_blocks and cur_blocks[-1]["type"] == "text":
                    cur_blocks[-1]["text"] += txt
                else:
                    cur_blocks.append({"type": "text", "text": txt})
            elif su == "agent_thought_chunk":
                txt = (upd.get("content") or {}).get("text", "")
                if not txt:
                    continue
                if cur_role != "assistant":
                    flush()
                    cur_role = "assistant"
                if cur_blocks and cur_blocks[-1]["type"] == "thought":
                    cur_blocks[-1]["text"] += txt
                else:
                    cur_blocks.append({"type": "thought", "text": txt})
            elif su == "agent_message_chunk":
                txt = (upd.get("content") or {}).get("text", "")
                if not txt:
                    continue
                if cur_role != "assistant":
                    flush()
                    cur_role = "assistant"
                if cur_blocks and cur_blocks[-1]["type"] == "text":
                    cur_blocks[-1]["text"] += txt
                else:
                    cur_blocks.append({"type": "text", "text": txt})
            elif su == "plan":
                if cur_role != "assistant":
                    flush()
                    cur_role = "assistant"
                entries = upd.get("entries") or []
                if isinstance(entries, list) and entries:
                    status_map = {"completed": "done", "done": "done", "in_progress": "in_progress", "pending": "pending", "failed": "failed", "skipped": "skipped"}
                    steps_list = [
                        {"title": str(e.get("content") or e.get("title") or ""), "status": status_map.get(str(e.get("status") or "pending").lower(), "pending")}
                        for e in entries if isinstance(e, dict)
                    ]
                    existing_idx = next((i for i, b in enumerate(cur_blocks) if b.get("type") == "steps"), None)
                    sb = {"type": "steps", "steps": steps_list}
                    if existing_idx is not None:
                        cur_blocks[existing_idx] = sb
                    else:
                        cur_blocks.append(sb)
            elif su in ("tool_call", "tool_call_update"):
                if cur_role != "assistant":
                    flush()
                    cur_role = "assistant"
                name = upd.get("name") or "tool"
                args = upd.get("args") or upd.get("rawInput") or {}
                if name == "update_steps":
                    if isinstance(args, dict) and isinstance(args.get("steps"), list):
                        existing_idx = next((i for i, b in enumerate(cur_blocks) if b.get("type") == "steps"), None)
                        sb = {"type": "steps", "steps": args["steps"]}
                        if existing_idx is not None:
                            cur_blocks[existing_idx] = sb
                        else:
                            cur_blocks.append(sb)
                elif name == "ask_question" and isinstance(args, dict) and isinstance(args.get("questions"), list):
                    cur_blocks.append({"type": "question", "toolCallId": upd.get("toolCallId") or "", "status": upd.get("status") or "completed", "questions": args["questions"]})
                elif su == "tool_call":
                    cur_blocks.append(
                        {
                            "type": "tool",
                            "toolCallId": upd.get("toolCallId") or "",
                            "name": name,
                            "title": upd.get("title") or name,
                            "kind": upd.get("kind") or "other",
                            "status": upd.get("status") or "completed",
                            "args": args,
                            "output": _extract_acp_tool_output(upd),
                        }
                    )
        flush()
        return msgs[-100:]

    # ---------- Queue Helpers ----------
    def _sanitize_queue_item(self, item):
        return {
            "id": item["id"],
            "conv_id": item["conv_id"],
            "text": item.get("text", ""),
            "image_count": len(item.get("images") or []),
            "file_count": len(item.get("attachments") or []),
            "created_at": item["created_at"],
            "immediate": bool(item.get("immediate")),
        }

    def list_queue(self, conv_id):
        with self._lock:
            return [self._sanitize_queue_item(it) for it in self._queues.get(conv_id, [])]

    def list_all_queues(self):
        with self._lock:
            return {
                cid: [self._sanitize_queue_item(it) for it in items]
                for cid, items in self._queues.items()
                if items
            }

    def remove_queued(self, conv_id, item_id):
        with self._lock:
            q = self._queues.get(conv_id)
            if not q:
                return False
            before = len(q)
            self._queues[conv_id] = [it for it in q if it["id"] != item_id]
            removed = len(self._queues[conv_id]) < before
            snap = [self._sanitize_queue_item(it) for it in self._queues[conv_id]]
        if removed:
            self.broadcast({"type": "queue_updated", "conv_id": conv_id, "queue": snap})
        return removed

    def update_queued(self, conv_id, item_id, text):
        new_text = (text or "").strip()
        updated_item = None
        snap = None
        with self._lock:
            q = self._queues.get(conv_id) or []
            for it in q:
                if it["id"] == item_id:
                    if not new_text and not (it.get("images") or it.get("extra_context")):
                        raise ValueError("排队内容不能为空")
                    it["text"] = new_text
                    updated_item = self._sanitize_queue_item(it)
                    break
            if updated_item is not None:
                snap = [self._sanitize_queue_item(it) for it in q]
        if updated_item is not None:
            self.broadcast({"type": "queue_updated", "conv_id": conv_id, "queue": snap})
        return updated_item, snap

    def pin_queued(self, conv_id, item_id):
        moved = False
        snap = None
        with self._lock:
            q = self._queues.get(conv_id) or []
            idx = next((i for i, it in enumerate(q) if it["id"] == item_id), None)
            if idx is None:
                return False, []
            item = q.pop(idx)
            # Place right after any already-steering (immediate) head items, so it runs next!
            insert_at = 0
            if not item.get("immediate"):
                while insert_at < len(q) and q[insert_at].get("immediate"):
                    insert_at += 1
            q.insert(insert_at, item)
            self._queues[conv_id] = q
            moved = True
            snap = [self._sanitize_queue_item(it) for it in q]
        if moved:
            self.broadcast({"type": "queue_updated", "conv_id": conv_id, "queue": snap})
        return moved, snap

    def send_queued_now(self, conv_id, item_id):
        """Promote a queued item into Steering (immediate) state: interrupt the running turn
        and dispatch this item immediately (matching Antigravity Ark Studio semantics).
        """
        need_steer = False
        start_now = None
        with self._lock:
            q = self._queues.get(conv_id) or []
            idx = next((i for i, it in enumerate(q) if it["id"] == item_id), None)
            if idx is None:
                return False
            item = q.pop(idx)
            if conv_id in self._active_turns:
                item["immediate"] = True
                q.insert(0, item)
                self._queues[conv_id] = q
                need_steer = True
            else:
                start_now = item
            snap = [self._sanitize_queue_item(it) for it in self._queues.get(conv_id, [])]
        self.broadcast({"type": "queue_updated", "conv_id": conv_id, "queue": snap})
        if need_steer:
            self.cancel_turn(conv_id, reason="steer")
            return True
        if start_now is not None:
            self.start_prompt(
                conv_id,
                start_now.get("text", ""),
                start_now.get("images") or [],
                mode="queue",
                extra_context=start_now.get("extra_context") or "",
                codex_opts=start_now.get("codex_opts") or {},
                attachments=start_now.get("attachments") or [],
            )
            return True
        return False

    def clear_queue(self, conv_id):
        with self._lock:
            had = bool(self._queues.pop(conv_id, None))
        if had:
            self.broadcast({"type": "queue_updated", "conv_id": conv_id, "queue": []})
        return had

    # ---------- Main Entrypoint ----------
    def start_prompt(self, conv_id, text, images=None, mode="queue", persist_user=True, extra_context="", codex_opts=None, attachments=None):
        images = images or []
        attachments = attachments or []
        codex_opts = codex_opts if isinstance(codex_opts, dict) else {}
        mode = "immediate" if mode == "immediate" else "queue"
        conv = self.store.get_conversation(conv_id)
        if not conv:
            raise ValueError("Conversation not found")

        queued_item = None
        queue_snap = None
        with self._lock:
            if conv_id in self._active_turns:
                queued_item = {
                    "id": str(uuid.uuid4()),
                    "conv_id": conv_id,
                    "text": text,
                    "images": images,
                    "attachments": attachments,
                    "extra_context": extra_context,
                    "codex_opts": codex_opts,
                    "created_at": time.time(),
                    "immediate": (mode == "immediate"),
                }
                q = self._queues.setdefault(conv_id, [])
                if mode == "immediate":
                    q.insert(0, queued_item)
                else:
                    q.append(queued_item)
                queue_snap = [self._sanitize_queue_item(it) for it in q]
            else:
                turn_id = str(uuid.uuid4())
                self._active_turns[conv_id] = {
                    "id": turn_id,
                    "blocks": [],
                    "started_at": time.time(),
                    "tool_index": {},
                    "cancel_reason": None,
                }

        if queued_item is not None:
            self.broadcast({"type": "queue_updated", "conv_id": conv_id, "queue": queue_snap})
            if mode == "immediate":
                self.cancel_turn(conv_id, reason="steer")
            return {
                "queued": True,
                "immediate": (mode == "immediate"),
                "item": self._sanitize_queue_item(queued_item),
                "queue": queue_snap,
            }

        user_msg = None
        if persist_user:
            user_blocks = []
            if text:
                user_blocks.append({"type": "text", "text": text})
            for img in images:
                user_blocks.append(
                    {
                        "type": "image",
                        "mimeType": img.get("mimeType", "image/png"),
                        "data": img.get("data", ""),
                        "name": img.get("name", "image"),
                    }
                )
            for att in attachments:
                if isinstance(att, dict) and att.get("path"):
                    user_blocks.append(
                        {
                            "type": "file",
                            "name": att.get("name") or os.path.basename(att.get("path", "")) or "file",
                            "path": att.get("path", ""),
                            "size": int(att.get("size") or 0),
                        }
                    )
            user_msg = self.store.add_message(conv_id, "user", user_blocks)
            self.broadcast({"type": "user_message", "conv_id": conv_id, "message": user_msg})

        upd_fields = {"status": "running", "unread": False}
        if not conv["is_main"] and not conv.get("is_side_chat") and not conv.get("is_bg_job") and text:
            raw_title = (conv.get("title") or "").strip()
            pref = (conv.get("project_prefix") or "").strip()
            is_default_title = raw_title in ("New Session", "新建对话") or (pref and raw_title == f"[{pref}] New Session")
            if is_default_title:
                first_line = " ".join(text.strip().splitlines())[:48]
                if first_line:
                    upd_fields["title"] = format_prefixed_title(first_line, pref)

        updated_conv = self.store.update_conversation(conv_id, **upd_fields)
        self.broadcast({"type": "conversation_updated", "conversation": updated_conv})
        if not updated_conv["is_main"] and not updated_conv.get("is_side_chat") and not updated_conv.get("is_bg_job") and not self.store.get_todo_by_conv(conv_id):
            self.store.create_todo(
                title=updated_conv["title"],
                purpose=updated_conv.get("purpose") or "开发实现",
                project_prefix=updated_conv.get("project_prefix") or "",
                cli_type=updated_conv.get("cli_type") or "agy",
                linked_conv_id=conv_id,
                cwd=updated_conv.get("cwd") or "",
                status="in_progress",
                progress=15,
                source="session",
                summary="正在执行中...",
            )
            self.broadcast({"type": "todos_changed", "todos": self.store.list_todos()})
        self.broadcast({"type": "turn_start", "conv_id": conv_id, "turn_id": turn_id})
        if self.on_turn_start and updated_conv and not updated_conv.get("is_main") and not updated_conv.get("is_side_chat"):
            try:
                self.on_turn_start(updated_conv, text or "")
            except Exception:
                LOG.debug("on_turn_start hook error for conv=%s", conv_id, exc_info=True)

        threading.Thread(
            target=self._run_worker,
            args=(conv_id, text, images, extra_context, codex_opts),
            daemon=True,
        ).start()
        return {"queued": False, "message": user_msg}

    def _run_worker(self, conv_id, text, images, extra_context="", codex_opts=None):
        err_msg = None
        acquired = False
        try:
            # Acquire global concurrency slot (protects host when 100+ agents are spawned at once)
            if not self._sem.acquire(timeout=300):
                raise RuntimeError("并发调度池繁忙超时，请稍后重试")
            acquired = True

            conv = self.store.get_conversation(conv_id)
            if not conv:
                return
            cli_type = normalize_cli_type(conv.get("cli_type"))
            cwd = conv.get("cwd") or str(REAL_HOME)
            if not os.path.isdir(cwd):
                cwd = str(REAL_HOME)

            effective_text = text
            if conv.get("is_side_chat") and not conv.get("external_session_id"):
                parent_id = conv.get("parent_conv_id") or ""
                parent_conv = self.store.get_conversation(parent_id) if parent_id else None
                parent_excerpt = self.store.build_parent_context_excerpt(parent_id) if parent_id else ""
                p_title = (parent_conv.get("title") if parent_conv else "") or "当前会话"
                side_preamble = (
                    "<side_chat_context>\n"
                    f"你是附属于「{p_title}」的侧边追问助手（Side Chat）。\n"
                    "规则：\n"
                    "1. 仅围绕用户的提问与引用片段提供直接、精准、简洁的探讨或解答。\n"
                    "2. 这是一个只读附庸探讨通道，不要主动改写主对话状态、不要向主 Agent 汇报、不要派发多余任务（除非用户明确要求）。\n"
                )
                if parent_excerpt:
                    side_preamble += f"\n主对话近期上下文参考：\n{parent_excerpt}\n"
                side_preamble += "</side_chat_context>\n\n---\n用户提问：\n"
                effective_text = f"{side_preamble}{text}"
            elif conv["is_main"]:
                ctx_parts = []
                if not conv.get("external_session_id") and self.main_system_preamble_fn:
                    preamble = self.main_system_preamble_fn()
                    if preamble:
                        ctx_parts.append(preamble)
                if self.main_turn_context_fn:
                    turn_ctx = self.main_turn_context_fn()
                    if turn_ctx:
                        ctx_parts.append(turn_ctx)
                if ctx_parts:
                    effective_text = "\n\n".join(ctx_parts) + f"\n\n---\n用户消息：\n{text}"
            if extra_context:
                effective_text = f"{extra_context}\n\n{effective_text}"

            live_profs = get_cli_profiles(allow_probe=False)
            proto = (live_profs.get(cli_type) or CLI_PROFILES.get(cli_type) or {}).get("protocol") or "acp"
            if is_remote_cli_type(cli_type):
                self._run_worker_cli_turn(conv, cli_type, cwd, effective_text, images)
            elif proto == "acp":
                self._run_acp_turn(conv, cli_type, cwd, effective_text, images)
            elif proto == "claude_exec":
                self._run_claude_turn(conv, cli_type, cwd, effective_text)
            else:
                self._run_codex_turn(conv, cli_type, cwd, effective_text, images=images, codex_opts=codex_opts)
        except Exception as exc:
            err_msg = f"{type(exc).__name__}: {exc}"
            LOG.exception("Turn failed for conv=%s", conv_id)
        finally:
            if acquired:
                self._sem.release()
            self._finalize_turn(conv_id, err_msg)

    def _run_worker_cli_turn(self, conv, cli_type, cwd, text, images):
        """Execute a full streaming AI CLI session turn on a connected remote Worker node (e.g. MacBook)."""
        conv_id = conv["id"]
        if self._worker_hub is None:
            raise RuntimeError("WorkerHub 未初始化，无法调度远端 Worker CLI")
        node_id, base_cli = parse_remote_cli_type(cli_type)
        if not node_id or not base_cli:
            raise ValueError(f"无效的远端 Worker CLI 类型：{cli_type}")

        _, rprofs, _ = self._worker_hub.get_remote_cli_catalog()
        rprof = rprofs.get(cli_type) or {}
        model_id = conv.get("model_id") or rprof.get("default_model") or ""
        effort = conv.get("thought_level") or "high"
        perm_mode = conv.get("permission_mode") or "auto"
        ext_sid = conv.get("external_session_id") or ""

        def _on_event(ev):
            kind = ev.get("kind") or ""
            if kind == "session_id":
                sid = (ev.get("session_id") or "").strip()
                if sid:
                    self.store.update_conversation(conv_id, external_session_id=sid)
                return
            if kind == "usage":
                usage = ev.get("usage") or {}
                if isinstance(usage, dict):
                    u = {
                        "used": (usage.get("input_tokens", 0) or 0) + (usage.get("output_tokens", 0) or 0),
                        "size": 256000,
                        "turnUsage": {
                            "cachedReadTokens": usage.get("cached_input_tokens", 0),
                            "outputTokens": usage.get("output_tokens", 0),
                        },
                    }
                    self.store.update_conversation(conv_id, usage=u)
                    self.broadcast({"type": "usage_update", "conv_id": conv_id, "usage": u})
                return

            with self._lock:
                turn = self._active_turns.get(conv_id)
                if not turn:
                    return
                blocks = turn["blocks"]
                if kind == "thought":
                    txt = str(ev.get("text") or "")
                    if not txt:
                        return
                    if blocks and blocks[-1]["type"] == "thought":
                        blocks[-1]["text"] += txt
                    else:
                        blocks.append({"type": "thought", "text": txt})
                    self.broadcast({"type": "thought_delta", "conv_id": conv_id, "text": txt})
                elif kind == "text":
                    txt = str(ev.get("text") or "")
                    if not txt:
                        return
                    if blocks and blocks[-1]["type"] == "text":
                        blocks[-1]["text"] += txt
                    else:
                        blocks.append({"type": "text", "text": txt})
                    self.broadcast({"type": "text_delta", "conv_id": conv_id, "text": txt})
                elif kind == "tool_call":
                    tc_id = str(ev.get("id") or f"tc-{uuid.uuid4().hex[:8]}")
                    title = str(ev.get("title") or "Remote Tool")
                    st = str(ev.get("status") or "in_progress")
                    output = str(ev.get("output") or "")
                    existing = next((b for b in blocks if b.get("type") == "tool" and b.get("id") == tc_id), None)
                    if existing:
                        existing["status"] = st
                        if title:
                            existing["title"] = title
                        if output:
                            existing["output"] = output
                        self.broadcast({"type": "tool_update", "conv_id": conv_id, "tool": dict(existing)})
                    else:
                        tb = {"type": "tool", "id": tc_id, "title": title, "status": st, "output": output}
                        blocks.append(tb)
                        self.broadcast({"type": "tool_call", "conv_id": conv_id, "tool": dict(tb)})
                    if callable(self.on_activity):
                        self.on_activity(conv_id, "tool", title)

        def _on_job_created(jid):
            with self._lock:
                self._active_worker_jobs[conv_id] = jid

        payload = {
            "cli": base_cli,
            "prompt": text,
            "cwd": cwd,
            "model_id": model_id,
            "thought_level": effort,
            "permission_mode": perm_mode,
            "session_id": ext_sid,
            "images": [
                {"data": img.get("data", ""), "mimeType": img.get("mimeType", "image/png")}
                for img in (images or [])
                if img.get("data")
            ],
            "timeout": 900,
        }
        try:
            job = self._worker_hub.dispatch_job(
                node_id,
                "cli_turn",
                payload,
                wait=True,
                timeout=900.0,
                on_cli_event=_on_event,
                on_job_created=_on_job_created,
            )
        finally:
            with self._lock:
                self._active_worker_jobs.pop(conv_id, None)

        if isinstance(job, dict):
            extra = job.get("extra") or {}
            if extra.get("session_id"):
                self.store.update_conversation(conv_id, external_session_id=str(extra["session_id"]))
            # Fallback if worker returned stdout without streaming chunks
            if job.get("status") == "done" and (job.get("stdout") or "").strip():
                with self._lock:
                    turn = self._active_turns.get(conv_id)
                    if turn is not None and not any(b.get("type") == "text" for b in turn["blocks"]):
                        txt = job["stdout"]
                        turn["blocks"].append({"type": "text", "text": txt})
                        self.broadcast({"type": "text_delta", "conv_id": conv_id, "text": txt})
            if job.get("status") not in ("done", "canceled"):
                raise RuntimeError(job.get("error") or job.get("stderr") or f"远端 Worker CLI 执行失败 ({job.get('status')})")

    def _run_acp_turn(self, conv, cli_type, cwd, text, images):
        client, sid = self._ensure_acp_session_ready(conv, cli_type, cwd)

        prompt_blocks = []
        if text:
            prompt_blocks.append({"type": "text", "text": text})
        for img in images or []:
            prompt_blocks.append(
                {"type": "image", "data": img.get("data", ""), "mimeType": img.get("mimeType", "image/png")}
            )
        t0 = time.monotonic()
        record_event(
            "acp.prompt_start",
            source="acp",
            conv_id=conv.get("id") or "",
            sid=sid or "",
            cli_type=cli_type,
            text_len=len(text or ""),
            images=len(images or []),
        )
        res = client.call_rpc(
            "session/prompt",
            {"sessionId": sid, "prompt": prompt_blocks},
            timeout=28800,
            idle_timeout=1800,
            sid=sid,
        )
        dt = round(time.monotonic() - t0, 2)
        if "error" in res:
            err_text = str(res["error"].get("message") or res["error"])
            record_event(
                "acp.prompt_error",
                level="error",
                source="acp",
                conv_id=conv.get("id") or "",
                sid=sid or "",
                cli_type=cli_type,
                elapsed_sec=dt,
                error=err_text,
            )
            raise RuntimeError(err_text)
        record_event(
            "acp.prompt_done",
            source="acp",
            conv_id=conv.get("id") or "",
            sid=sid or "",
            cli_type=cli_type,
            elapsed_sec=dt,
            stop_reason=(res.get("result") or {}).get("stopReason") if isinstance(res.get("result"), dict) else "",
        )

    def _run_claude_turn(self, conv, cli_type, cwd, text):
        """Execute a native Claude Code turn using `claude -p --output-format stream-json --verbose`."""
        claude_bin = find_binary("claude") or str(CLAUDE_BIN)
        if not claude_bin or not os.path.isfile(claude_bin):
            raise RuntimeError("Claude Code CLI (`claude`) is not installed on this node.")
        conv_id = conv["id"]
        sid = (conv.get("external_session_id") or "").strip()
        model_id = (conv.get("model_id") or "").strip()
        cmd = [claude_bin, "-p", "--output-format", "stream-json", "--verbose"]
        if conv.get("permission_mode") == "auto":
            cmd.append("--dangerously-skip-permissions")
        if model_id:
            cmd.extend(["--model", model_id])
        if sid:
            cmd.extend(["--resume", sid])
        cmd.append(text)
        env = os.environ.copy()
        env["PA_API_URL"] = self.api_url
        if self.internal_token:
            env["PA_INTERNAL_TOKEN"] = self.internal_token
        proc = subprocess.Popen(
            cmd,
            cwd=cwd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            bufsize=1,
            env=env,
        )
        with self._lock:
            self._active_codex_procs[conv_id] = proc
        stderr_chunks = []

        def _drain_err():
            try:
                for ln in proc.stderr:
                    stderr_chunks.append(ln)
            except Exception:
                pass

        t_err = threading.Thread(target=_drain_err, daemon=True)
        t_err.start()
        try:
            for raw in proc.stdout:
                raw = raw.strip()
                if not raw:
                    continue
                try:
                    ev = json.loads(raw)
                except ValueError:
                    continue
                etype = ev.get("type") or ""
                if ev.get("session_id"):
                    self.store.update_conversation(conv_id, external_session_id=str(ev["session_id"]))
                if etype == "assistant":
                    msg = ev.get("message") or {}
                    for blk in msg.get("content") or []:
                        if not isinstance(blk, dict):
                            continue
                        bt = blk.get("type")
                        with self._lock:
                            turn = self._active_turns.get(conv_id)
                            if not turn:
                                continue
                            blocks = turn["blocks"]
                            if bt == "text" and blk.get("text"):
                                txt = str(blk["text"])
                                if blocks and blocks[-1]["type"] == "text":
                                    blocks[-1]["text"] += txt
                                else:
                                    blocks.append({"type": "text", "text": txt})
                                self.broadcast({"type": "text_delta", "conv_id": conv_id, "text": txt})
                            elif bt == "thinking" and blk.get("thinking"):
                                txt = str(blk["thinking"])
                                if blocks and blocks[-1]["type"] == "thought":
                                    blocks[-1]["text"] += txt
                                else:
                                    blocks.append({"type": "thought", "text": txt})
                                self.broadcast({"type": "thought_delta", "conv_id": conv_id, "text": txt})
                            elif bt == "tool_use":
                                tc_id = str(blk.get("id") or f"tc-{uuid.uuid4().hex[:8]}")
                                title = str(blk.get("name") or "Tool")
                                tb = {"type": "tool", "id": tc_id, "title": title, "status": "in_progress", "output": ""}
                                blocks.append(tb)
                                self.broadcast({"type": "tool_call", "conv_id": conv_id, "tool": dict(tb)})
                elif etype == "result" and ev.get("result"):
                    with self._lock:
                        turn = self._active_turns.get(conv_id)
                        if turn and not any(b.get("type") == "text" for b in turn["blocks"]):
                            txt = str(ev["result"])
                            turn["blocks"].append({"type": "text", "text": txt})
                            self.broadcast({"type": "text_delta", "conv_id": conv_id, "text": txt})
        finally:
            rc = proc.wait()
            t_err.join(timeout=2)
            with self._lock:
                self._active_codex_procs.pop(conv_id, None)
        if rc != 0:
            err = "".join(stderr_chunks).strip()[:800]
            raise RuntimeError(err or f"claude exited with code {rc}")

    def _run_codex_turn(self, conv, cli_type, cwd, text, images=None, codex_opts=None):
        codex_opts = codex_opts if isinstance(codex_opts, dict) else {}
        env = os.environ.copy()
        env["CODEX_HOME"] = str(REAL_HOME / (".codex-ark" if cli_type == "codex-ark" else ".codex"))
        env["PA_API_URL"] = self.api_url
        if self.internal_token:
            env["PA_INTERNAL_TOKEN"] = self.internal_token
        env["PA_CONV_ID"] = conv["id"]
        env["PATH"] = f"{self.bin_dir}:{REAL_HOME / '.local/bin'}:{env.get('PATH', '')}"
        no_proxy = env.get("NO_PROXY", "")
        parts = [p for p in no_proxy.split(",") if p]
        for host in ("127.0.0.1", "localhost"):
            if host not in parts:
                parts.insert(0, host)
        env["NO_PROXY"] = ",".join(parts)
        env["no_proxy"] = env["NO_PROXY"]

        sid = conv.get("external_session_id") or ""
        live_profs = get_cli_profiles(allow_probe=False)
        model_id = conv.get("model_id") or live_profs[cli_type]["default_model"]
        effort = conv.get("thought_level") or "high"
        approval_cfg = 'approval_policy="never"' if conv.get("permission_mode") == "auto" else 'approvals_reviewer="auto_review"'

        extra_flags = []
        if codex_opts.get("goal"):
            extra_flags.extend(["--enable", "goals"])
            text = (
                "<codex_goal_mode>\n"
                "用户已启用【目标持续推进模式 (Goal Mode)】。\n"
                "请明确拆解目标验收标准，自主持续执行、排查、测试与验证，遇到小阻断优先自行定位解决，不要半途停下，直到目标完整达成并给出实测验收证据。\n"
                "</codex_goal_mode>\n\n" + text
            )
        if codex_opts.get("plan"):
            text = (
                "<codex_plan_mode>\n"
                "用户已启用【计划模式 (Plan Mode)】。本轮请只读调研代码与环境，不要修改任何文件或执行写操作，给出清晰、可落地的分步实施计划与关键风险点，等待用户确认后再动手。\n"
                "</codex_plan_mode>\n\n" + text
            )
        if codex_opts.get("fast"):
            extra_flags.extend(["-c", "fast_mode=true"])

        img_paths = _save_temp_images(images)
        img_args = []
        for ip in img_paths:
            img_args.extend(["-i", str(ip)])

        if codex_opts.get("review"):
            cmd = [
                str(CODEX_BIN),
                "exec",
                "review",
                "--json",
                "--uncommitted",
                "-c",
                f'model_reasoning_effort="{effort}"',
                *extra_flags,
            ]
            if (text or "").strip():
                cmd.append("-")
        elif sid:
            cmd = [
                str(CODEX_BIN),
                "exec",
                "resume",
                sid,
                "--json",
                "--skip-git-repo-check",
                "-m",
                model_id,
                "-c",
                f'model_reasoning_effort="{effort}"',
                "-c",
                approval_cfg,
                *extra_flags,
                *img_args,
                "-",
            ]
        else:
            sandbox_args = ["-s", "read-only"] if codex_opts.get("plan") else []
            cmd = [
                str(CODEX_BIN),
                "exec",
                "--json",
                "--skip-git-repo-check",
                "-C",
                cwd,
                "-m",
                model_id,
                "-c",
                f'model_reasoning_effort="{effort}"',
                "-c",
                approval_cfg,
                *sandbox_args,
                *extra_flags,
                *img_args,
                "-",
            ]

        proc = subprocess.Popen(
            cmd,
            cwd=cwd,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            bufsize=1,
            env=env,
        )
        with self._lock:
            self._active_procs[conv["id"]] = proc

        try:
            if "-" in cmd:
                proc.stdin.write(text)
            proc.stdin.close()
        except Exception:
            pass

        stderr_lines = []

        def _drain_err():
            try:
                for line in proc.stderr:
                    stderr_lines.append(line.rstrip())
            except Exception:
                pass

        err_t = threading.Thread(target=_drain_err, daemon=True)
        err_t.start()

        try:
            for raw in proc.stdout:
                raw = raw.strip()
                if not raw or not raw.startswith("{"):
                    continue
                try:
                    ev = json.loads(raw)
                except ValueError:
                    continue
                self._handle_codex_event(conv["id"], ev)
            rc = proc.wait(timeout=30)
            err_t.join(timeout=2)
            with self._lock:
                turn = self._active_turns.get(conv["id"])
                cancelled = bool(turn and turn.get("cancel_reason"))
            if rc != 0 and not cancelled:
                err_tail = "\n".join(stderr_lines[-6:]).strip()
                raise RuntimeError(err_tail or f"{cli_type} exited with code {rc}")
        finally:
            with self._lock:
                self._active_procs.pop(conv["id"], None)
            for ip in img_paths:
                try:
                    ip.unlink(missing_ok=True)
                except OSError:
                    pass

    def _handle_codex_event(self, conv_id, ev):
        etype = ev.get("type") or ""
        if etype == "thread.started":
            tid = ev.get("thread_id") or ""
            if tid:
                self.store.update_conversation(conv_id, external_session_id=tid)
            return
        if etype == "turn.completed":
            usage = ev.get("usage") or {}
            if usage:
                u = {
                    "used": usage.get("input_tokens", 0) + usage.get("output_tokens", 0),
                    "size": 256000,
                    "turnUsage": {
                        "cachedReadTokens": usage.get("cached_input_tokens", 0),
                        "outputTokens": usage.get("output_tokens", 0),
                    },
                }
                self.store.update_conversation(conv_id, usage=u)
                self.broadcast({"type": "usage_update", "conv_id": conv_id, "usage": u})
            return
        if etype in ("turn.failed", "error"):
            msg = ev.get("message") or (ev.get("error") or {}).get("message") or str(ev)
            raise RuntimeError(msg)

        if etype not in ("item.started", "item.updated", "item.completed"):
            return
        item = ev.get("item") or {}
        itype = item.get("type") or ""
        item_id = item.get("id") or str(uuid.uuid4())

        with self._lock:
            turn = self._active_turns.get(conv_id)
            if not turn:
                return
            blocks = turn["blocks"]

            if itype == "reasoning":
                txt = item.get("text") or ""
                if not txt:
                    return
                if blocks and blocks[-1]["type"] == "thought":
                    prev = blocks[-1]["text"]
                    delta = txt[len(prev):] if txt.startswith(prev) else txt
                    blocks[-1]["text"] = txt
                else:
                    delta = txt
                    blocks.append({"type": "thought", "text": txt})
                if delta:
                    self.broadcast({"type": "thought_delta", "conv_id": conv_id, "text": delta})
                return

            if itype == "agent_message":
                txt = item.get("text") or ""
                if not txt:
                    return
                if blocks and blocks[-1]["type"] == "text":
                    prev = blocks[-1]["text"]
                    delta = txt[len(prev):] if txt.startswith(prev) else ("\n" + txt)
                    blocks[-1]["text"] = txt if txt.startswith(prev) else (prev + "\n" + txt)
                else:
                    delta = txt
                    blocks.append({"type": "text", "text": txt})
                if delta:
                    self.broadcast({"type": "text_delta", "conv_id": conv_id, "text": delta})
                return

            if itype == "todo_list":
                raw_items = item.get("items") or []
                if isinstance(raw_items, list) and raw_items:
                    steps_list = []
                    first_open_seen = False
                    for it in raw_items:
                        if not isinstance(it, dict):
                            continue
                        done = bool(it.get("completed"))
                        if done:
                            st = "done"
                        elif not first_open_seen and etype != "item.completed":
                            st = "in_progress"
                            first_open_seen = True
                        else:
                            st = "pending"
                        steps_list.append({"title": str(it.get("text") or it.get("title") or ""), "status": st})
                    existing_idx = next((i for i, b in enumerate(blocks) if b.get("type") == "steps"), None)
                    sb = {"type": "steps", "steps": steps_list}
                    if existing_idx is not None:
                        blocks[existing_idx] = sb
                    else:
                        blocks.append(sb)
                    self.broadcast({"type": "steps_update", "conv_id": conv_id, "steps": steps_list})
                    cur_step = next((s["title"] for s in steps_list if s.get("status") == "in_progress"), "")
                    if cur_step:
                        self._emit_activity(conv_id, "step", cur_step[:90])
                return

            # Tool / command / file change / web search items
            if itype in ("command_execution", "file_change", "mcp_tool_call", "web_search", "tool_call"):
                status = "completed" if etype == "item.completed" else "in_progress"
                if item.get("status") in ("failed", "error"):
                    status = "error"
                title = (
                    item.get("command")
                    or item.get("tool")
                    or item.get("query")
                    or item.get("name")
                    or itype
                )
                output = (
                    item.get("aggregated_output")
                    or item.get("output")
                    or item.get("result")
                    or ""
                )
                if isinstance(output, (dict, list)):
                    output = json.dumps(output, ensure_ascii=False, indent=2)[:4000]
                codex_args = item.get("arguments") or ({"command": item.get("command")} if item.get("command") else {})
                if itype == "file_change" and item.get("changes"):
                    codex_args = dict(codex_args) if isinstance(codex_args, dict) else {}
                    codex_args["changes"] = item.get("changes")
                idx = turn["tool_index"].get(item_id)
                if idx is None:
                    tc_block = {
                        "type": "tool",
                        "toolCallId": item_id,
                        "name": itype,
                        "title": str(title)[:140],
                        "kind": "execute" if itype == "command_execution" else ("edit" if itype == "file_change" else "other"),
                        "status": status,
                        "args": codex_args,
                        "output": str(output)[:4000],
                    }
                    turn["tool_index"][item_id] = len(blocks)
                    blocks.append(tc_block)
                else:
                    tc_block = blocks[idx]
                    tc_block["status"] = status
                    if output:
                        tc_block["output"] = str(output)[:4000]
                self.broadcast({"type": "tool_update", "conv_id": conv_id, "tool": dict(tc_block)})
                self._emit_activity(conv_id, "tool", (tc_block.get("title") or tc_block.get("name") or "执行工具")[:90])

    def _finalize_turn(self, conv_id, err_msg):
        next_item = None
        next_queue_snap = None
        with self._lock:
            turn = self._active_turns.pop(conv_id, None)
            for pid in [k for k, v in self._pending_perms.items() if v["conv_id"] == conv_id]:
                self._pending_perms.pop(pid, None)
            cancel_reason = turn.get("cancel_reason") if turn else None
            if cancel_reason != "user":
                q = self._queues.get(conv_id)
                if q:
                    next_item = q.pop(0)
                    next_queue_snap = [self._sanitize_queue_item(it) for it in q]

        blocks = turn["blocks"] if turn else []
        elapsed = round(time.time() - turn["started_at"], 1) if turn else 0
        if cancel_reason in ("user", "steer"):
            err_msg = None
        if err_msg:
            blocks.append({"type": "error", "text": err_msg})
        if blocks and elapsed > 0:
            blocks.append({"type": "meta", "duration": elapsed})

        saved_msg = None
        summary = ""
        if blocks:
            saved_msg = self.store.add_message(conv_id, "assistant", blocks)
            texts = [b.get("text", "").strip() for b in blocks if b.get("type") == "text" and b.get("text")]
            summary = ("\n".join(texts).strip() or (err_msg or ""))[:400]

        conv_before = self.store.get_conversation(conv_id)
        if not conv_before:
            return
        status = "error" if err_msg else ("idle" if conv_before["is_main"] else "done")
        native_state = ""
        if (
            not err_msg
            and not conv_before["is_main"]
            and cancel_reason != "user"
            and next_item is None
            and conv_before.get("external_session_id")
            and conv_before.get("cli_type") in ("agy", "agy-ark")
        ):
            try:
                native_state = get_native_session_state(conv_before["cli_type"], conv_before["external_session_id"])
                if native_state in ("waiting", "running"):
                    status = native_state
            except Exception:
                pass
        updated_conv = self.store.update_conversation(
            conv_id,
            status=status,
            unread=(next_item is None),
            last_summary=summary or conv_before.get("last_summary", ""),
        )
        record_event(
            "turn.done",
            level="error" if err_msg else "info",
            source="backend",
            conv_id=conv_id,
            sid=conv_before.get("external_session_id") or "",
            cli_type=conv_before.get("cli_type") or "",
            prev_status=conv_before.get("status") or "",
            status=status,
            native_state=native_state,
            elapsed_sec=elapsed,
            cancel_reason=cancel_reason or "",
            is_wakeup=bool(turn.get("is_wakeup")) if turn else False,
            error=err_msg or "",
        )
        self.broadcast(
            {
                "type": "turn_done",
                "conv_id": conv_id,
                "message": saved_msg,
                "conversation": updated_conv,
                "error": err_msg,
            }
        )

        # Fire DOT orchestrator callback for worker sessions (never for side chats)
        if self.on_turn_done and updated_conv and not updated_conv["is_main"] and not updated_conv.get("is_side_chat") and cancel_reason != "steer":
            try:
                self.on_turn_done(updated_conv, saved_msg, err_msg, elapsed)
            except Exception:
                LOG.exception("on_turn_done hook error for conv=%s", conv_id)

        if next_item is not None:
            self.broadcast({"type": "queue_updated", "conv_id": conv_id, "queue": next_queue_snap or []})
            try:
                self.start_prompt(
                    conv_id,
                    next_item.get("text", ""),
                    next_item.get("images") or [],
                    mode="queue",
                    extra_context=next_item.get("extra_context") or "",
                    codex_opts=next_item.get("codex_opts") or {},
                    attachments=next_item.get("attachments") or [],
                )
            except Exception:
                LOG.exception("Failed to dispatch queued prompt for conv=%s", conv_id)
        elif updated_conv and not updated_conv.get("is_bg_job") and not updated_conv.get("is_side_chat") and cancel_reason != "steer":
            self.schedule_predict_next_prompt(conv_id)

    def cancel_turn(self, conv_id, reason="user"):
        with self._lock:
            turn = self._active_turns.get(conv_id)
            if turn is not None:
                turn["cancel_reason"] = reason
            proc = self._active_procs.get(conv_id)
            wjob_id = self._active_worker_jobs.get(conv_id)
            pending_ids = [k for k, v in self._pending_perms.items() if v["conv_id"] == conv_id]
        for pid in pending_ids:
            self.resolve_permission(pid, "deny")
        if wjob_id and self._worker_hub is not None:
            self._worker_hub.cancel_job(wjob_id)
            return True
        if proc and proc.poll() is None:
            try:
                proc.terminate()
            except Exception:
                pass
            return True
        conv = self.store.get_conversation(conv_id)
        if not conv or not conv.get("external_session_id"):
            return False
        cli_type = normalize_cli_type(conv.get("cli_type"))
        if cli_type in self._acp_clients:
            try:
                self._acp_clients[cli_type].send_raw(
                    {"jsonrpc": "2.0", "method": "session/cancel", "params": {"sessionId": conv["external_session_id"]}}
                )
                return True
            except Exception:
                return False
        return False

    def attach_worker_hub(self, worker_hub):
        self._worker_hub = worker_hub

    def shutdown(self):
        for client in self._acp_clients.values():
            client.shutdown()
        with self._lock:
            for proc in list(self._active_procs.values()):
                if proc.poll() is None:
                    try:
                        proc.terminate()
                    except Exception:
                        pass
