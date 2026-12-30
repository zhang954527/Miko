"""Optional read-only Feishu (Lark) message ingestion bridge via local authenticated CLI."""
import json
import logging
import os
import subprocess

from miko.config import get_lark_bin, is_feishu_enabled

LOG = logging.getLogger("personal-agent.feishu")


def _parse_first_json(raw_text):
    if not raw_text:
        return None
    idx = raw_text.find("{")
    if idx < 0:
        return None
    try:
        obj, _ = json.JSONDecoder().raw_decode(raw_text, idx)
        return obj
    except Exception:
        return None


def _run_lark_cli(args, timeout=18):
    lark_bin = get_lark_bin()
    if not lark_bin:
        return None, "Feishu integration CLI not installed"
    env = os.environ.copy()
    env["NO_COLOR"] = "1"
    try:
        res = subprocess.run(
            [lark_bin, *args, "--format", "json"],
            capture_output=True,
            text=True,
            timeout=timeout,
            env=env,
        )
        obj = _parse_first_json(res.stdout) or _parse_first_json(res.stderr)
        if obj is None:
            return None, (res.stderr or res.stdout or f"exit {res.returncode}").strip()[:300]
        if obj.get("ok") is False:
            return None, str(obj.get("error") or obj.get("message") or obj)[:300]
        return obj, None
    except Exception as exc:
        return None, str(exc)


def _extract_content_text(msg):
    body = msg.get("content")
    if isinstance(body, str):
        s = body.strip()
        if s.startswith("{"):
            try:
                parsed = json.loads(s)
                if isinstance(parsed, dict) and isinstance(parsed.get("text"), str):
                    return parsed["text"]
                if isinstance(parsed, dict) and isinstance(parsed.get("title"), str):
                    return parsed["title"]
            except ValueError:
                pass
        return s
    if isinstance(body, dict):
        if isinstance(body.get("text"), str):
            return body["text"]
        return json.dumps(body, ensure_ascii=False)[:1000]
    if isinstance(msg.get("body"), dict):
        return _extract_content_text({"content": msg["body"].get("content")})
    return ""


class FeishuBridge:
    def __init__(self, store, orchestrator, broadcast_fn):
        self.store = store
        self.orchestrator = orchestrator
        self.broadcast = broadcast_fn

    def is_available(self):
        return bool(is_feishu_enabled() and get_lark_bin())

    def list_chats(self, limit=30):
        obj, err = _run_lark_cli(["im", "+chat-list", "--types", "p2p,group", "--page-size", str(min(50, max(5, limit)))])
        if err:
            return {"ok": False, "chats": [], "error": err}
        chats = (obj.get("data") or {}).get("chats") or []
        norm = [
            {
                "chat_id": c.get("chat_id") or "",
                "name": c.get("name") or "(未命名会话)",
                "chat_mode": c.get("chat_mode") or "group",
                "description": (c.get("description") or "")[:140],
            }
            for c in chats
        ]
        return {"ok": True, "chats": norm, "error": None}

    def sync_messages(self, query="", chat_id="", is_at_me=False, limit=20, notify_main=False):
        """Read-only fetch from Feishu via configured local CLI and persist into local archive."""
        if not self.is_available():
            return {"ok": False, "fetched": 0, "added": 0, "messages": self.store.list_feishu_messages(limit=60), "error": "Feishu integration not configured"}
        items = []
        err = None
        if chat_id:
            obj, err = _run_lark_cli(
                ["im", "+chat-messages-list", "--chat-id", chat_id, "--order", "desc", "--page-size", str(min(50, max(5, limit)))]
            )
            if obj:
                raw_msgs = (obj.get("data") or {}).get("messages") or (obj.get("data") or {}).get("items") or []
                for m in raw_msgs:
                    items.append(self._normalize_msg(m, fallback_chat_id=chat_id))
        else:
            args = ["im", "+messages-search", "--as", "user"]
            if query:
                args.extend(["--query", query])
            if is_at_me:
                args.append("--is-at-me")
            if not query and not is_at_me:
                # Default: search recent @me messages first; if empty, fallback to general recent chats
                args.append("--is-at-me")
            obj, err = _run_lark_cli(args, timeout=20)
            if obj:
                data = obj.get("data") or {}
                raw_msgs = data.get("messages") or data.get("items") or []
                for m in raw_msgs[:limit]:
                    items.append(self._normalize_msg(m))

        added = self.store.upsert_feishu_messages(items) if items else 0
        recent = self.store.list_feishu_messages(limit=60)
        self.broadcast({"type": "feishu_updated", "messages": recent, "added": added})

        if notify_main and added > 0:
            lines = [f"已从飞书只读同步并记录了 **{added} 条新消息**：\n"]
            for it in items[:5]:
                who = it.get("sender_name") or "飞书用户"
                chat = it.get("chat_name") or it.get("chat_id") or "会话"
                txt = (it.get("content") or "").replace("\n", " ").strip()[:140]
                lines.append(f"- **[{chat}] {who}**：{txt}")
            lines.append("\n可在右侧 **Feishu** 面板一键转成统一 TODO 或派发子 Session 跟进。")
            self.orchestrator.speak_proactively(
                kind="feishu",
                title=f"同步记录 {added} 条飞书消息",
                markdown_text="\n".join(lines),
                meta={"added": added},
            )

        return {"ok": err is None, "fetched": len(items), "added": added, "messages": recent, "error": err}

    def _normalize_msg(self, m, fallback_chat_id=""):
        sender = m.get("sender") or {}
        sender_name = (
            m.get("sender_name")
            or sender.get("name")
            or sender.get("sender_name")
            or sender.get("id")
            or "飞书成员"
        )
        chat_name = m.get("chat_name") or (m.get("chat") or {}).get("name") or fallback_chat_id or "飞书对话"
        return {
            "message_id": m.get("message_id") or m.get("id") or "",
            "chat_id": m.get("chat_id") or fallback_chat_id or "",
            "chat_name": chat_name,
            "sender_name": sender_name,
            "content": _extract_content_text(m) or "[富文本/附件消息]",
            "create_time": str(m.get("create_time") or m.get("created_at") or ""),
            "raw": {
                "msg_type": m.get("msg_type") or "",
                "chat_type": m.get("chat_type") or "",
            },
        }
