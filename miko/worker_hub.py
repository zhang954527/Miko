"""Master-side Worker Node Hub for Personal Agent Studio.

Manages outbound persistent WebSocket connections from remote Worker nodes
(e.g. user's MacBook M4 Pro running `pa_worker.py`), token authentication,
capability registration, remote command/file job dispatch, live log streaming,
cancellation, and UI broadcasts.
"""
import hashlib
import json
import logging
import os
import platform
import secrets
import shutil
import socket
import threading
import time
import uuid

from miko.config import get_lan_ip_hint
from miko.local_worker import LOCAL_NODE_ID, LocalWorker, is_local_node_id

LOG = logging.getLogger("personal-agent.worker-hub")

TOKEN_PREFIX_TAG = "paw_"
MAX_STREAM_BUF_CHARS = 512 * 1024


def hash_worker_token(raw_token):
    return hashlib.sha256((raw_token or "").strip().encode("utf-8")).hexdigest()


def generate_worker_token():
    raw = f"{TOKEN_PREFIX_TAG}{secrets.token_urlsafe(32)}"
    return raw, hash_worker_token(raw), f"{raw[:12]}..."


class WorkerConn:
    def __init__(self, node_id, ws_handler, remote_ip=""):
        self.node_id = node_id
        self.ws = ws_handler
        self.remote_ip = remote_ip
        self.connected_at = time.time()
        self.last_heartbeat = self.connected_at
        self.active_jobs = set()


class WorkerHub:
    def __init__(self, store, broadcast_event, cli_health_fn=None, cli_catalog_fn=None):
        self.store = store
        self.broadcast_event = broadcast_event
        self.cli_health_fn = cli_health_fn
        self.local_worker = LocalWorker(cli_health_fn=cli_health_fn, cli_catalog_fn=cli_catalog_fn)
        self.on_catalog_changed = None  # optional callback() when node/CLI list changes
        self.on_worker_online = None    # optional callback(node_id) after worker hello completes
        self._lock = threading.RLock()
        self._conns = {}  # node_id -> WorkerConn
        self._waiters = {}  # job_id -> {...}
        self._io_loop = None

    def attach_ioloop(self, io_loop):
        self._io_loop = io_loop

    # ---------- Token & Node Registry ----------
    def create_node_token(self, name):
        raw_token, token_hash, token_prefix = generate_worker_token()
        node = self.store.create_worker_node(name=name, token_hash=token_hash, token_prefix=token_prefix)
        self._broadcast_nodes()
        return node, raw_token

    def authenticate_token(self, raw_token):
        tok = (raw_token or "").strip()
        if not tok or len(tok) < 16:
            return None
        return self.store.get_worker_node_by_token_hash(hash_worker_token(tok))

    def get_local_disabled_clis(self):
        saved = self.store.get_setting("local_disabled_clis", None)
        if isinstance(saved, list):
            return {str(x).strip().lower() for x in saved if str(x).strip()}
        # Smart first-time default: if user already has other local CLIs and zero local claude
        # conversations, keep claude discovered-but-hidden until toggled on in Settings.
        caps = self.local_worker.scan_capabilities()
        clis = caps.get("clis") or {}
        if "claude" in clis and len(clis) > 1:
            stats = self.store.get_fleet_stats() or {}
            by_cli = stats.get("byCli") or {}
            if not (by_cli.get("claude") or {}).get("total"):
                self.store.set_setting("local_disabled_clis", ["claude"])
                return {"claude"}
        return set()

    def _local_node_descriptor(self):
        desc = self.local_worker.descriptor()
        caps = dict(desc.get("capabilities") or {})
        caps["disabled_clis"] = sorted(self.get_local_disabled_clis())
        desc["capabilities"] = caps
        return desc

    def list_nodes(self):
        rows = self.store.list_worker_nodes(include_revoked=False)
        with self._lock:
            live_map = dict(self._conns)
        out = [self._local_node_descriptor()] if self.local_worker.enabled else []
        for n in rows:
            conn = live_map.get(n["id"])
            n["is_local"] = False
            if conn is not None:
                n["status"] = "online"
                n["remote_ip"] = conn.remote_ip
                n["connected_at"] = conn.connected_at
                n["active_jobs"] = len(conn.active_jobs)
            else:
                n["status"] = "offline"
                n["remote_ip"] = ""
                n["connected_at"] = 0
                n["active_jobs"] = 0
            out.append(n)
        return out

    def get_online_conn(self, node_id_or_name):
        node = self.store.get_worker_node(node_id_or_name)
        if not node:
            return None, None
        with self._lock:
            conn = self._conns.get(node["id"])
        return node, conn

    def _broadcast_nodes(self):
        try:
            self.broadcast_event({"type": "nodes_updated", "nodes": self.list_nodes()})
        except Exception:
            LOG.debug("Failed broadcasting nodes_updated", exc_info=True)
        if callable(self.on_catalog_changed):
            try:
                self.on_catalog_changed()
            except Exception:
                LOG.debug("on_catalog_changed callback failed", exc_info=True)

    @staticmethod
    def _short_node_label(node):
        name = (node.get("name") or "").strip()
        plat = (node.get("platform") or "").lower()
        low = name.lower()
        if "macbook" in low or "mac" in low or plat == "darwin":
            if len(name) <= 8:
                return name
            return "Mac"
        return name[:8] if name else (node.get("id") or "Node")[-4:]

    def set_node_cli_enabled(self, node_id, base_cli, enabled):
        cli_key = (base_cli or "").strip().lower()
        if is_local_node_id(node_id):
            disabled = set(self.get_local_disabled_clis())
            if enabled:
                disabled.discard(cli_key)
            else:
                disabled.add(cli_key)
            self.store.set_setting("local_disabled_clis", sorted(disabled))
            self._broadcast_nodes()
            return self._local_node_descriptor()
        node = self.store.get_worker_node(node_id)
        if not node:
            return None
        caps = dict(node.get("capabilities") or {})
        disabled = set(caps.get("disabled_clis") or [])
        if enabled:
            disabled.discard(cli_key)
        else:
            disabled.add(cli_key)
        caps["disabled_clis"] = sorted(disabled)
        updated = self.store.update_worker_node(node["id"], capabilities=caps)
        self._broadcast_nodes()
        return updated

    def get_remote_cli_catalog(self):
        """Return (order_list, profiles_dict, health_dict) for all enabled discovered CLIs on Worker nodes."""
        order = []
        profiles = {}
        health = {}
        base_colors = {
            "agy": ("#6dd58c", "rgba(109, 213, 140, 0.14)", "rgba(109, 213, 140, 0.34)"),
            "agy-ark": ("#3b82f6", "rgba(59, 130, 246, 0.14)", "rgba(59, 130, 246, 0.34)"),
            "codex": ("#34d399", "rgba(52, 211, 153, 0.14)", "rgba(52, 211, 153, 0.34)"),
            "codex-ark": ("#3b82f6", "rgba(59, 130, 246, 0.14)", "rgba(59, 130, 246, 0.34)"),
            "claude": ("#d97757", "rgba(217, 119, 87, 0.14)", "rgba(217, 119, 87, 0.34)"),
        }
        cli_priority = ["agy", "agy-ark", "codex", "codex-ark", "claude"]

        for node in self.list_nodes():
            if node.get("is_local"):
                continue
            caps = node.get("capabilities") or {}
            clis = caps.get("clis") or {}
            disabled = set(caps.get("disabled_clis") or [])
            node_online = node.get("status") == "online"
            node_short = self._short_node_label(node)
            sorted_keys = sorted(
                clis.keys(),
                key=lambda k: (cli_priority.index(k) if k in cli_priority else 99, k),
            )
            for base_cli in sorted_keys:
                info = clis.get(base_cli)
                if not isinstance(info, dict) or not info.get("installed", True):
                    continue
                if base_cli in disabled:
                    continue
                cid = f"w:{node['id']}:{base_cli}"
                col, bg, bdr = base_colors.get(base_cli, ("#a78bfa", "rgba(167,139,250,0.14)", "rgba(167,139,250,0.34)"))
                models = info.get("models") or []
                efforts = info.get("efforts") or ["low", "medium", "high"]
                default_model = info.get("default_model") or (models[0]["id"] if models else "")
                is_official = info.get("is_official")
                if is_official is None:
                    is_official = base_cli in ("agy", "codex", "claude")
                brand_family = info.get("brand_family") or (
                    "agy" if base_cli.startswith("agy") else (
                        "codex" if base_cli.startswith("codex") else (
                            "claude" if base_cli.startswith("claude") else "custom"
                        )
                    )
                )
                order.append(cid)
                profiles[cid] = {
                    "id": cid,
                    "base_cli": base_cli,
                    "brand_family": brand_family,
                    "is_official": bool(is_official),
                    "is_remote": True,
                    "node_id": node["id"],
                    "node_name": node["name"],
                    "node_short": node_short,
                    "node_platform": node.get("platform") or caps.get("os") or "",
                    "node_online": node_online,
                    "name": f"{info.get('name') or base_cli} · {node['name']}",
                    "short": info.get("short") or base_cli,
                    "vendor": f"{node['name']} ({node.get('platform') or 'Worker'}) · {info.get('detail') or ''}",
                    "protocol": "worker_cli",
                    "color": info.get("color") or col,
                    "bg": bg,
                    "border": bdr,
                    "default_effort": "high",
                    "default_model": default_model,
                    "efforts": efforts,
                    "models": models,
                    "catalog_source": info.get("catalog_source") or "worker",
                }
                health[cid] = {
                    "ok": bool(node_online and info.get("ok", True)),
                    "detail": f"{node['name']} ({'在线' if node_online else '离线'})",
                }
        return order, profiles, health

    def resolve_remote_cli_hint(self, hint):
        """Resolve a fuzzy CLI/node hint (e.g. 'w:node-xxx:codex', 'macbook:codex') to a registered remote cli_type."""
        raw = (hint or "").strip()
        if not raw:
            return None
        order, profiles, _ = self.get_remote_cli_catalog()
        if raw in profiles:
            return raw
        low = raw.lower()
        for cid in order:
            p = profiles[cid]
            if low == f"{p['node_name'].lower()}:{p['base_cli']}":
                return cid
            if low == f"{p['node_short'].lower()}:{p['base_cli']}":
                return cid
        return None

    # ---------- WebSocket Lifecycle ----------
    def _send_ws(self, ws, obj):
        payload = json.dumps(obj, ensure_ascii=False)

        def _write():
            try:
                if getattr(ws, "ws_connection", None) is None or ws.ws_connection.is_closing():
                    return
                fut = ws.write_message(payload)
                if fut is not None and hasattr(fut, "add_done_callback"):
                    def _swallow(f):
                        try:
                            f.result()
                        except Exception:
                            pass
                    fut.add_done_callback(_swallow)
            except Exception:
                LOG.debug("Worker ws write failed", exc_info=True)

        if self._io_loop is not None:
            self._io_loop.add_callback(_write)
        else:
            _write()

    def register_connection(self, node, ws_handler, remote_ip=""):
        node_id = node["id"]
        old_ws = None
        with self._lock:
            prev = self._conns.get(node_id)
            if prev is not None and prev.ws is not ws_handler:
                old_ws = prev.ws
            self._conns[node_id] = WorkerConn(node_id, ws_handler, remote_ip=remote_ip)
        if old_ws is not None:
            try:
                if self._io_loop is not None:
                    self._io_loop.add_callback(lambda: old_ws.close(code=4001, reason="Replaced by newer connection"))
                else:
                    old_ws.close(code=4001, reason="Replaced by newer connection")
            except Exception:
                pass
        now = time.time()
        self.store.update_worker_node(node_id, status="online", last_seen_at=now)
        LOG.info("Worker connected: id=%s name=%s ip=%s", node_id, node.get("name"), remote_ip)
        self._send_ws(
            ws_handler,
            {
                "type": "welcome",
                "node_id": node_id,
                "name": node.get("name") or node_id,
                "server_time": now,
            },
        )
        self._broadcast_nodes()

    def unregister_connection(self, node_id, ws_handler):
        disconnected_jobs = []
        with self._lock:
            cur = self._conns.get(node_id)
            if cur is None or cur.ws is not ws_handler:
                return
            self._conns.pop(node_id, None)
            for jid, w in list(self._waiters.items()):
                if w.get("node_id") == node_id:
                    disconnected_jobs.append((jid, w))
                    self._waiters.pop(jid, None)
        self.store.update_worker_node(node_id, status="offline", last_seen_at=time.time())
        LOG.info("Worker disconnected: id=%s", node_id)
        for jid, w in disconnected_jobs:
            stdout_txt = "".join(w["stdout"])
            stderr_txt = "".join(w["stderr"])
            job = self.store.update_worker_job(
                jid,
                status="error",
                stdout=stdout_txt,
                stderr=stderr_txt,
                error="Worker disconnected before job completed",
                finished_at=time.time(),
            )
            w["result"] = job
            w["event"].set()
            self.broadcast_event({"type": "worker_job_update", "job": job})
        self._broadcast_nodes()

    def revoke_node(self, node_id):
        node = self.store.get_worker_node(node_id)
        if not node:
            return False
        real_id = node["id"]
        self.store.update_worker_node(real_id, revoked=True, status="offline")
        ws_to_close = None
        with self._lock:
            conn = self._conns.pop(real_id, None)
            if conn:
                ws_to_close = conn.ws
        if ws_to_close is not None:
            try:
                if self._io_loop is not None:
                    self._io_loop.add_callback(lambda: ws_to_close.close(code=4003, reason="Node token revoked"))
                else:
                    ws_to_close.close(code=4003, reason="Node token revoked")
            except Exception:
                pass
        self._broadcast_nodes()
        return True

    # ---------- Inbound Worker Protocol Messages ----------
    def handle_message(self, node_id, raw_msg):
        try:
            msg = json.loads(raw_msg) if isinstance(raw_msg, str) else raw_msg
            if not isinstance(msg, dict):
                return
        except Exception:
            LOG.warning("Invalid JSON from worker %s", node_id)
            return

        mtype = (msg.get("type") or "").strip()
        now = time.time()

        if mtype == "hello":
            caps = msg.get("capabilities") if isinstance(msg.get("capabilities"), dict) else {}
            prev_node = self.store.get_worker_node(node_id)
            prev_disabled = list(((prev_node or {}).get("capabilities") or {}).get("disabled_clis") or [])
            if prev_disabled and "disabled_clis" not in caps:
                caps["disabled_clis"] = prev_disabled
            upd = {
                "status": "online",
                "platform": str(msg.get("platform") or caps.get("os") or "")[:40],
                "arch": str(msg.get("arch") or caps.get("arch") or "")[:32],
                "hostname": str(msg.get("hostname") or "")[:128],
                "policy": str(msg.get("policy") or "allowlist")[:32],
                "capabilities": caps,
                "last_seen_at": now,
            }
            self.store.update_worker_node(node_id, **upd)
            with self._lock:
                conn = self._conns.get(node_id)
                if conn:
                    conn.last_heartbeat = now
            LOG.info(
                "Worker hello: id=%s host=%s os=%s/%s policy=%s clis=%d tools=%d",
                node_id,
                upd["hostname"],
                upd["platform"],
                upd["arch"],
                upd["policy"],
                len((caps.get("clis") or {})),
                len((caps.get("tools") or {})),
            )
            self._broadcast_nodes()
            if callable(self.on_worker_online):
                try:
                    self.on_worker_online(node_id)
                except Exception:
                    LOG.debug("on_worker_online callback failed for %s", node_id, exc_info=True)
            return

        if mtype == "heartbeat":
            with self._lock:
                conn = self._conns.get(node_id)
                if conn:
                    conn.last_heartbeat = now
                    ws = conn.ws
                else:
                    ws = None
            self.store.update_worker_node(node_id, last_seen_at=now)
            if ws is not None:
                self._send_ws(ws, {"type": "heartbeat_ack", "ts": now})
            return

        if mtype == "capabilities":
            caps = msg.get("capabilities") if isinstance(msg.get("capabilities"), dict) else {}
            prev_node = self.store.get_worker_node(node_id)
            prev_disabled = list(((prev_node or {}).get("capabilities") or {}).get("disabled_clis") or [])
            if prev_disabled and "disabled_clis" not in caps:
                caps["disabled_clis"] = prev_disabled
            self.store.update_worker_node(
                node_id,
                capabilities=caps,
                policy=str(msg.get("policy") or caps.get("policy") or "allowlist")[:32],
                last_seen_at=now,
            )
            self._broadcast_nodes()
            jid = (msg.get("job_id") or "").strip()
            if jid:
                self._finish_job(
                    node_id,
                    jid,
                    status="done",
                    exit_code=0,
                    stdout=json.dumps(caps, ensure_ascii=False, indent=2),
                    stderr="",
                    error="",
                    duration_ms=int(msg.get("duration_ms") or 0),
                    extra={"capabilities": caps},
                )
            return

        if mtype == "cli_event":
            jid = (msg.get("job_id") or "").strip()
            ev = msg.get("event") if isinstance(msg.get("event"), dict) else None
            if not jid or not ev:
                return
            with self._lock:
                w = self._waiters.get(jid)
                cb = w.get("on_cli_event") if w else None
            if callable(cb):
                try:
                    cb(ev)
                except Exception:
                    LOG.debug("on_cli_event callback error for job=%s", jid, exc_info=True)
            return

        if mtype == "job_started":
            jid = (msg.get("job_id") or "").strip()
            if not jid:
                return
            with self._lock:
                conn = self._conns.get(node_id)
                if conn:
                    conn.active_jobs.add(jid)
            job = self.store.update_worker_job(jid, status="running", started_at=now)
            self.broadcast_event({"type": "worker_job_update", "job": job})
            self._broadcast_nodes()
            if callable(self.on_worker_online):
                try:
                    self.on_worker_online(node_id)
                except Exception:
                    LOG.debug("on_worker_online callback failed for %s", node_id, exc_info=True)
            return

        if mtype == "job_chunk":
            jid = (msg.get("job_id") or "").strip()
            stream = "stderr" if msg.get("stream") == "stderr" else "stdout"
            chunk = str(msg.get("data") or "")
            if not jid or not chunk:
                return
            with self._lock:
                w = self._waiters.get(jid)
                if w is not None:
                    key_len = f"{stream}_len"
                    if w[key_len] < MAX_STREAM_BUF_CHARS:
                        take = chunk[: MAX_STREAM_BUF_CHARS - w[key_len]]
                        w[stream].append(take)
                        w[key_len] += len(take)
            self.broadcast_event(
                {"type": "worker_job_chunk", "job_id": jid, "node_id": node_id, "stream": stream, "data": chunk}
            )
            return

        if mtype == "job_result":
            jid = (msg.get("job_id") or "").strip()
            if not jid:
                return
            self._finish_job(
                node_id,
                jid,
                status=str(msg.get("status") or ("done" if msg.get("exit_code") == 0 else "error")),
                exit_code=msg.get("exit_code"),
                stdout=msg.get("stdout"),
                stderr=msg.get("stderr"),
                error=str(msg.get("error") or ""),
                duration_ms=int(msg.get("duration_ms") or 0),
                extra={k: v for k, v in msg.items() if k in ("content_b64", "path", "size_bytes", "truncated", "session_id", "threads", "history")},
            )
            return

    def _finish_job(self, node_id, job_id, status, exit_code, stdout, stderr, error, duration_ms, extra=None):
        with self._lock:
            conn = self._conns.get(node_id)
            if conn:
                conn.active_jobs.discard(job_id)
            w = self._waiters.pop(job_id, None)

        final_stdout = stdout if isinstance(stdout, str) else ("".join(w["stdout"]) if w else "")
        final_stderr = stderr if isinstance(stderr, str) else ("".join(w["stderr"]) if w else "")
        record_job = bool(w.get("record_job", True)) if w is not None else (not str(job_id).startswith("wmem-"))
        if record_job:
            job = self.store.update_worker_job(
                job_id,
                status=status,
                exit_code=exit_code,
                stdout=final_stdout,
                stderr=final_stderr,
                error=error,
                duration_ms=duration_ms,
                finished_at=time.time(),
            )
        else:
            job = {
                "id": job_id,
                "node_id": node_id,
                "status": status,
                "exit_code": exit_code,
                "stdout": final_stdout,
                "stderr": final_stderr,
                "error": error,
                "duration_ms": duration_ms,
            }
        result_obj = dict(job or {})
        if extra:
            result_obj["extra"] = extra
        if w is not None:
            w["result"] = result_obj
            w["event"].set()
        if record_job:
            self.broadcast_event({"type": "worker_job_update", "job": job})
            self._broadcast_nodes()

    # ---------- Dispatch & Cancel ----------
    def dispatch_job(
        self,
        node_id_or_name,
        kind,
        payload,
        wait=True,
        timeout=120.0,
        on_cli_event=None,
        on_job_created=None,
        record_job=True,
    ):
        if is_local_node_id(node_id_or_name):
            if not self.local_worker.enabled:
                raise RuntimeError("LocalWorker is disabled on this Hub (--no-local-worker). Please target a connected remote Worker node.")
            if record_job:
                job = self.store.create_worker_job(LOCAL_NODE_ID, kind, payload)
                jid = job["id"]
                self.store.update_worker_job(jid, status="running", started_at=time.time())
            else:
                jid = f"lmem-{uuid.uuid4().hex[:10]}"
                job = {"id": jid, "node_id": LOCAL_NODE_ID, "kind": kind, "status": "running"}
            if callable(on_job_created):
                try:
                    on_job_created(jid)
                except Exception:
                    pass
            res = self.local_worker.execute_job(kind, payload, timeout=timeout)
            if record_job:
                saved = self.store.update_worker_job(
                    jid,
                    status=res.get("status") or "done",
                    exit_code=res.get("exit_code"),
                    stdout=res.get("stdout") or "",
                    stderr=res.get("stderr") or "",
                    error=res.get("error") or "",
                    duration_ms=int(res.get("duration_ms") or 0),
                    finished_at=time.time(),
                )
                out = dict(saved or job)
                if res.get("extra"):
                    out["extra"] = res["extra"]
                self.broadcast_event({"type": "worker_job_update", "job": saved})
                return out
            out = dict(job)
            out.update(res)
            return out
        node, conn = self.get_online_conn(node_id_or_name)
        if not node:
            raise LookupError(f"未找到节点：{node_id_or_name}")
        if conn is None:
            raise RuntimeError(f"节点「{node['name']}」({node['id']}) 当前离线，请先在目标机器启动 pa_worker.py。")

        real_id = node["id"]
        if record_job:
            job = self.store.create_worker_job(real_id, kind, payload)
            jid = job["id"]
        else:
            jid = f"wmem-{uuid.uuid4().hex[:10]}"
            job = {"id": jid, "node_id": real_id, "kind": kind, "status": "queued"}
        if callable(on_job_created):
            try:
                on_job_created(jid)
            except Exception:
                pass
        ev = threading.Event()
        waiter = {
            "event": ev,
            "node_id": real_id,
            "stdout": [],
            "stderr": [],
            "stdout_len": 0,
            "stderr_len": 0,
            "result": None,
            "on_cli_event": on_cli_event,
            "record_job": record_job,
        }
        with self._lock:
            self._waiters[jid] = waiter
            if record_job:
                conn.active_jobs.add(jid)

        wire_msg = {
            "type": "job_request",
            "job_id": jid,
            "kind": kind,
            "payload": payload or {},
        }
        self._send_ws(conn.ws, wire_msg)
        if record_job:
            self.broadcast_event({"type": "worker_job_update", "job": job})

        if not wait:
            return job

        wait_sec = max(5.0, min(float(timeout or 120.0) + 10.0, 3660.0))
        finished = ev.wait(timeout=wait_sec)
        if not finished:
            self.cancel_job(jid)
            if record_job:
                timed_job = self.store.update_worker_job(
                    jid,
                    status="error",
                    stdout="".join(waiter["stdout"]),
                    stderr="".join(waiter["stderr"]),
                    error=f"Master wait timed out after {int(wait_sec)}s",
                    finished_at=time.time(),
                )
            else:
                timed_job = {"id": jid, "node_id": real_id, "status": "error", "error": f"Timed out after {int(wait_sec)}s"}
            with self._lock:
                self._waiters.pop(jid, None)
                c2 = self._conns.get(real_id)
                if c2:
                    c2.active_jobs.discard(jid)
            if record_job:
                self.broadcast_event({"type": "worker_job_update", "job": timed_job})
            return timed_job

        return waiter["result"] or (self.store.get_worker_job(jid) if record_job else {"id": jid, "status": "error"})

    # ---------- Bidirectional Remote History Sync ----------
    def sync_worker_histories(self, node_id="", limit_per_cli=30):
        """Sync native CLI conversation lists from online remote Worker nodes into Studio SQLite.
        Returns (counts_by_cli: dict, any_changed: bool).
        """
        ignored_sids = set(self.store.get_setting("internal_ignored_sids", []) or [])
        nodes = self.list_nodes()
        counts = {}
        any_changed = False

        # Snapshot existing (cli_type, ext_id) -> updated_at to detect real additions/updates cleanly
        existing_map = {}
        for c in self.store.list_conversations(limit=1000):
            if c.get("cli_type", "").startswith("w:") and c.get("external_session_id"):
                existing_map[(c["cli_type"], c["external_session_id"])] = float(c.get("updated_at") or 0)

        for n in nodes:
            if n.get("is_local") or n.get("status") != "online":
                continue
            nid = n["id"]
            if node_id and nid != node_id:
                continue
            caps = n.get("capabilities") or {}
            disabled = set(caps.get("disabled_clis") or [])
            enabled_clis = [
                c for c in ("codex", "codex-ark", "agy", "agy-ark")
                if c in (caps.get("clis") or {}) and c not in disabled
            ]
            if not enabled_clis:
                continue
            try:
                job = self.dispatch_job(
                    nid,
                    "history_list",
                    {"limit_per_cli": limit_per_cli, "clis": enabled_clis},
                    wait=True,
                    timeout=15.0,
                    record_job=False,
                )
            except Exception as exc:
                LOG.debug("Worker history_list failed for %s: %s", nid, exc)
                continue
            threads = ((job or {}).get("extra") or {}).get("threads") or []
            for th in threads:
                if not isinstance(th, dict):
                    continue
                base_cli = (th.get("cli") or "").strip().lower()
                ext_id = (th.get("external_session_id") or "").strip()
                if not base_cli or not ext_id or base_cli in disabled or ext_id in ignored_sids:
                    continue
                remote_cli = f"w:{nid}:{base_cli}"
                entry = counts.setdefault(remote_cli, {"scanned": 0, "synced": 0, "changed": 0})
                entry["scanned"] += 1
                prev_ts = existing_map.get((remote_cli, ext_id))
                new_ts = float(th.get("updated_at") or 0)
                item = dict(th)
                item["cli_type"] = remote_cli
                conv = self.store.upsert_native_conversation(item)
                if conv:
                    entry["synced"] += 1
                    if prev_ts is None or (new_ts > prev_ts + 1.0):
                        entry["changed"] += 1
                        any_changed = True
        return counts, any_changed

    def fetch_worker_history_messages(self, node_id, base_cli, external_session_id, prev_sig=None):
        """Fetch messages + stat signature for a synced remote Worker conversation."""
        try:
            job = self.dispatch_job(
                node_id,
                "history_messages",
                {"cli": base_cli, "external_session_id": external_session_id, "prev_sig": prev_sig},
                wait=True,
                timeout=15.0,
                record_job=False,
            )
        except Exception as exc:
            LOG.debug("Worker history_messages failed for %s/%s: %s", node_id, external_session_id, exc)
            return None
        if not isinstance(job, dict) or job.get("status") != "done":
            return None
        hist = (job.get("extra") or {}).get("history")
        return hist if isinstance(hist, dict) else None

    def cancel_job(self, job_id):
        job = self.store.get_worker_job(job_id)
        if not job:
            return False
        node_id = job["node_id"]
        with self._lock:
            conn = self._conns.get(node_id)
        if conn is not None:
            self._send_ws(conn.ws, {"type": "cancel", "job_id": job_id})
            return True
        return False

    def build_pairing_info(self, base_url, raw_token, node_name):
        fallback_host = get_lan_ip_hint()
        default_base = fallback_host if fallback_host.startswith("http") else f"http://{fallback_host}:14500"
        clean_base = (base_url or default_base).rstrip("/")
        dl_cmd = (
            f"mkdir -p ~/.local/bin && "
            f"curl -fsSL -H 'Authorization: Bearer {raw_token}' "
            f"'{clean_base}/api/nodes/client/pa_worker.py' -o ~/.local/bin/pa_worker.py && "
            f"chmod +x ~/.local/bin/pa_worker.py"
        )
        run_cmd = (
            f"python3 ~/.local/bin/pa_worker.py "
            f"--server '{clean_base}' "
            f"--token '{raw_token}' "
            f"--name '{node_name}' "
            f"--policy allowlist"
        )
        one_liner = f"{dl_cmd} && {run_cmd}"
        return {
            "downloadCmd": dl_cmd,
            "runCmd": run_cmd,
            "oneLiner": one_liner,
            "launchAgentCmd": (
                f"python3 ~/.local/bin/pa_worker.py "
                f"--server '{clean_base}' --token '{raw_token}' --name '{node_name}' "
                f"--policy allowlist --install-launchagent"
            ),
        }
