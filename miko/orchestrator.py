"""DOT-like Main Agent Orchestrator:
- Dispatches independent worker sessions across all 4 CLIs
- Maintains a live background World-State Snapshot cache (TODOs, Sessions, Feishu, Radar, Memory Focus)
- Enforces fast DOT front-door discipline (0-tool instant replies from snapshot, 1-shot async delegation)
- Automatically perceives child session completion and reports back into the Main Agent stream
- Lets the Main Agent speak proactively anytime
"""
import datetime
import logging
import pathlib
import threading
import time

from miko.cli_registry import CLI_PROFILES, normalize_cli_type, normalize_purpose
from miko.config import get_wiki_root, is_home_or_generic_cwd
from miko.store import MAIN_CONV_ID

LOG = logging.getLogger("personal-agent.orchestrator")
WIKI_ROOT = get_wiki_root()
_WEEKDAYS_ZH = ("周一", "周二", "周三", "周四", "周五", "周六", "周日")


class Orchestrator:
    def __init__(self, store, engine_manager, broadcast_fn):
        self.store = store
        self.engines = engine_manager
        self.broadcast = broadcast_fn
        self.feishu = None
        self.frontdesk = None
        self.worker_hub = None
        self.memory_wiki = None
        self.worktrees = None
        self.issues = None
        self.engines.on_turn_done = self.on_session_completed
        self.engines.main_system_preamble_fn = self.build_main_system_preamble
        self.engines.main_turn_context_fn = self.build_main_turn_context

        self._ws_lock = threading.RLock()
        self._ws_snapshot = ""
        self._ws_built_at = 0.0
        self._ws_dirty = True
        self._ws_ttl_sec = 45.0
        self._stop_ev = threading.Event()
        self._bg_thread = None

    def attach_feishu(self, feishu_bridge):
        self.feishu = feishu_bridge

    def attach_worker_hub(self, worker_hub):
        self.worker_hub = worker_hub

    def attach_memory_wiki(self, memory_wiki):
        self.memory_wiki = memory_wiki

    def attach_worktrees(self, worktree_mgr):
        self.worktrees = worktree_mgr

    def attach_issues(self, issue_tracker):
        self.issues = issue_tracker

    def attach_frontdesk(self, frontdesk):
        self.frontdesk = frontdesk
        self.engines.on_turn_start = frontdesk.on_session_turn_started
        self.engines.on_activity = frontdesk.on_worker_activity

    def start(self):
        """Start background world-state refresher + gentle silent Feishu @me cache sync."""
        self.refresh_world_state()
        if self._bg_thread and self._bg_thread.is_alive():
            return
        self._stop_ev.clear()
        self._bg_thread = threading.Thread(target=self._background_loop, daemon=True, name="world-state-cache")
        self._bg_thread.start()

    def stop(self):
        self._stop_ev.set()

    def invalidate_world_state(self):
        with self._ws_lock:
            self._ws_dirty = True

    def _background_loop(self):
        last_feishu_sync = 0.0
        while not self._stop_ev.is_set():
            try:
                now = time.time()
                # Quietly refresh Feishu @me archive every 5 minutes (read-only, non-blocking, no chat spam)
                if self.feishu is not None and (now - last_feishu_sync) >= 300.0:
                    last_feishu_sync = now
                    try:
                        res = self.feishu.sync_messages(is_at_me=True, limit=12, notify_main=False)
                        if res.get("added", 0) > 0:
                            LOG.info("Background Feishu sync cached %d new @me messages", res["added"])
                            self.invalidate_world_state()
                    except Exception:
                        LOG.debug("Background silent Feishu sync skipped", exc_info=True)
                self.refresh_world_state()
                if self.memory_wiki is not None:
                    self.memory_wiki.maybe_run_scheduled_curate(self)
            except Exception:
                LOG.exception("Background world-state refresh failed")
            self._stop_ev.wait(60.0)

    def _read_memory_focus(self):
        if self.memory_wiki is not None:
            return self.memory_wiki.read_focus_excerpt(max_chars=620)
        focus_file = WIKI_ROOT / "topics" / "current-focus.md"
        target = focus_file if focus_file.is_file() else (WIKI_ROOT / "index.md")
        if not target.is_file():
            return ""
        try:
            raw = target.read_text(encoding="utf-8", errors="replace").strip()
            lines = [ln.rstrip() for ln in raw.splitlines() if ln.strip() and not ln.strip().startswith("<!--")]
            compact = "\n".join(lines)[:620]
            if len(raw) > 620:
                compact += "…"
            return compact
        except OSError:
            return ""

    def refresh_world_state(self):
        """Build a compact (<1.8KB) live World-State Snapshot from local SQLite + Memory Wiki."""
        now_dt = datetime.datetime.now()
        wd = _WEEKDAYS_ZH[now_dt.weekday()]
        now_str = f"{now_dt.strftime('%Y-%m-%d %H:%M')} ({wd})"

        # 1. Unified TODOs
        todos = self.store.list_todos()
        active_todos = [t for t in todos if t["status"] in ("in_progress", "waiting", "todo", "error")]
        done_count = sum(1 for t in todos if t["status"] == "done")
        todo_lines = []
        for t in active_todos[:12]:
            sm = (t.get("summary") or "").replace("\n", " ").strip()[:80]
            sm_part = f" — {sm}" if sm else ""
            todo_lines.append(
                f"- [{t['status']} {t['progress']}%] ({t['purpose']} · {t['cli_type']}) {t['title']}{sm_part}"
            )
        if not todo_lines:
            todo_lines = [f"- (当前无未完成待办；已完成 {done_count} 项)"]
        elif done_count:
            todo_lines.append(f"- (另有 {done_count} 项已完成)")

        # 2. Child Sessions Fleet (always include running + pinned + recent so DOT can reuse existing sessions by id!)
        stats = self.store.get_fleet_stats()
        convs = [c for c in self.store.list_conversations(limit=100) if not c.get("is_main") and not c.get("is_bg_job")]
        running_convs = [c for c in convs if c.get("status") in ("running", "queued", "needs_approval")]
        pinned_convs = [c for c in convs if c.get("pinned")]
        recent_convs = [c for c in convs if c.get("status") not in ("running", "queued", "needs_approval")]

        picked = []
        seen_ids = set()
        for group, cap in ((running_convs, 8), (pinned_convs, 12), (recent_convs, 10)):
            cnt = 0
            for c in group:
                if c["id"] in seen_ids:
                    continue
                seen_ids.add(c["id"])
                picked.append(c)
                cnt += 1
                if cnt >= cap:
                    break

        sess_lines = []
        for c in picked:
            sm = (c.get("last_summary") or "").replace("\n", " ").strip()
            if sm == "[SYNCED]":
                sm = ""
            sm = sm[:60]
            sm_part = f" | {sm}" if sm else ""
            pin_tag = "📌已置顶 | " if c.get("pinned") else ""
            proj_lbl = (c.get("project_name") or c.get("project_prefix") or "").strip()
            raw_cwd = (c.get("cwd") or "").strip()
            if is_home_or_generic_cwd(raw_cwd):
                cwd_base = "~"
            else:
                cwd_base = pathlib.Path(raw_cwd).name if raw_cwd else ""
            loc_parts = []
            if proj_lbl:
                loc_parts.append(f"项目:{proj_lbl}")
            if cwd_base and cwd_base != proj_lbl:
                loc_parts.append(f"目录:{cwd_base}")
            loc_str = f" | {' · '.join(loc_parts)}" if loc_parts else ""
            sess_lines.append(
                f"- [id={c['id'][:8]} | {pin_tag}{c['status']} | {c['cli_type']} · {c['purpose']}{loc_str}] {c['title']}{sm_part}"
            )
        if not sess_lines:
            sess_lines = ["- (暂无子 Session)"]

        # 3. Recorded Feishu Messages
        feishu_msgs = self.store.list_feishu_messages(limit=6)
        fs_lines = []
        for m in feishu_msgs:
            txt = (m.get("content") or "").replace("\n", " ").strip()[:85]
            chat = m.get("chat_name") or "飞书"
            who = m.get("sender_name") or "成员"
            fs_lines.append(f"- [{chat}] {who}: {txt}")
        if not fs_lines:
            fs_lines = ["- (本地暂未缓存飞书消息)"]

        # 4. Recent Radar Discoveries
        radar_items = self.store.list_radar_recent(5)
        radar_lines = []
        for r in radar_items:
            radar_lines.append(f"- [{r.get('source') or 'radar'}] {(r.get('title') or '')[:90]}")
        if not radar_lines:
            radar_lines = ["- (暂无最新雷达发现)"]

        # 5. Remote Worker Nodes & Dispatchable CLIs
        worker_lines = []
        if self.worker_hub is not None:
            try:
                order, profs, _ = self.worker_hub.get_remote_cli_catalog()
                by_node = {}
                for cid in order:
                    p = profs[cid]
                    by_node.setdefault(p["node_id"], []).append((cid, p))
                for n in self.worker_hub.list_nodes():
                    if n.get("is_local"):
                        continue
                    st = "在线" if n.get("status") == "online" else "离线"
                    caps = n.get("capabilities") or {}
                    gpu = f" · GPU:{caps['gpu']}" if caps.get("gpu") else ""
                    cli_tags = [f"{p['short']}(cli_type={cid})" for cid, p in by_node.get(n["id"], [])]
                    tool_tags = [k for k in sorted((caps.get("tools") or {}).keys()) if k in ("blender", "ffmpeg", "osascript", "python3")]
                    cli_part = " | 可派发CLI: " + ", ".join(cli_tags) if cli_tags else " | 暂未启用CLI"
                    tool_part = f" | 工具: {','.join(tool_tags)}" if tool_tags else ""
                    worker_lines.append(
                        f"- [{st}] {n['name']} (node_id={n['id']} · {n.get('platform') or 'Worker'}/{n.get('arch') or ''}{gpu}){cli_part}{tool_part}"
                    )
            except Exception:
                pass

        # 6. Shared Memory Current Focus
        mem_focus = self._read_memory_focus()

        snapshot = (
            f"<dot_world_state updated_at=\"{now_str}\">\n"
            f"【统一 TODO（活跃 {len(active_todos)} / 已完成 {done_count}）】\n"
            + "\n".join(todo_lines)
            + f"\n\n【子 Session 状态（总计 {stats['total']}，运行中 {stats['running']}）】\n"
            + "\n".join(sess_lines)
            + "\n\n【最近飞书记录（只读缓存）】\n"
            + "\n".join(fs_lines)
            + "\n\n【情报雷达最新动态】\n"
            + "\n".join(radar_lines)
        )
        if worker_lines:
            snapshot += "\n\n【远端 Worker 节点与可用 CLI（可直接派发任务到对应 cli_type）】\n" + "\n".join(worker_lines)
        if mem_focus:
            wiki_root_disp = self.memory_wiki.get_root() if self.memory_wiki is not None else WIKI_ROOT
            snapshot += f"\n\n【共享记忆当前聚焦 ({wiki_root_disp}/topics/current-focus.md)】\n{mem_focus}"
        snapshot += "\n</dot_world_state>"

        with self._ws_lock:
            self._ws_snapshot = snapshot
            self._ws_built_at = time.time()
            self._ws_dirty = False
        return snapshot

    def get_world_state_snapshot(self):
        with self._ws_lock:
            age = time.time() - self._ws_built_at
            if not self._ws_dirty and self._ws_snapshot and age <= self._ws_ttl_sec:
                return self._ws_snapshot
        return self.refresh_world_state()

    def build_main_system_preamble(self):
        return (
            "[Personal Agent · DOT 主控角色设定]\n"
            "你是用户的 Personal Agent（主控大脑），交互风格对齐 Codex DOT：秒级响应、简洁直接、善于异步派发。\n"
            "你可通过 shell 调用 `pa-ctl` 调度 4 个 CLI（`agy` 默认、`agy-ark`、`codex`、`codex-ark`）：\n"
            "- 派发子 Session：`pa-ctl dispatch --cli <cli> --purpose <开发实现|调研分析|问题排查|代码评审|文档与纪要|自动化巡检> --project <前缀> --cwd <目录> --title <标题> --prompt <任务>`\n"
            "- 查看 Session：`pa-ctl sessions --status all` / `pa-ctl session-output <conv_id>`\n"
            "- 统一 TODO：`pa-ctl todo list` / `pa-ctl todo add ...` / `pa-ctl todo update <id> ...`\n"
            "- 雷达 / 飞书 / 主动发言：`pa-ctl watch ...` / `pa-ctl feishu sync|list` / `pa-ctl speak ...`\n"
        )

    def build_main_turn_context(self):
        """Compact per-turn DOT behavioral guardrail + live world-state snapshot injected on every Main Agent turn."""
        snapshot = self.get_world_state_snapshot()
        protocol = (
            "<dot_protocol>\n"
            "你是 Personal Agent（DOT 主控前台），必须遵守低延迟前台原则：\n"
            "1. **优先 0 工具直答**：下方 `<dot_world_state>` 已实时包含最新统一 TODO、运行中/近期子 Session、飞书缓存、雷达动态与共享记忆聚焦。凡是询问“今天有什么任务/进展/待办/近期消息/状态”等，**直接基于 `<dot_world_state>` 一次性给出清晰回答，不要再调用 `pa-ctl todo list`、`pa-ctl sessions`、`read_file` 或翻读 MCP schema / `--help`**。\n"
            "2. **严禁前台长链路串行摸索**：禁止在主对话里连续读取多个 MCP schema、反复试探命令参数或做多轮重度排查。\n"
            "3. **重活立刻异步派发**：若任务需要读代码、改代码、查日志、深度调研、拉取大量外部数据或超过 2 次工具调用，**立刻用 1 条 `pa-ctl dispatch --cli <agy|agy-ark|codex|codex-ark> --purpose <分类> --title <标题> --prompt <清晰指令>` 派发给独立子 Session**，随即用 2~4 句简洁回复告知已派发；子 Session 完成后系统会自动回报到主对话。\n"
            "4. **确需实时外部查询时**（如用户明确要求查手机日历/提醒事项或搜索特定飞书关键词）：最多做 1~2 次精准直调；若需进一步深挖，先直答已知情况再异步派发子 Session。\n"
            "5. **回复简洁干练**：结构清晰、重点前置，像 DOT 一样干脆。\n"
            "</dot_protocol>"
        )
        return f"{protocol}\n\n{snapshot}"

    def _resolve_cli_profile(self, cli_type):
        if cli_type in CLI_PROFILES:
            return CLI_PROFILES[cli_type]
        if self.worker_hub is not None:
            _, rprofs, _ = self.worker_hub.get_remote_cli_catalog()
            if cli_type in rprofs:
                return rprofs[cli_type]
        return {"id": cli_type, "name": cli_type, "short": cli_type}

    def dispatch_task(
        self,
        prompt,
        title="",
        cli_type="agy",
        purpose="开发实现",
        project_prefix="",
        cwd="",
        model_id=None,
        thought_level="high",
        create_todo=True,
        auto_start=True,
        images=None,
        auto_worktree=None,
        base_ref="",
        issue_key="",
        extra_context="",
    ):
        images = images or []
        cli_norm = normalize_cli_type(cli_type)
        purpose_norm = normalize_purpose(purpose)
        raw_title = (title or "").strip()
        if not raw_title:
            first_line = " ".join((prompt or "New Task").strip().splitlines())[:42]
            raw_title = first_line or "New Task"

        eff_cwd = (cwd or "").strip()
        bound_project_id = None
        bound_project_name = None
        wt_meta = None

        # Automatically isolate code-modification tasks in a dedicated Git Worktree + branch
        if self.worktrees is not None and eff_cwd:
            try:
                if self.worktrees.should_auto_create(eff_cwd, purpose_norm, cli_norm, explicit=auto_worktree):
                    wt_meta = self.worktrees.create_worktree(
                        repo_cwd=eff_cwd,
                        title=raw_title,
                        base_ref=base_ref,
                        issue_key=issue_key,
                    )
                    # Keep the conversation grouped under the canonical main repository project
                    try:
                        main_proj = self.store.add_project(wt_meta["repo_root"], prefix=project_prefix or None)
                        if main_proj:
                            bound_project_id = main_proj["id"]
                            bound_project_name = wt_meta["repo_name"]
                    except Exception:
                        pass
                    eff_cwd = wt_meta["path"]
            except Exception as exc:
                LOG.warning("Auto-worktree creation skipped for cwd=%s: %s", eff_cwd, exc)

        conv = self.store.create_conversation(
            project_id=bound_project_id,
            title=raw_title,
            cli_type=cli_norm,
            purpose=purpose_norm,
            project_prefix=project_prefix,
            project_name=bound_project_name,
            cwd=eff_cwd,
            parent_conv_id=MAIN_CONV_ID,
            model_id=model_id,
            thought_level=thought_level,
            status="running" if auto_start else "idle",
        )
        if wt_meta and self.worktrees is not None:
            self.worktrees.bind_conversation(wt_meta["path"], conv["id"])
        self.broadcast({"type": "conversation_created", "conversation": conv})

        todo = None
        if create_todo:
            wt_note = f" · Worktree `{wt_meta['branch']}`" if wt_meta else ""
            todo = self.store.create_todo(
                title=conv["title"],
                purpose=purpose_norm,
                project_prefix=conv["project_prefix"],
                cli_type=cli_norm,
                linked_conv_id=conv["id"],
                cwd=conv["cwd"],
                status="in_progress" if auto_start else "todo",
                progress=15 if auto_start else 0,
                source="dispatch",
                summary=f"已派发至 {self._resolve_cli_profile(cli_norm)['name']}{wt_note} 执行中...",
            )
            self.broadcast({"type": "todos_changed", "todos": self.store.list_todos()})

        ctx_parts = []
        if wt_meta:
            ctx_parts.append(
                "<miko_worktree_context>\n"
                f"Miko 已为本次任务自动创建独立隔离的 Git Worktree：\n"
                f"- 工作目录：{wt_meta['path']}\n"
                f"- 开发分支：{wt_meta['branch']}（基于 {wt_meta['base_branch']}）\n"
                f"- 主仓库：{wt_meta['repo_root']}\n"
                "请直接在此独立 worktree 目录中修改代码与验证，无需重复创建新的 worktree。\n"
                "</miko_worktree_context>"
            )
        if extra_context:
            ctx_parts.append(extra_context)
        merged_extra = "\n\n".join(ctx_parts)

        if auto_start and ((prompt or "").strip() or images):
            self.engines.start_prompt(
                conv["id"],
                (prompt or "").strip(),
                images=images,
                mode="queue",
                extra_context=merged_extra,
            )

        self.invalidate_world_state()
        self.broadcast({"type": "fleet_stats", "stats": self.store.get_fleet_stats()})
        return {"conversation": self.store.get_conversation(conv["id"]), "todo": todo, "worktree": wt_meta}

    def speak_proactively(self, kind, title, markdown_text, meta=None):
        """Push an unsolicited DOT-style message into the permanent Main Agent conversation."""
        main = self.store.get_main_conversation()
        if not main:
            return None
        badge_map = {
            "session_callback": "SESSION DONE",
            "session_error": "SESSION ERROR",
            "radar": "PROACTIVE · RADAR",
            "feishu": "FEISHU RECORD",
            "proactive": "DOT PROACTIVE",
        }
        full_meta = {
            "badge": badge_map.get(kind, "DOT PROACTIVE"),
            "kind": kind,
            "title": title,
            **(meta or {}),
        }
        blocks = [{"type": "text", "text": markdown_text}]
        msg = self.store.add_message(
            main["id"],
            "assistant",
            blocks,
            source=kind or "proactive",
            meta=full_meta,
        )
        updated_main = self.store.update_conversation(main["id"], unread=True)
        ev_payload = {
            "type": "proactive_message",
            "conv_id": main["id"],
            "message": msg,
            "conversation": updated_main,
            "dotRecentDone": self.store.list_recent_dot_task_results(12),
        }
        if self.frontdesk is not None:
            ev_payload["dotBgJobs"] = self.frontdesk.list_active_jobs()
            ev_payload["frontdeskBusy"] = self.frontdesk.is_busy()
        self.broadcast(ev_payload)
        if hasattr(self.engines, "schedule_predict_next_prompt"):
            self.engines.schedule_predict_next_prompt(main["id"])
        return msg

    def on_session_completed(self, conv, saved_msg, err_msg, elapsed):
        """Automatically perceive worker session completion, sync TODO, and report back to Main Agent."""
        if self.frontdesk is not None and self.frontdesk.on_job_completed(conv, saved_msg, err_msg, elapsed):
            return
        from miko.dot_frontdesk import extract_tldr, is_long_task_report

        cli_prof = self._resolve_cli_profile(conv["cli_type"])
        summary_text = ""
        tool_cnt = 0
        if saved_msg and saved_msg.get("blocks"):
            parts = [b.get("text", "").strip() for b in saved_msg["blocks"] if b.get("type") == "text" and b.get("text")]
            summary_text = "\n\n".join(parts).strip()
            tool_cnt = sum(1 for b in saved_msg["blocks"] if b.get("type") == "tool")

        short_summary = (err_msg if err_msg else summary_text) or "(无文本输出)"

        # 1. Auto-update linked TODO item
        linked_todo = self.store.get_todo_by_conv(conv["id"])
        if linked_todo:
            self.store.update_todo(
                linked_todo["id"],
                status="error" if err_msg else "done",
                progress=linked_todo["progress"] if err_msg else 100,
                summary=(short_summary.splitlines()[0] if short_summary else "")[:240],
            )
            self.broadcast({"type": "todos_changed", "todos": self.store.list_todos()})

        # 1b. Update linked Issue (and optionally auto-post completion comment when enabled)
        linked_issue = self.store.get_issue_by_conv(conv["id"])
        if linked_issue and not err_msg:
            if linked_issue.get("state") in ("open", "in_progress"):
                self.store.update_issue(linked_issue["id"], state="in_review")
                self.broadcast({"type": "issues_updated", "issues": self.store.list_issues(limit=120)})
            if self.issues is not None:
                try:
                    pub_cfg = self.issues.get_public_config()
                    if pub_cfg.get("auto_comment_on_done"):
                        self.issues.post_comment_to_issue(linked_issue["id"])
                except Exception:
                    LOG.debug("Auto-comment on linked issue skipped", exc_info=True)
        if conv.get("git_is_worktree"):
            self.broadcast({"type": "worktrees_updated"})

        # 2. Report back into Main Agent stream (full report stored cleanly; UI folds long reports into compact Result Card + Artifact Reader!)
        trig = conv.get("trigger_meta") or {}
        status_label = "执行失败" if err_msg else "已完成"
        kind = "session_error" if err_msg else "session_callback"
        tldr = extract_tldr(short_summary)
        self.speak_proactively(
            kind=kind,
            title=f"{conv['title']} · {status_label}",
            markdown_text=short_summary,
            meta={
                "linked_conv_id": conv["id"],
                "linked_conv_title": conv["title"],
                "emoji": trig.get("emoji") or ("⚠️" if err_msg else "✨"),
                "cli_type": conv["cli_type"],
                "purpose": conv["purpose"],
                "cwd": conv.get("cwd") or "",
                "elapsed": elapsed,
                "tool_count": tool_cnt,
                "trigger_msg_id": trig.get("trigger_msg_id") or "",
                "trigger_preview": trig.get("trigger_preview") or "",
                "tldr": tldr,
                "is_long_report": is_long_task_report(short_summary),
                "error": bool(err_msg),
            },
        )
        self.invalidate_world_state()
        self.broadcast({"type": "fleet_stats", "stats": self.store.get_fleet_stats()})
