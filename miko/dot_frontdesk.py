"""Full-Duplex Dual-Loop DOT Frontdesk (System-1) + Live Progress Blackboard.

Architecture aligned with Codex DOT & Realtime-Venus Dual-Loop Runtime:
  - System-1 Frontdesk: runs on Main Agent's chosen native CLI/model (default: official `agy` /
    `gemini-helium` / `high` via pre-warmed ACP — ZERO Ark proxy, ZERO blocking tool execution).
    Immediately marks user messages read, replies naturally in one fast turn, chooses a cute
    contextual emoji for background activity, and releases the chat channel immediately!
  - Live Progress Blackboard: receives real-time step/tool/thought events from System-2 workers
    in O(1) memory, so mid-task follow-up messages get instant progress-aware replies!
  - System-2 Background Workers:
      1. Lightweight queries (weather, calendar, issues, quick lookups) -> invisible `is_bg_job=1`
         worker (no sidebar clutter, cute `[emoji] ···` pill in Main Agent, clean answer delivered
         directly into Main Agent chat on completion).
      2. Heavy coding/research tasks -> visible independent Session in sidebar + unified TODO,
         using the user's configured default Dispatch CLI/model/effort!
"""
import json
import logging
import os
import pathlib
import random
import re
import threading
import time
import uuid

from miko.cli_registry import CLI_PROFILES, is_remote_cli_type, normalize_cli_type, normalize_purpose
from miko.config import (
    friendly_path,
    get_default_code_dir,
    get_home_dir,
    get_project_aliases,
    get_repo_intent_rules,
    get_wiki_root,
    get_workspace_roots,
    is_home_or_generic_cwd,
)
from miko.store import MAIN_CONV_ID

LOG = logging.getLogger("personal-agent.frontdesk")

_JSON_BLOCK_RE = re.compile(r"```(?:json)?\s*([\s\S]*?)```", re.IGNORECASE)
_DOT_ACTION_RE = re.compile(
    r"(?:```(?:xml|json)?\s*)?<dot_action>\s*([\s\S]*?)\s*</dot_action>(?:\s*```)?",
    re.IGNORECASE,
)
_DOT_ACTION_OPEN_RE = re.compile(r"(?:```(?:xml|json)?\s*)?<dot_action\b", re.IGNORECASE)
_ACTION_TAG_PREFIX = "<dot_action>"
_DEFAULT_EMOJIS = ("✨", "🔍", "🐾", "🌿", "🫧", "🦊", "🛰️", "🎯", "🧸", "🐛")


def extract_tldr(text, max_chars=240):
    """Extract a crisp 2-3 line executive summary from a Markdown report for compact Result Cards."""
    raw = (text or "").strip()
    if not raw:
        return ""
    lines = []
    in_code = False
    for ln in raw.splitlines():
        s = ln.strip()
        if s.startswith("```"):
            in_code = not in_code
            continue
        if in_code or not s:
            continue
        if s.startswith("|") and set(s.replace("|", "").replace("-", "").replace(":", "").strip()) == set():
            continue
        if re.match(r"^[-=*_]{3,}$", s):
            continue
        # Strip leading markdown heading hashes while keeping bold/inline code readable
        clean = re.sub(r"^#+\s*", "", s)
        # Skip boilerplate preamble like "子 Session ... 已完成"
        if not lines and clean.startswith("子 Session ") and "耗时" in clean:
            continue
        lines.append(clean)
        if len("\n".join(lines)) >= max_chars or len(lines) >= 3:
            break
    out = "\n".join(lines).strip()
    if len(out) > max_chars + 40:
        out = out[: max_chars + 36].rstrip() + "…"
    return out


def is_long_task_report(text):
    raw = (text or "").strip()
    return len(raw) > 280 or raw.count("\n") >= 5


def _clean_trigger_preview(text):
    clean = re.sub(r"<mentioned_context>[\s\S]*?</mentioned_context>", "", text or "").strip()
    one_line = re.sub(r"\s+", " ", clean).strip()
    return one_line[:110]


_DEFAULT_REPO_INTENT_RULES = (
    (
        "personal-agent-studio",
        "Miko",
        (
            "personal agent", "personal-agent", "dot studio", "miko",
            "工作节点", "master节点", "master 节点", "多节点", "设置节点",
            "收件箱", "统一 todo", "统一todo", "侧边栏", "侧边聊天", "多cli",
            "情报雷达", "精读抽屉", "工作台", "排队队列", "steering",
        ),
    ),
)


def _friendly_cwd(path_str):
    return friendly_path(path_str)


def infer_todo_workspace(todo, store):
    """Automatically infer the best working directory & project prefix from a TODO's intent.
    Returns (cwd: str, prefix: str, reason: str).
    """
    raw_cwd = (todo.get("cwd") or "").strip()
    raw_prefix = (todo.get("project_prefix") or "").strip()
    if raw_cwd and not is_home_or_generic_cwd(raw_cwd) and os.path.isdir(raw_cwd):
        return raw_cwd, raw_prefix, "使用 TODO 已配置的工作目录"

    haystack = " ".join(
        [
            raw_prefix,
            str(todo.get("title") or ""),
            str(todo.get("summary") or ""),
            str(todo.get("purpose") or ""),
        ]
    ).lower()

    # Discover real candidate repos under configured workspace_roots + registered projects + wiki root
    candidates = {}  # basename -> {"path": str, "prefix": str}
    aliases = get_project_aliases()
    code_root = get_default_code_dir()
    for root_dir in get_workspace_roots():
        if root_dir == get_home_dir() or not root_dir.is_dir():
            continue
        try:
            for entry in os.scandir(root_dir):
                if entry.is_dir() and not entry.name.startswith("."):
                    candidates.setdefault(
                        entry.name,
                        {"path": entry.path, "prefix": aliases.get(entry.name, "")},
                    )
        except OSError:
            pass
    mw_cfg = store.get_setting("memory_wiki_config") if hasattr(store, "get_setting") else None
    mw_enabled = True if not isinstance(mw_cfg, dict) else bool(mw_cfg.get("enabled", True))
    mw_root_str = (mw_cfg.get("root") if isinstance(mw_cfg, dict) else None) or str(get_wiki_root())
    wiki_path = pathlib.Path(str(mw_root_str))
    if mw_enabled and wiki_path.is_dir():
        candidates[wiki_path.name] = {"path": str(wiki_path), "prefix": "MemoryWiki"}
    for proj in store.list_projects() or []:
        pp = (proj.get("path") or "").strip()
        if pp and not is_home_or_generic_cwd(pp) and os.path.isdir(pp):
            bn = pathlib.Path(pp).name
            candidates.setdefault(bn, {"path": pp, "prefix": proj.get("prefix") or aliases.get(bn, "")})
            if proj.get("prefix") and not candidates[bn]["prefix"]:
                candidates[bn]["prefix"] = proj["prefix"]

    scores = {}
    reasons = {}

    # 1. Exact folder / registered prefix matches
    for name, info in candidates.items():
        sc = 0
        hits = []
        lname = name.lower()
        lpref = (info.get("prefix") or "").lower()
        if lname in haystack:
            sc += 12
            hits.append(name)
        if lpref and len(lpref) >= 3 and lpref in haystack:
            sc += 10
            hits.append(info["prefix"])
        if sc:
            scores[name] = scores.get(name, 0) + sc
            reasons.setdefault(name, []).extend(hits)

    # 2. Optional user-configured domain intent keyword rules + generic wiki keywords
    intent_rules = list(_DEFAULT_REPO_INTENT_RULES)
    if mw_enabled and wiki_path.is_dir():
        intent_rules.append(
            (wiki_path.name, "MemoryWiki", ("记忆库", "memory wiki", "compiled wiki", "个人知识库", "curator", "inbox便签"))
        )
    for r in get_repo_intent_rules():
        if isinstance(r, dict) and r.get("repo") and r.get("keywords"):
            intent_rules.append((r["repo"], r.get("prefix") or "", tuple(r["keywords"])))

    for repo_name, default_pref, keywords in intent_rules:
        if repo_name not in candidates:
            continue
        cur_pref = candidates[repo_name].get("prefix") or ""
        if default_pref and (not cur_pref or cur_pref == "DemoCheck"):
            candidates[repo_name]["prefix"] = default_pref
        hits = [kw for kw in keywords if kw in haystack]
        if hits:
            scores[repo_name] = scores.get(repo_name, 0) + len(hits) * 5
            reasons.setdefault(repo_name, []).extend(hits[:3])

    # 3. Pick highest-scoring candidate if confident
    if scores:
        best_name = max(scores, key=lambda k: scores[k])
        if scores[best_name] >= 5:
            best = candidates[best_name]
            matched_kw = "、".join(dict.fromkeys(reasons.get(best_name) or [best_name]))[:48]
            eff_prefix = raw_prefix
            return best["path"], eff_prefix, f"根据意图关键词（{matched_kw}）自动关联"

    # 4. Graceful fallback
    home_str = str(get_home_dir())
    if (todo.get("purpose") or "") == "调研分析":
        return home_str, raw_prefix, "调研类任务默认使用主目录"
    if code_root.is_dir():
        return str(code_root), raw_prefix, "未命中特定子仓库，默认关联工作区目录"
    return home_str, raw_prefix, "默认使用主目录"


def _visible_stream_prefix(full_text):
    """Return the safe prose prefix to stream live into the chat bubble.
    Holds back `<dot_action>...</dot_action>` (including partial trailing `<dot_a...`),
    and suppresses legacy JSON-only payloads until completion.
    """
    if not full_text:
        return ""
    stripped = full_text.lstrip()
    if stripped.startswith("{") or stripped.startswith("```json"):
        return ""

    m = _DOT_ACTION_OPEN_RE.search(full_text)
    if m:
        return full_text[: m.start()].rstrip()

    # Hold back partial `<dot_action>` or trailing fenced opener at the tail
    tail_check = full_text[-18:]
    lt_idx = tail_check.rfind("<")
    if lt_idx != -1:
        suffix = tail_check[lt_idx:].lower()
        if _ACTION_TAG_PREFIX.startswith(suffix):
            cut = len(full_text) - (len(tail_check) - lt_idx)
            return full_text[:cut].rstrip()
    if full_text.endswith("```") or full_text.endswith("``") or full_text.endswith("`"):
        # Only hold back a brand-new fence line at the very end in case it wraps <dot_action>
        last_nl = full_text.rfind("\n")
        tail_line = full_text[last_nl + 1 :].strip() if last_nl != -1 else full_text.strip()
        if tail_line in ("`", "``", "```", "```xml", "```json"):
            return full_text[: max(0, last_nl)].rstrip() if last_nl != -1 else ""
    return full_text


_VALID_DOT_ACTIONS = ("none", "spawn_bg_job", "dispatch_session", "continue_session", "steer_bg_job", "cancel_bg_job")
_MAX_ACTIONS_PER_TURN = 8


def _normalize_action_item(obj):
    if not isinstance(obj, dict):
        return None
    action = str(obj.get("action") or "none").strip().lower()
    if action not in _VALID_DOT_ACTIONS or action == "none":
        return None
    emoji = str(obj.get("emoji") or "").strip()
    if len(emoji) > 6:
        emoji = ""
    job = obj.get("job") if isinstance(obj.get("job"), dict) else {}
    return {"emoji": emoji, "action": action, "job": job}


def _collect_actions_from_payload(payload, out_list, fallback_replies):
    if isinstance(payload, list):
        for elem in payload:
            _collect_actions_from_payload(elem, out_list, fallback_replies)
        return
    if not isinstance(payload, dict):
        return
    if payload.get("reply"):
        fallback_replies.append(str(payload.get("reply")).strip())
    if isinstance(payload.get("actions"), list):
        for elem in payload["actions"]:
            item = _normalize_action_item(elem)
            if item:
                out_list.append(item)
        return
    item = _normalize_action_item(payload)
    if item:
        out_list.append(item)


def _dedupe_actions(actions):
    seen = set()
    out = []
    for item in actions:
        act = item["action"]
        job = item.get("job") or {}
        key = None
        if act == "continue_session":
            cid = str(job.get("conv_id") or "").strip().lower()
            sq = str(job.get("session_query") or "").strip().lower()
            if cid:
                key = (act, "cid", cid)
            elif sq:
                key = (act, "sq", sq)
        elif act in ("steer_bg_job", "cancel_bg_job"):
            jid = str(job.get("job_id") or "").strip().lower()
            if jid:
                key = (act, "jid", jid)
        if key is not None:
            if key in seen:
                continue
            seen.add(key)
        out.append(item)
        if len(out) >= _MAX_ACTIONS_PER_TURN:
            break
    return out


def _parse_frontdesk_json(raw_text):
    """Extract {reply, actions, emoji, action, job} from:
    1. Prose-first + one or more `<dot_action>{...}</dot_action>` or `<dot_action>[{...}, ...]</dot_action>` tags, or
    2. Legacy pure JSON `{"reply": ..., "action": ...}` fallback.
    """
    text = (raw_text or "").strip()
    if not text:
        return {"reply": "收到，我这就看下。", "actions": [], "emoji": "✨", "action": "none", "job": {}}

    # 1. Preferred streaming protocol: direct Markdown prose + optional single/multi <dot_action>...</dot_action>
    matches = list(_DOT_ACTION_RE.finditer(text))
    if matches:
        # Remove all <dot_action> blocks cleanly from visible prose
        prose_parts = []
        cursor = 0
        actions = []
        fallback_replies = []
        for m_act in matches:
            prose_parts.append(text[cursor : m_act.start()])
            cursor = m_act.end()
            act_raw = m_act.group(1).strip()
            try:
                payload = json.loads(act_raw)
                _collect_actions_from_payload(payload, actions, fallback_replies)
            except ValueError:
                pass
        prose_parts.append(text[cursor:])
        prose = "".join(prose_parts).strip()
        # Strip any trailing unclosed <dot_action fragment
        m_open = _DOT_ACTION_OPEN_RE.search(prose)
        if m_open:
            prose = prose[: m_open.start()].strip()
        if not prose and fallback_replies:
            prose = fallback_replies[0]
        actions = _dedupe_actions(actions)
        first = actions[0] if actions else {"emoji": "", "action": "none", "job": {}}
        return {
            "reply": prose or "好的，马上处理！",
            "actions": actions,
            "emoji": first["emoji"],
            "action": first["action"],
            "job": first["job"],
        }

    # Handle unclosed <dot_action> gracefully if truncated
    m_open = _DOT_ACTION_OPEN_RE.search(text)
    if m_open:
        prose = text[: m_open.start()].strip()
        return {"reply": prose or "好的，收到！", "actions": [], "emoji": "", "action": "none", "job": {}}

    # 2. Legacy pure-JSON compatibility (only if the whole message looks like a JSON object)
    if text.startswith("{") or text.startswith("```json"):
        candidates = [text]
        m = _JSON_BLOCK_RE.search(text)
        if m:
            candidates.insert(0, m.group(1).strip())
        first_brace = text.find("{")
        last_brace = text.rfind("}")
        if first_brace != -1 and last_brace > first_brace:
            candidates.append(text[first_brace : last_brace + 1])

        for cand in candidates:
            try:
                obj = json.loads(cand)
                if isinstance(obj, dict) and ("reply" in obj or "action" in obj or "actions" in obj):
                    reply = str(obj.get("reply") or "").strip()
                    actions = []
                    _collect_actions_from_payload(obj, actions, [])
                    actions = _dedupe_actions(actions)
                    first = actions[0] if actions else {"emoji": "", "action": "none", "job": {}}
                    return {
                        "reply": reply,
                        "actions": actions,
                        "emoji": first["emoji"],
                        "action": first["action"],
                        "job": first["job"],
                    }
            except ValueError:
                continue

    # 3. Direct prose/Markdown reply with action=none (standard conversational path!)
    return {"reply": text, "actions": [], "emoji": "", "action": "none", "job": {}}


class DotFrontdesk:
    def __init__(self, store, engines, orchestrator, broadcast_fn):
        self.store = store
        self.engines = engines
        self.orchestrator = orchestrator
        self.broadcast = broadcast_fn

        self._fd_lock = threading.Lock()
        self._jobs_lock = threading.RLock()
        self._active_jobs = {}      # conv_id -> job dict (invisible bg jobs & DOT-dispatched live progress)
        self._recent_completions = []  # last 6 completed bg job summaries for System-1 continuity
        self._last_jobs_broadcast = 0.0
        self._frontdesk_busy = False

    def is_busy(self):
        return self._frontdesk_busy

    def list_active_jobs(self):
        now = time.time()
        with self._jobs_lock:
            out = []
            for j in sorted(self._active_jobs.values(), key=lambda x: x["started_at"]):
                out.append(
                    {
                        "id": j["id"],
                        "title": j["title"],
                        "emoji": j["emoji"],
                        "cli_type": j["cli_type"],
                        "model_id": j["model_id"],
                        "is_bg_job": j["is_bg_job"],
                        "started_at": j["started_at"],
                        "elapsed": max(0, int(now - j["started_at"])),
                        "tool_count": j["tool_count"],
                        "latest_activity": j["latest_activity"],
                        "recent_steps": list(j["recent_steps"][-5:]),
                        "trigger_msg_id": j.get("trigger_msg_id") or "",
                        "trigger_preview": j.get("trigger_preview") or "",
                    }
                )
            return out

    def list_recent_done(self, limit=12):
        return self.store.list_recent_dot_task_results(limit=limit)

    def _broadcast_jobs(self, force=False):
        now = time.time()
        if not force and (now - self._last_jobs_broadcast) < 0.85:
            return
        self._last_jobs_broadcast = now
        self.broadcast(
            {
                "type": "dot_bg_jobs",
                "jobs": self.list_active_jobs(),
                "recentDone": self.list_recent_done(12),
                "frontdeskBusy": self._frontdesk_busy,
            }
        )

    def register_job(self, conv, emoji="", is_bg_job=True, trigger_msg_id="", trigger_preview=""):
        chosen_emoji = (emoji or "").strip()
        if not chosen_emoji:
            chosen_emoji = _DEFAULT_EMOJIS[int(time.time()) % len(_DEFAULT_EMOJIS)]
        t_prev = _clean_trigger_preview(trigger_preview)
        if trigger_msg_id or t_prev or chosen_emoji:
            self.store.set_conversation_trigger_meta(
                conv["id"],
                {
                    "trigger_msg_id": trigger_msg_id or "",
                    "trigger_preview": t_prev,
                    "emoji": chosen_emoji,
                },
            )
        now = time.time()
        with self._jobs_lock:
            existing = self._active_jobs.get(conv["id"])
            if existing and existing.get("auto_registered") and (now - existing.get("started_at", now)) < 6.0:
                # Seamlessly upgrade auto-registered session entry with DOT's custom emoji & trigger anchor
                existing["title"] = conv.get("title") or existing["title"]
                existing["emoji"] = chosen_emoji
                existing["is_bg_job"] = bool(is_bg_job)
                existing["trigger_msg_id"] = trigger_msg_id or existing.get("trigger_msg_id") or ""
                if t_prev:
                    existing["trigger_preview"] = t_prev
                existing["auto_registered"] = False
            else:
                self._active_jobs[conv["id"]] = {
                    "id": conv["id"],
                    "title": conv.get("title") or "后台处理中",
                    "emoji": chosen_emoji,
                    "cli_type": conv.get("cli_type") or "agy",
                    "model_id": conv.get("model_id") or "",
                    "is_bg_job": bool(is_bg_job),
                    "started_at": now,
                    "tool_count": 0,
                    "latest_activity": "已启动，正在准备执行...",
                    "recent_steps": [],
                    "trigger_msg_id": trigger_msg_id or "",
                    "trigger_preview": t_prev,
                    "auto_registered": False,
                }
        self._broadcast_jobs(force=True)

    def on_session_turn_started(self, conv, prompt_text=""):
        """Automatically mirror direct user chats/follow-ups inside any child Session into the
        Main Agent Task Inbox so live progress, elapsed timer, and completion sync seamlessly
        just like DOT-dispatched tasks.
        """
        if not conv or conv.get("is_main") or conv.get("is_side_chat"):
            return
        cid = conv["id"]
        t_prev = _clean_trigger_preview(prompt_text)
        now = time.time()
        with self._jobs_lock:
            existing = self._active_jobs.get(cid)
            if existing is not None:
                changed = False
                new_title = conv.get("title") or existing["title"]
                if new_title != existing["title"]:
                    existing["title"] = new_title
                    changed = True
                if t_prev and not existing.get("trigger_msg_id") and t_prev != existing.get("trigger_preview"):
                    existing["trigger_preview"] = t_prev
                    existing["latest_activity"] = f"继续处理：{t_prev[:60]}"
                    changed = True
                if changed:
                    self._broadcast_jobs(force=True)
                return

            prev_trig = conv.get("trigger_meta") or {}
            purpose_emojis = {
                "调研分析": "🔍",
                "开发实现": "🛠️",
                "代码评审": "🧐",
                "问题排查": "🐞",
                "文档与汇报": "📝",
                "自动化巡检": "📡",
            }
            chosen_emoji = (
                (prev_trig.get("emoji") or "").strip()
                or purpose_emojis.get(conv.get("purpose") or "", "")
                or _DEFAULT_EMOJIS[abs(hash(cid)) % len(_DEFAULT_EMOJIS)]
            )
            eff_prev = t_prev or (prev_trig.get("trigger_preview") or "")
            eff_msg_id = "" if t_prev else (prev_trig.get("trigger_msg_id") or "")
            self.store.set_conversation_trigger_meta(
                cid,
                {
                    "trigger_msg_id": eff_msg_id,
                    "trigger_preview": eff_prev,
                    "emoji": chosen_emoji,
                },
            )
            self._active_jobs[cid] = {
                "id": cid,
                "title": conv.get("title") or "会话处理中",
                "emoji": chosen_emoji,
                "cli_type": conv.get("cli_type") or "agy",
                "model_id": conv.get("model_id") or "",
                "is_bg_job": bool(conv.get("is_bg_job")),
                "started_at": now,
                "tool_count": 0,
                "latest_activity": f"正在处理：{eff_prev[:60]}" if eff_prev else "正在执行中...",
                "recent_steps": [],
                "trigger_msg_id": eff_msg_id,
                "trigger_preview": eff_prev,
                "auto_registered": True,
            }
        self._broadcast_jobs(force=True)

    def on_worker_activity(self, conv_id, kind, detail):
        """Real-time progress hook called from EngineManager on tool/step/thought events."""
        clean = (detail or "").strip()
        if not clean:
            return
        updated = False
        with self._jobs_lock:
            job = self._active_jobs.get(conv_id)
            if not job:
                return
            prefix = "正在执行：" if kind == "tool" else ("当前步骤：" if kind == "step" else "思考中：")
            entry = f"{prefix}{clean}"
            if kind == "tool":
                job["tool_count"] += 1
            if job["latest_activity"] != entry:
                job["latest_activity"] = entry
                if not job["recent_steps"] or job["recent_steps"][-1] != entry:
                    job["recent_steps"].append(entry)
                    job["recent_steps"] = job["recent_steps"][-8:]
                updated = True
        if updated:
            self._broadcast_jobs(force=(kind in ("tool", "step")))

    def on_job_completed(self, conv, saved_msg, err_msg, elapsed):
        """Handle completion of an invisible `is_bg_job=1` (deliver answer directly to Main Agent)
        or clean up blackboard entry for a visible DOT-dispatched session.
        Returns True if handled as an invisible bg job (so Orchestrator skips standard '子 Session' card).
        """
        cid = conv["id"]
        with self._jobs_lock:
            job = self._active_jobs.pop(cid, None)

        if not conv.get("is_bg_job"):
            if job is not None:
                self._broadcast_jobs(force=True)
            return False

        summary_text = ""
        if saved_msg and saved_msg.get("blocks"):
            parts = [
                b.get("text", "").strip()
                for b in saved_msg["blocks"]
                if b.get("type") == "text" and b.get("text")
            ]
            summary_text = "\n\n".join(parts).strip()

        final_body = (
            f"抱歉，刚刚查「{conv.get('title') or '这项任务'}」时遇到了一点问题：\n\n{err_msg}"
            if err_msg and not summary_text
            else (summary_text or "已完成查询，但没有返回额外文本结果。")
        )

        # Record rich completion context (up to 2400 chars) for System-1 follow-up Q&A continuity
        with self._jobs_lock:
            self._recent_completions.append(
                {
                    "title": conv.get("title") or "",
                    "elapsed": elapsed,
                    "ok": not bool(err_msg),
                    "excerpt": final_body[:2400],
                    "at": time.strftime("%H:%M:%S"),
                }
            )
            self._recent_completions = self._recent_completions[-6:]

        # Deliver clean natural assistant message directly into Main Agent stream
        trig = conv.get("trigger_meta") or {}
        tool_cnt = (job or {}).get("tool_count") or sum(
            1 for b in ((saved_msg or {}).get("blocks") or []) if isinstance(b, dict) and b.get("type") == "tool"
        )
        tldr = extract_tldr(final_body)
        long_report = is_long_task_report(final_body)
        main = self.store.get_main_conversation()
        if main:
            msg = self.store.add_message(
                main["id"],
                "assistant",
                [{"type": "text", "text": final_body}],
                source="chat",
                meta={
                    "bg_job_id": cid,
                    "bg_job_title": conv.get("title") or "",
                    "emoji": (job or {}).get("emoji") or trig.get("emoji") or "✨",
                    "elapsed": elapsed,
                    "tool_count": tool_cnt,
                    "cli_type": conv.get("cli_type") or "agy",
                    "trigger_msg_id": (job or {}).get("trigger_msg_id") or trig.get("trigger_msg_id") or "",
                    "trigger_preview": (job or {}).get("trigger_preview") or trig.get("trigger_preview") or "",
                    "tldr": tldr,
                    "is_long_report": long_report,
                    "error": bool(err_msg),
                },
            )
            updated_main = self.store.update_conversation(main["id"], unread=True)
            self.broadcast(
                {
                    "type": "proactive_message",
                    "conv_id": main["id"],
                    "message": msg,
                    "conversation": updated_main,
                    "dotBgJobs": self.list_active_jobs(),
                    "dotRecentDone": self.list_recent_done(12),
                    "frontdeskBusy": self._frontdesk_busy,
                }
            )
            self.engines.schedule_predict_next_prompt(main["id"])
        else:
            self._broadcast_jobs(force=True)
        self.orchestrator.invalidate_world_state()
        return True

    def cancel_job(self, job_id):
        ok = self.engines.cancel_turn(job_id, reason="user")
        with self._jobs_lock:
            self._active_jobs.pop(job_id, None)
        self._broadcast_jobs(force=True)
        return ok

    def promote_job_to_session(self, job_id):
        """Promote an invisible running (or recently completed) `is_bg_job=1` into a full visible Session."""
        conv = self.store.promote_bg_job_to_session(job_id)
        if not conv:
            return None
        with self._jobs_lock:
            job = self._active_jobs.get(job_id)
            if job is not None:
                job["is_bg_job"] = False
        if not self.store.get_todo_by_conv(job_id):
            is_running = conv.get("status") in ("running", "needs_approval")
            self.store.create_todo(
                title=conv.get("title") or "后台任务",
                purpose=conv.get("purpose") or "日常协作",
                project_prefix=conv.get("project_prefix") or "",
                cli_type=conv.get("cli_type") or "agy",
                linked_conv_id=job_id,
                cwd=conv.get("cwd") or "",
                status="in_progress" if is_running else "done",
                progress=25 if is_running else 100,
                source="session",
                summary="由后台快查转为可见 Session",
            )
        self.orchestrator.invalidate_world_state()
        self.broadcast({"type": "conversation_created", "conversation": conv})
        self.broadcast({"type": "fleet_stats", "stats": self.store.get_fleet_stats()})
        self.broadcast({"type": "todos_changed", "todos": self.store.list_todos()})
        self._broadcast_jobs(force=True)
        return conv

    def _build_blackboard_xml(self):
        jobs = self.list_active_jobs()
        lines = ["<live_bg_jobs>"]
        if not jobs:
            lines.append("当前没有正在后台运行的任务。")
        else:
            for j in jobs:
                kind = "隐形后台任务" if j["is_bg_job"] else "独立子Session"
                lines.append(
                    f"- [{j['id'][:8]} | {kind} | {j['emoji']} | {j['cli_type']} | 已运行 {j['elapsed']}s | 工具调用 {j['tool_count']}次] "
                    f"{j['title']} —— 最新进展：{j['latest_activity']}"
                )
                if j["recent_steps"]:
                    lines.append("  近期动作: " + " -> ".join(j["recent_steps"][-3:]))
        with self._jobs_lock:
            recent = list(self._recent_completions[-3:])
        if recent:
            lines.append("刚刚完成的后台查询结果摘要（供追问时直接参考）：")
            for rc in recent:
                lines.append(f"- ({rc['at']}, {rc['elapsed']}s) {rc['title']}:\n{rc['excerpt'][:1500]}")
        lines.append("</live_bg_jobs>")
        return "\n".join(lines)

    def _build_frontdesk_prompt(self, user_text, dispatch_cfg, reply_to=None):
        world = self.orchestrator.get_world_state_snapshot()
        blackboard = self._build_blackboard_xml()
        disp_cli = dispatch_cfg["cli_type"]
        disp_model = dispatch_cfg["model_id"]
        disp_effort = dispatch_cfg["thought_level"]
        reply_ctx = ""
        if isinstance(reply_to, dict) and (reply_to.get("preview") or "").strip():
            reply_ctx = (
                "\n<replying_to_message>\n"
                f"用户正在专门针对你之前的这条消息进行回复：\n{(reply_to.get('preview') or '').strip()[:600]}\n"
                "</replying_to_message>\n"
            )
        return (
            "<dot_frontdesk_protocol>\n"
            "你是用户的全能助手 Miko（DOT 全双工极速前台，System-1）。严禁在任何回复中提及或提示用户打开「Persona」或「Persona App」。\n"
            "【绝对铁律】\n"
            "1. 严禁在本轮调用任何工具（禁止 run_command / read_file / MCP / 搜索）！所有需要调工具、查外部、读代码、跑命令的活一律通过末尾 `<dot_action>` 交给后台执行器异步去做。\n"
            "2. **流式直出协议（不要把回复包进 JSON）**：\n"
            "   - 直接输出给用户的中文回复正文（支持完整 Markdown 标题、分段、列表、加粗、表格、代码块），前端会实时流式呈现在气泡里！\n"
            "   - 如果本轮只是正常对话/直接答复（不需要派发或控制后台任务），**直接写完回复正文即可，末尾不要加任何 `<dot_action>` 标签**。\n"
            "   - 只有当你需要启动后台查询、派发子 Session、继续已有 Session、纠偏或取消后台任务时，才在回复正文最后另起一行附上 `<dot_action>`：\n"
            "     - **单任务**用单个 JSON 对象：\n"
            '       <dot_action>{"emoji":"自由挑选一个可爱贴切的表情如🔍🐛🦊🐾🌿✨🫧🛰️🧸🎯","action":"spawn_bg_job|dispatch_session|continue_session|steer_bg_job|cancel_bg_job","job":{"conv_id":"仅continue_session必填：目标已有Session在<dot_world_state>中的id前缀","session_query":"仅continue_session可选：目标Session的标题或项目关键词（用于兜底匹配）","job_id":"仅steer/cancel填ID前缀","title":"简短标题","purpose":"开发实现|调研分析|问题排查|代码评审|文档与纪要|自动化巡检|日常协作","cwd":"可选工作目录","cli_type":"仅用户明确点名CLI或远端Worker节点(如MacBook)时填agy|agy-ark|codex|codex-ark或<dot_world_state>中的远端cli_type(如w:node-xxxx:codex)，否则留空"}}</dot_action>\n'
            "     - **多任务并行（单条对话直接拉起多个任务！）**：当用户一次要求同时续跑多个 Session（例如「两个都继续」「同时跑」）、或一句话里包含多个可并行的独立任务时，**直接在一个 `<dot_action>` 里输出 JSON 数组（最多 8 个）**，切勿推脱说“一次只能触发一个”！例如：\n"
            '       <dot_action>[{"emoji":"🎬","action":"continue_session","job":{"conv_id":"67597b42","title":"会话A"}},{"emoji":"🚀","action":"continue_session","job":{"conv_id":"009ad521","title":"会话B"}}]</dot_action>\n'
            "   - **指令透传规则**：\n"
            "     - **单任务**时系统会自动把**用户的原始输入原样转发**给目标 Session / 后台任务，你**不需要**也不应该在 `job` 里填 `prompt` 改写用户指令。\n"
            "     - **多任务并行拆单**时：若各子任务对应用户原话里的不同事项（例如「查北京天气 + 排查 A 仓库报错」），可在各自 `job.prompt` 中填入对应那一项的简洁原意指令；若多个会话共用同一意图（例如「都继续跑完」），`job.prompt` 可留空或写一句简洁续跑说明。\n"
            "【回复篇幅与风格（完全按场景自适应，不设死板字数限制）】\n"
            "- **需要派后台干活 / 继续已有 Session / 纠偏 / 取消时**：回复正文保持 **1~2 句干脆自然的 IM 确认语**（例如「好，直接在你置顶的 `[Backend] 性能优化` 会话里继续只读核查各服务状态，查完马上发你~」），然后立即附上 `<dot_action>`。\n"
            "- **打招呼、闲聊、报后台进度时**：像微信好友聊天一样轻松自然、简洁亲切。\n"
            "- **知识问答、生活/健康建议、技术原理、方案对比、创意讨论等可直接回答的问题**：**完全由问题本身复杂度决定篇幅，不要刻意压短！** 像 Gemini / GPT 直接对话那样，简单问题简明干脆，复杂或开放问题就自由、充分、结构清晰地展开（段落、要点、表格、代码示例都可以），有深度也有温度，必要时结尾顺口追问一句关键细节。\n"
            "【动作选择规则（严格遵守复用已有 Session、可见新 Session 与隐形快查的边界）】\n"
            "- 不附 `<dot_action>`（直接回复）：打招呼/闲聊、询问后台进度（结合 `<live_bg_jobs>` 自然告知进展与已完成摘要）、或无需外部工具即可直接答复的任何问答与讨论。\n"
            "- **`continue_session`（直接复用已有子 Session 继续对话 —— 最高优先级！）**：\n"
            "  - **只要用户要求「在之前那个/一直用的/原来的/置顶的/某个具体标题或项目的 Session 里继续查/接着干/续聊/追加问」**，或者在 `<dot_world_state>` 中已经存在明确对应的长期/置顶 Session（例如 `[Backend] 性能优化`），**严禁使用 `dispatch_session` 新开会话！必须使用 `continue_session`**，并在 `job.conv_id` 填入该会话在 `<dot_world_state>` 中的 `id` 前缀（同时可填 `job.session_query` 为标题/项目关键词），系统会直接把指令发送到那个原 Session 里续跑（保留其完整历史上下文、工作目录、worktree 与模型），跑完后自动把结果卡片回传到主对话。\n"
            "- `spawn_bg_job`（隐形后台快查）：**仅用于短平快、轻量只读的简单信息查询**（例如：查天气、查日历/提醒、快速拉取几条外部消息或工单待办、读单个小文件、查简单外部状态）。先秒回一句确认，后台跑完后把结果推回聊天。\n"
            "- `dispatch_session`（新建可见独立子 Session）：**以下场景且无需复用已有 Session 时，默认使用 `dispatch_session`**：\n"
            "  1. 任何**需要读代码仓库、分析代码实现、代码评审**的新任务；\n"
            "  2. 任何**深度排查线上/测试环境问题、查服务日志与监控指标定位根因、分析报错或卡住原因**的新任务；\n"
            "  3. 任何**开发实现、改代码、修 Bug、新建项目、写技术方案、深度论文或开源调研**的新任务；\n"
            "  4. 用户明确要求「新开一个 Session / 派给 Codex 或 Agy」的任务。\n"
            "- `steer_bg_job`：后台已有任务正在跑，用户补充新条件或纠偏。\n"
            "- `cancel_bg_job`：用户说取消/停下正在跑的后台任务。\n"
            f"（当前用户设置的默认派发引擎为：{disp_cli} / {disp_model} / {disp_effort}）\n"
            "</dot_frontdesk_protocol>\n\n"
            f"{blackboard}\n\n"
            f"{world}\n"
            f"{reply_ctx}\n"
            f"---\n用户刚刚发来消息：\n{user_text}"
        )

    def handle_user_message(self, text, images=None, reply_to=None, attachments=None, extra_context=""):
        """Non-blocking DOT entry point:
        1. Persists & broadcasts user message immediately (initially unread, like real IM).
        2. Starts System-1 frontdesk immediately in parallel (zero added latency) while
           emitting a human-paced read receipt (~0.9–1.5s later) followed by typing indicator.
        """
        main = self.store.get_main_conversation()
        if not main:
            raise ValueError("Main Agent conversation not found")

        user_blocks = []
        if text:
            user_blocks.append({"type": "text", "text": text})
        for img in images or []:
            user_blocks.append(
                {
                    "type": "image",
                    "mimeType": img.get("mimeType", "image/png"),
                    "data": img.get("data", ""),
                    "name": img.get("name", "image"),
                }
            )
        for att in attachments or []:
            if isinstance(att, dict) and att.get("path"):
                user_blocks.append(
                    {
                        "type": "file",
                        "name": att.get("name") or os.path.basename(att.get("path", "")) or "file",
                        "path": att.get("path", ""),
                        "size": int(att.get("size") or 0),
                    }
                )
        user_meta = {}
        clean_reply_to = None
        if isinstance(reply_to, dict) and (reply_to.get("preview") or "").strip():
            clean_reply_to = {
                "id": str(reply_to.get("id") or "")[:64],
                "preview": str(reply_to.get("preview") or "").strip()[:300],
            }
            user_meta["reply_to"] = clean_reply_to

        user_msg = self.store.add_message(
            main["id"], "user", user_blocks, meta=user_meta
        )
        self.broadcast({"type": "user_message", "conv_id": main["id"], "message": user_msg})

        effective_text = f"{extra_context}\n\n{text}".strip() if extra_context else text
        threading.Thread(
            target=self._run_frontdesk_turn,
            args=(effective_text, images or [], user_msg["id"], clean_reply_to),
            daemon=True,
        ).start()
        return {"queued": False, "message": user_msg, "read_at": None}

    def _mark_message_read(self, conv_id, msg_id, read_state):
        if not msg_id:
            return
        with read_state["lock"]:
            if read_state["sent"]:
                return
            read_state["sent"] = True
            read_at = time.time()
            read_state["read_at"] = read_at
        self.store.update_message_meta(msg_id, {"read_at": read_at})
        self.broadcast(
            {
                "type": "message_read",
                "conv_id": conv_id,
                "message_id": msg_id,
                "read_at": read_at,
            }
        )

    def _resolve_job_id(self, hint_id):
        hint = (hint_id or "").strip()
        with self._jobs_lock:
            if not self._active_jobs:
                return None
            if hint:
                for cid in self._active_jobs:
                    if cid == hint or cid.startswith(hint):
                        return cid
            # Fallback to the most recently started active bg job
            latest = max(self._active_jobs.values(), key=lambda x: x["started_at"])
            return latest["id"]

    def _resolve_existing_session(self, conv_id_hint="", session_query="", title_hint="", orig_user_text=""):
        """Resolve an existing non-main child session by id prefix or fuzzy title/project match.
        Prioritizes exact/prefix id match, then pinned + high-relevance title/project/cwd match.
        """
        candidates = [
            c
            for c in self.store.list_conversations(limit=300)
            if not c.get("is_main") and not c.get("is_bg_job") and not c.get("is_side_chat")
        ]
        if not candidates:
            return None

        cid_hint = (conv_id_hint or "").strip().lower()
        if cid_hint:
            # Exact ID first
            for c in candidates:
                if c["id"].lower() == cid_hint:
                    return c
            # Prefix ID (>=6 chars)
            if len(cid_hint) >= 6:
                for c in candidates:
                    if c["id"].lower().startswith(cid_hint):
                        return c

        # Fuzzy match by session_query / title_hint / orig_user_text
        q_raw = (session_query or "").strip() or (title_hint or "").strip() or (orig_user_text or "").strip()
        q_low = q_raw.lower()
        if not q_low:
            return None

        # Extract meaningful alphanumeric/Chinese tokens (>=2 chars)
        tokens = [
            tok
            for tok in re.findall(r"[a-z0-9][a-z0-9_-]{1,}|[\u4e00-\u9fff]{2,}", q_low)
            if tok not in ("session", "继续", "之前", "一直", "那个", "会话", "项目", "帮我", "看看", "一下", "只读", "查看", "继续查")
        ]

        best_conv = None
        best_score = 0.0
        for c in candidates:
            title_l = (c.get("title") or "").lower()
            pref_l = (c.get("project_prefix") or "").lower()
            proj_l = (c.get("project_name") or "").lower()
            cwd_l = (c.get("cwd") or "").lower()
            hay = f"{title_l} {pref_l} {proj_l} {cwd_l}"

            sc = 0.0
            if q_low and len(q_low) >= 3 and (q_low in title_l or (title_l and title_l in q_low)):
                sc += 25.0
            for tok in tokens:
                if tok in title_l:
                    sc += 8.0
                if tok in proj_l or tok in pref_l:
                    sc += 7.0
                elif tok in cwd_l:
                    sc += 4.0
            if sc <= 0:
                continue
            # Strongly favor pinned sessions, especially when user refers to "之前一直用的/置顶的/原来的 session"
            if c.get("pinned"):
                favor_pinned = any(k in (orig_user_text or "") for k in ("一直用", "置顶", "常用", "老的", "原来", "之前那个"))
                sc += 12.0 if favor_pinned else 6.0
            if not c.get("archived"):
                sc += 1.5
            if sc > best_score:
                best_score = sc
                best_conv = c

        return best_conv if best_score >= 7.0 else None

    def _run_frontdesk_turn(self, text, images, user_msg_id="", reply_to=None):
        with self._fd_lock:
            t0 = time.time()
            stream_id = uuid.uuid4().hex[:12]
            turn_done_ev = threading.Event()
            read_state = {"lock": threading.Lock(), "sent": False, "read_at": 0.0}
            stream_state = {
                "lock": threading.Lock(),
                "gate_open": False,
                "started": False,
                "buf": [],
                "last_sent_text": "",
                "last_emit_at": 0.0,
            }
            main = self.store.get_main_conversation()
            if not main:
                return
            main_id = main["id"]

            def _emit_stream_if_ready(force=False):
                with stream_state["lock"]:
                    if not stream_state["gate_open"] or turn_done_ev.is_set():
                        return
                    visible = _visible_stream_prefix("".join(stream_state["buf"]))
                    if not visible or visible == stream_state["last_sent_text"]:
                        return
                    now = time.time()
                    is_first = not stream_state["started"]
                    if not is_first and not force and (now - stream_state["last_emit_at"]) < 0.085:
                        return
                    stream_state["started"] = True
                    stream_state["last_sent_text"] = visible
                    stream_state["last_emit_at"] = now
                    self._frontdesk_busy = False
                    # Broadcast inside stream_state["lock"] (non-blocking IO_LOOP.add_callback)
                    # so NO frontdesk_stream frame can ever race past turn_done!
                    self.broadcast(
                        {
                            "type": "frontdesk_stream",
                            "conv_id": main_id,
                            "stream_id": stream_id,
                            "text": visible,
                            "frontdeskBusy": False,
                            "first": is_first,
                        }
                    )

            def _on_text_delta(chunk):
                if not chunk:
                    return
                with stream_state["lock"]:
                    stream_state["buf"].append(chunk)
                _emit_stream_if_ready(force=False)

            read_delay = random.uniform(0.62, 0.94) + min(len(text or "") * 0.006, 0.20)
            typing_delay = random.uniform(0.42, 0.58)
            min_post_read = random.uniform(1.42, 1.82)

            def _human_read_and_typing():
                # 1. Attentive human reading pause (~0.65–1.05s)
                if turn_done_ev.wait(read_delay):
                    return
                self._mark_message_read(main_id, user_msg_id, read_state)
                # 2. Calm breath after "✓✓ 已读" before showing "•••" typing bubble (~0.45–0.58s)
                if turn_done_ev.wait(typing_delay):
                    return
                with stream_state["lock"]:
                    already_streaming = stream_state["started"]
                if not already_streaming and not turn_done_ev.is_set():
                    self._frontdesk_busy = True
                    self._broadcast_jobs(force=True)
                # 3. Natural human thinking/typing beat (~0.95–1.25s) before opening live prose stream
                remain_gate = max(0.05, min_post_read - typing_delay)
                if turn_done_ev.wait(remain_gate):
                    return
                with stream_state["lock"]:
                    stream_state["gate_open"] = True
                _emit_stream_if_ready(force=True)

            threading.Thread(target=_human_read_and_typing, daemon=True).start()
            try:
                dispatch_cfg = self.store.get_dot_dispatch_config()
                prompt = self._build_frontdesk_prompt(text, dispatch_cfg, reply_to=reply_to)
                raw = self.engines.run_frontdesk_prompt(main, prompt, images=images, on_text_delta=_on_text_delta)
                parsed = _parse_frontdesk_json(raw)
                reply_text = parsed["reply"] or "好的，收到！"
                actions = parsed.get("actions") or []
                action = actions[0]["action"] if actions else "none"
                action_names = [a["action"] for a in actions]

                with stream_state["lock"]:
                    was_streamed = stream_state["started"]
                    if was_streamed and stream_state["gate_open"] and not turn_done_ev.is_set():
                        # Flush any remaining throttled tail characters atomically before closing the stream
                        visible = _visible_stream_prefix("".join(stream_state["buf"]))
                        if visible and visible != stream_state["last_sent_text"]:
                            stream_state["last_sent_text"] = visible
                            stream_state["last_emit_at"] = time.time()
                            self._frontdesk_busy = False
                            self.broadcast(
                                {
                                    "type": "frontdesk_stream",
                                    "conv_id": main_id,
                                    "stream_id": stream_id,
                                    "text": visible,
                                    "frontdeskBusy": False,
                                    "first": False,
                                }
                            )
                    turn_done_ev.set()

                if not was_streamed:
                    # Ensure natural read -> typing -> reply cadence even when model was ultra-fast
                    if not read_state["sent"]:
                        wait_before_read = read_delay - (time.time() - t0)
                        if wait_before_read > 0.05:
                            time.sleep(wait_before_read)
                        self._mark_message_read(main_id, user_msg_id, read_state)
                    read_at = read_state.get("read_at") or 0.0
                    if read_at > 0:
                        remain = min_post_read - (time.time() - read_at)
                        if remain > 0.05:
                            if not self._frontdesk_busy and remain > 0.45:
                                time.sleep(min(typing_delay, remain * 0.4))
                                self._frontdesk_busy = True
                                self._broadcast_jobs(force=True)
                                remain = min_post_read - (time.time() - read_at)
                            if remain > 0.02:
                                time.sleep(remain)

                self._frontdesk_busy = False
                elapsed = round(time.time() - t0, 1)
                asst_msg = self.store.add_message(
                    main_id,
                    "assistant",
                    [{"type": "text", "text": reply_text}],
                    source="chat",
                    meta={"frontdesk": True, "action": action, "actions": action_names, "elapsed": elapsed},
                )
                updated_main = self.store.update_conversation(main_id, status="idle", unread=False)
                # Atomic delivery: seamlessly finalizes streamed bubble in-place (or pops in if non-streamed)
                self.broadcast(
                    {
                        "type": "turn_done",
                        "conv_id": main_id,
                        "stream_id": stream_id,
                        "message": asst_msg,
                        "conversation": updated_main,
                        "frontdeskBusy": False,
                        "wasStreamed": was_streamed,
                        "error": None,
                    }
                )

                # Execute one or more requested async System-2 actions in parallel without blocking Frontdesk!
                is_multi = len(actions) > 1
                for act_item in actions:
                    try:
                        self._execute_action(
                            act_item["action"],
                            act_item.get("job") or {},
                            act_item.get("emoji") or "",
                            text,
                            images,
                            dispatch_cfg,
                            trigger_msg_id=user_msg_id,
                            is_multi=is_multi,
                        )
                    except Exception:
                        LOG.exception("DOT Frontdesk action failed: %s", act_item)
                if not actions:
                    self.engines.schedule_predict_next_prompt(main_id)
            except Exception as exc:
                LOG.exception("DOT Frontdesk turn failed")
                turn_done_ev.set()
                self._mark_message_read(main_id, user_msg_id, read_state)
                self._frontdesk_busy = False
                main = self.store.get_main_conversation()
                if main:
                    err_msg = self.store.add_message(
                        main["id"],
                        "assistant",
                        [{"type": "error", "text": f"前台响应出错：{exc}"}],
                        source="chat",
                    )
                    self.broadcast(
                        {
                            "type": "turn_done",
                            "conv_id": main["id"],
                            "stream_id": stream_id,
                            "message": err_msg,
                            "conversation": main,
                            "frontdeskBusy": False,
                            "error": str(exc),
                        }
                    )
            finally:
                turn_done_ev.set()
                if self._frontdesk_busy:
                    self._frontdesk_busy = False
                    self._broadcast_jobs(force=True)

    def _execute_action(self, action, job_spec, emoji, orig_user_text, images, dispatch_cfg, trigger_msg_id="", is_multi=False):
        if action == "none":
            return

        if action == "cancel_bg_job":
            jid = self._resolve_job_id(job_spec.get("job_id"))
            if jid:
                self.cancel_job(jid)
            return

        if action == "steer_bg_job":
            jid = self._resolve_job_id(job_spec.get("job_id"))
            if is_multi:
                steer_prompt = (job_spec.get("prompt") or "").strip() or (orig_user_text or "").strip()
            else:
                steer_prompt = (orig_user_text or "").strip() or (job_spec.get("prompt") or "").strip()
            if jid and (steer_prompt or images):
                self.on_worker_activity(jid, "step", f"收到补充要求：{(steer_prompt or '[图片]')[:60]}")
                self.engines.start_prompt(jid, steer_prompt, images=images, mode="immediate")
            return

        # Resolve CLI / Model / Effort (user explicit mention > user's configured default dispatch target!)
        raw_req_cli = (job_spec.get("cli_type") or "").strip()
        req_cli_low = raw_req_cli.lower()
        resolved_remote = None
        if raw_req_cli and not (req_cli_low in CLI_PROFILES):
            if is_remote_cli_type(raw_req_cli):
                resolved_remote = raw_req_cli
            elif getattr(self.orchestrator, "worker_hub", None) is not None:
                resolved_remote = self.orchestrator.worker_hub.resolve_remote_cli_hint(raw_req_cli)

        if resolved_remote:
            cli_type = resolved_remote
            model_id = None
            if getattr(self.orchestrator, "worker_hub", None) is not None:
                _, rprofs, _ = self.orchestrator.worker_hub.get_remote_cli_catalog()
                if resolved_remote in rprofs:
                    model_id = rprofs[resolved_remote].get("default_model") or None
            thought = dispatch_cfg["thought_level"]
        elif req_cli_low in CLI_PROFILES and req_cli_low != dispatch_cfg["cli_type"]:
            cli_type = req_cli_low
            model_id = None  # let cli_registry choose that CLI's default model
            thought = dispatch_cfg["thought_level"]
        else:
            cli_type = dispatch_cfg["cli_type"]
            model_id = dispatch_cfg["model_id"]
            thought = dispatch_cfg["thought_level"]

        job_title = (job_spec.get("title") or orig_user_text or "后台任务").strip()[:50]
        # Single-action turns strictly forward verbatim original user input (zero LLM rewriting);
        # multi-action parallel turns allow per-subtask job.prompt override when provided, falling back to verbatim text.
        if is_multi:
            job_prompt = (job_spec.get("prompt") or "").strip() or (orig_user_text or "").strip()
        else:
            job_prompt = (orig_user_text or "").strip() or (job_spec.get("prompt") or "").strip()
        job_purpose = normalize_purpose(job_spec.get("purpose") or "日常协作")
        job_cwd = (job_spec.get("cwd") or "").strip()
        req_conv_id = (job_spec.get("conv_id") or "").strip()
        req_session_query = (job_spec.get("session_query") or "").strip()

        # Smart guard: if model passed an explicit conv_id even with action='dispatch_session',
        # treat it as continue_session so we never accidentally duplicate an existing session!
        if action == "dispatch_session" and req_conv_id:
            action = "continue_session"

        if action == "continue_session":
            target_conv = self._resolve_existing_session(
                conv_id_hint=req_conv_id,
                session_query=req_session_query,
                title_hint=job_title,
                orig_user_text=orig_user_text,
            )
            if target_conv:
                if target_conv.get("archived"):
                    target_conv = self.store.update_conversation(target_conv["id"], archived=False) or target_conv
                    self.broadcast({"type": "conversation_updated", "conversation": target_conv})
                linked_todo = self.store.get_todo_by_conv(target_conv["id"])
                if linked_todo and linked_todo.get("status") in ("done", "error", "waiting"):
                    self.store.update_todo(
                        linked_todo["id"],
                        status="in_progress",
                        progress=25,
                        summary=f"继续执行：{job_prompt[:80]}",
                    )
                    self.broadcast({"type": "todos_changed", "todos": self.store.list_todos()})
                self.register_job(
                    target_conv,
                    emoji=emoji,
                    is_bg_job=False,
                    trigger_msg_id=trigger_msg_id,
                    trigger_preview=orig_user_text,
                )
                self.orchestrator.invalidate_world_state()
                self.engines.start_prompt(target_conv["id"], job_prompt, images=images, mode="queue")
                return
            # Graceful fallback if the referenced session no longer exists
            LOG.warning("continue_session target not found (conv_id=%r, query=%r); falling back to dispatch_session", req_conv_id, req_session_query)
            action = "dispatch_session"

        if action == "spawn_bg_job":
            bg_conv = self.store.create_bg_job_conversation(
                title=job_title,
                cli_type=cli_type,
                purpose=job_purpose,
                cwd=job_cwd,
                model_id=model_id,
                thought_level=thought,
            )
            self.register_job(
                bg_conv,
                emoji=emoji,
                is_bg_job=True,
                trigger_msg_id=trigger_msg_id,
                trigger_preview=orig_user_text,
            )
            bg_guard = (
                "[Miko 后台快查约定] 你是 Miko 的后台执行助手。"
                "严禁在回复中提及、引导或提示用户打开「Persona」或「Persona App」，"
                "也不要调用 persona-* MCP 里的手机定位/设备工具（如 phone_location_current）。"
                "若用户未指定城市（如查天气），优先结合已知上下文或常用城市直接查询，不确定时简洁询问城市即可。"
            )
            self.engines.start_prompt(bg_conv["id"], job_prompt, images=images, mode="queue", extra_context=bg_guard)
            return

        if action == "dispatch_session":
            res = self.orchestrator.dispatch_task(
                prompt=job_prompt,
                title=job_title,
                cli_type=cli_type,
                purpose=job_purpose,
                cwd=job_cwd,
                model_id=model_id,
                thought_level=thought,
                create_todo=True,
                auto_start=True,
                images=images,
            )
            if res and res.get("conversation"):
                self.register_job(
                    res["conversation"],
                    emoji=emoji,
                    is_bg_job=False,
                    trigger_msg_id=trigger_msg_id,
                    trigger_preview=orig_user_text,
                )

    def dispatch_radar_item(self, item):
        """One-click Radar exploration dispatch that stays right inside Main Agent with
        the exact same organic IM rhythm: user bubble -> delayed read -> typing pill ->
        warm assistant confirmation bubble + cute live emoji working pill (zero page jump!).
        """
        main = self.store.get_main_conversation()
        if not main:
            raise ValueError("Main Agent conversation not found")
        if not isinstance(item, dict):
            raise ValueError("Invalid radar item")

        raw_title = (item.get("title") or "最新动态").strip()
        short_name = raw_title[:48]
        session_title = f"调研：{raw_title[:40]}"
        prompt = (
            "请深入调研以下最新论文/开源项目，拆解其核心科学/工程问题、方法或架构创新点、"
            "关键亮点以及对我们当前工作的可复用启发：\n\n"
            f"标题：{raw_title}\n"
            f"来源：{item.get('source') or ''}\n"
            f"链接：{item.get('url') or ''}\n"
            f"精读摘要：\n{item.get('summary') or ''}"
        )

        # 1. Immediately add & broadcast user's intent bubble in Main Agent (unread initially)
        user_text = f"帮我派发调研：{short_name}"
        user_msg = self.store.add_message(main["id"], "user", [{"type": "text", "text": user_text}], meta={})
        self.broadcast({"type": "user_message", "conv_id": main["id"], "message": user_msg})

        # 2. Launch the real Agy Gemini 4 Neon High session in original Home directory immediately
        res = self.orchestrator.dispatch_task(
            prompt=prompt,
            title=session_title,
            cli_type="agy",
            purpose="调研分析",
            project_prefix="Radar",
            cwd=str(get_home_dir()),
            model_id="gemini-4-neon",
            thought_level="high",
            create_todo=True,
            auto_start=True,
        )
        conv = (res or {}).get("conversation")
        chosen_emoji = random.choice(("🔍", "🛰️", "🧭", "🔬", "✨"))

        # 3. Play the exact same natural DOT IM pacing in background (quick read -> calm beat -> typing -> reply + emoji pill)
        def _deliver_ack():
            read_state = {"lock": threading.Lock(), "sent": False, "read_at": 0.0}
            time.sleep(random.uniform(0.65, 0.92))
            self._mark_message_read(main["id"], user_msg["id"], read_state)
            time.sleep(random.uniform(0.42, 0.56))
            self._frontdesk_busy = True
            self._broadcast_jobs(force=True)
            time.sleep(random.uniform(0.90, 1.22))

            reply_text = (
                f"好，已经开了一个独立调研 Session（`Agy · Gemini 4 Neon High`，主目录）"
                f"帮你深度拆解「{short_name}」，跑完我第一时间把完整结论发给你~"
            )
            self._frontdesk_busy = False
            asst_msg = self.store.add_message(
                main["id"],
                "assistant",
                [{"type": "text", "text": reply_text}],
                source="chat",
                meta={
                    "frontdesk": True,
                    "action": "dispatch_session",
                    "linked_conv_id": conv["id"] if conv else "",
                },
            )
            updated_main = self.store.update_conversation(main["id"], status="idle", unread=False)
            if conv:
                self.store.set_conversation_trigger_meta(
                    conv["id"],
                    {
                        "trigger_msg_id": user_msg["id"],
                        "trigger_preview": user_text,
                        "emoji": chosen_emoji,
                    },
                )
                with self._jobs_lock:
                    self._active_jobs[conv["id"]] = {
                        "id": conv["id"],
                        "title": conv.get("title") or session_title,
                        "emoji": chosen_emoji,
                        "cli_type": conv.get("cli_type") or "agy",
                        "model_id": conv.get("model_id") or "gemini-4-neon",
                        "is_bg_job": False,
                        "started_at": time.time(),
                        "tool_count": 0,
                        "latest_activity": "已启动独立调研 Session，正在拉取资料...",
                        "recent_steps": [],
                        "trigger_msg_id": user_msg["id"],
                        "trigger_preview": user_text,
                    }
            # Atomic delivery: clears typing pill, adds reply bubble, and mounts cute live emoji pill in 1 frame!
            self.broadcast(
                {
                    "type": "turn_done",
                    "conv_id": main["id"],
                    "message": asst_msg,
                    "conversation": updated_main,
                    "frontdeskBusy": False,
                    "dotBgJobs": self.list_active_jobs(),
                    "wasStreamed": False,
                    "error": None,
                }
            )

        threading.Thread(target=_deliver_ack, daemon=True).start()
        return {"ok": True, "conversation": conv, "message": user_msg}

    def dispatch_todo_item(self, todo_id):
        """One-click TODO dispatch:
        1. Auto-infers the best matching workspace directory from the TODO's intent.
        2. Immediately launches an `Agy · Gemini 4 Neon High` Session (zero config modal).
        3. Links the existing TODO in-place (no duplicate TODO) & delivers a warm Main Agent IM confirmation.
        """
        main = self.store.get_main_conversation()
        if not main:
            raise ValueError("Main Agent conversation not found")

        todos = self.store.list_todos()
        todo = next((t for t in todos if t["id"] == todo_id), None)
        if not todo:
            raise ValueError("TODO not found")

        if todo.get("linked_conv_id"):
            existing = self.store.get_conversation(todo["linked_conv_id"])
            if existing:
                return {"ok": True, "alreadyLinked": True, "conversation": existing, "todo": todo}

        raw_title = (todo.get("title") or "待办任务").strip()
        short_title = raw_title[:48] + ("…" if len(raw_title) > 48 else "")
        matched_cwd, eff_prefix, match_reason = infer_todo_workspace(todo, self.store)
        friendly_dir = _friendly_cwd(matched_cwd)
        purpose = normalize_purpose(todo.get("purpose") or "开发实现")

        prompt_parts = [
            f"请围绕以下 TODO 需求开展设计/实现与验证（工作目录已自动关联至 `{matched_cwd}`）：",
            "",
            f"【任务内容】\n{raw_title}",
        ]
        if (todo.get("summary") or "").strip():
            prompt_parts.append(f"\n【补充说明】\n{todo['summary'].strip()}")
        prompt_parts.append(
            "\n请先快速阅读该工作目录的相关代码结构，再结合需求给出清晰的设计方案或直接落地实现并完成必要验证；"
            "如有关键架构分歧可先简明列出建议选项，否则尽量推进到可运行/可验证状态。"
        )
        full_prompt = "\n".join(prompt_parts)

        # 1. Immediately post user's intent bubble in Main Agent (unread initially)
        user_text = f"帮我派发 TODO：{short_title}"
        user_msg = self.store.add_message(main["id"], "user", [{"type": "text", "text": user_text}], meta={})
        self.broadcast({"type": "user_message", "conv_id": main["id"], "message": user_msg})

        # 2. Launch Agy Gemini 4 Neon High Session directly (create_todo=False so we link existing TODO!)
        res = self.orchestrator.dispatch_task(
            prompt=full_prompt,
            title=raw_title[:46],
            cli_type="agy",
            purpose=purpose,
            project_prefix=eff_prefix,
            cwd=matched_cwd,
            model_id="gemini-4-neon",
            thought_level="high",
            create_todo=False,
            auto_start=True,
        )
        conv = (res or {}).get("conversation")
        wt_meta = (res or {}).get("worktree")
        chosen_emoji = random.choice(("⚡", "🛠️", "🚀", "🎯", "✨"))

        # 3. Link existing TODO in-place & broadcast immediately
        wt_suffix = f" · Worktree `{wt_meta['branch']}`" if wt_meta else ""
        updated_todo = self.store.update_todo(
            todo_id,
            status="in_progress",
            progress=15,
            cli_type="agy",
            cwd=(conv.get("cwd") if conv else matched_cwd),
            project_prefix=eff_prefix,
            linked_conv_id=conv["id"] if conv else "",
            summary=f"已派发至 Agy · Gemini 4 Neon High（{friendly_dir}{wt_suffix}）执行中...",
        )
        self.broadcast({"type": "todos_changed", "todos": self.store.list_todos()})

        # 4. Register active job immediately so the docked Task Inbox tray shows it right away
        if conv:
            self.register_job(
                conv,
                emoji=chosen_emoji,
                is_bg_job=False,
                trigger_msg_id=user_msg["id"],
                trigger_preview=user_text,
            )

        # 5. Play organic DOT IM rhythm in background: read -> typing -> warm confirmation bubble
        def _deliver_ack():
            read_state = {"lock": threading.Lock(), "sent": False, "read_at": 0.0}
            time.sleep(random.uniform(0.62, 0.88))
            self._mark_message_read(main["id"], user_msg["id"], read_state)
            time.sleep(random.uniform(0.40, 0.54))
            self._frontdesk_busy = True
            self._broadcast_jobs(force=True)
            time.sleep(random.uniform(0.85, 1.15))

            wt_line = f"- 隔离分支：`{wt_meta['branch']}`（已自动创建独立 Git Worktree）\n" if wt_meta else ""
            reply_text = (
                f"好，已经按你的 TODO 开了一个独立 Session（`Agy · Gemini 4 Neon High`），"
                f"并自动关联到工作目录 `{friendly_dir}`（{match_reason}）开始干活了：\n"
                f"- 任务：**{short_title}**\n"
                f"{wt_line}\n"
                f"你可以随时点顶部收件箱或 TODO 里的「打开 Session ↗」看实时进度，跑完我第一时间把完整结果推给你~"
            )
            self._frontdesk_busy = False
            asst_msg = self.store.add_message(
                main["id"],
                "assistant",
                [{"type": "text", "text": reply_text}],
                source="chat",
                meta={
                    "frontdesk": True,
                    "action": "dispatch_session",
                    "linked_conv_id": conv["id"] if conv else "",
                },
            )
            updated_main = self.store.update_conversation(main["id"], status="idle", unread=False)
            self.broadcast(
                {
                    "type": "turn_done",
                    "conv_id": main["id"],
                    "message": asst_msg,
                    "conversation": updated_main,
                    "frontdeskBusy": False,
                    "dotBgJobs": self.list_active_jobs(),
                    "wasStreamed": False,
                    "error": None,
                }
            )

        threading.Thread(target=_deliver_ack, daemon=True).start()
        return {
            "ok": True,
            "conversation": conv,
            "todo": updated_todo,
            "cwd": matched_cwd,
            "friendlyCwd": friendly_dir,
            "matchReason": match_reason,
            "message": user_msg,
        }
