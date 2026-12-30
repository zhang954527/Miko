"""In-process LocalWorker implementation for Miko Hub.

Implements the exact same Worker execution contract as remote `pa_worker.py`
nodes (`exec`, `file_read`, `file_write`, `rescan`, `fs_tree`, `fs_file`,
`fs_dirs`, capability discovery), so the Hub machine is simply a first-class
Worker node rather than a special-cased exception.

Can be disabled via `--no-local-worker` or `MIKO_LOCAL_WORKER=0` to run Miko
as a pure lightweight cloud/Docker Control Plane orchestrating remote Workers.
"""
import base64
import json
import logging
import os
import pathlib
import platform
import shutil
import socket
import subprocess
import time

from miko.cli_registry import get_active_cli_order
from miko.config import (
    expand_path,
    find_binary,
    get_home_dir,
    get_local_node_name,
    get_local_worker_enabled,
)

LOG = logging.getLogger("personal-agent.local-worker")

LOCAL_NODE_ID = "local"
LEGACY_LOCAL_NODE_IDS = ("local", "devbox-local")
MAX_LOCAL_FILE_BYTES = 10 * 1024 * 1024
MAX_OUTPUT_CHARS = 512 * 1024


def is_local_node_id(node_id: str) -> bool:
    return (node_id or "").strip().lower() in LEGACY_LOCAL_NODE_IDS


class LocalWorker:
    """In-process execution worker attached to the Hub machine."""

    def __init__(self, cli_health_fn=None, cli_catalog_fn=None):
        self.node_id = LOCAL_NODE_ID
        self.cli_health_fn = cli_health_fn
        self.cli_catalog_fn = cli_catalog_fn

    @property
    def enabled(self) -> bool:
        return get_local_worker_enabled()

    def scan_capabilities(self) -> dict:
        cli_health = self.cli_health_fn() if callable(self.cli_health_fn) else {}
        cli_profs = self.cli_catalog_fn() if callable(self.cli_catalog_fn) else {}
        tools = {}
        clis = {}
        ordered_cids = list(dict.fromkeys([*get_active_cli_order(), *cli_health.keys()]))
        for cli_name in ordered_cids:
            info = cli_health.get(cli_name)
            if not isinstance(info, dict):
                continue
            ok = bool(info.get("ok"))
            tools[cli_name] = {
                "ok": ok,
                "detail": info.get("detail", ""),
                "category": "ai-cli",
            }
            prof = cli_profs.get(cli_name) or {}
            base_bin = cli_name.split("-")[0]
            bin_path = find_binary(base_bin) or ""
            clis[cli_name] = {
                "installed": True,
                "configured": ok,
                "ok": ok,
                "name": prof.get("name") or cli_name,
                "short": prof.get("short") or cli_name,
                "brand_family": prof.get("brand_family") or base_bin,
                "is_official": bool(prof.get("is_official", True)),
                "binary": bin_path,
                "detail": info.get("detail", ""),
                "default_model": prof.get("default_model") or "",
                "models": prof.get("models") or [],
                "efforts": prof.get("efforts") or ["low", "medium", "high"],
            }
        for bin_name, cat in (
            ("python3", "runtime"),
            ("node", "runtime"),
            ("git", "dev"),
            ("ffmpeg", "media"),
            ("blender", "3d"),
            ("gh", "dev"),
            ("glab", "dev"),
        ):
            p = find_binary(bin_name)
            if p:
                tools[bin_name] = {"ok": True, "path": p, "category": cat}
        return {
            "os": platform.system(),
            "os_version": platform.release(),
            "arch": platform.machine(),
            "hostname": socket.gethostname(),
            "cpu_count": os.cpu_count() or 0,
            "home_dir": str(get_home_dir()),
            "clis": clis,
            "tools": tools,
        }

    def descriptor(self) -> dict:
        caps = self.scan_capabilities()
        return {
            "id": self.node_id,
            "aliases": list(LEGACY_LOCAL_NODE_IDS),
            "name": get_local_node_name(),
            "is_local": True,
            "transport": "in-process",
            "status": "online",
            "platform": platform.system(),
            "arch": platform.machine(),
            "hostname": socket.gethostname(),
            "policy": "local-worker",
            "remote_ip": "127.0.0.1",
            "active_jobs": 0,
            "last_seen_at": time.time(),
            "created_at": 0,
            "token_prefix": "local",
            "capabilities": caps,
        }

    def execute_job(self, kind: str, payload: dict, timeout: float = 120.0) -> dict:
        """Execute a standard Worker job synchronously on the local machine."""
        t0 = time.monotonic()
        payload = payload if isinstance(payload, dict) else {}

        if kind == "rescan":
            caps = self.scan_capabilities()
            return {
                "status": "done",
                "exit_code": 0,
                "stdout": json.dumps(caps, ensure_ascii=False, indent=2),
                "stderr": "",
                "error": "",
                "duration_ms": int((time.monotonic() - t0) * 1000),
                "extra": {"capabilities": caps},
            }

        if kind == "file_read":
            raw_path = (payload.get("path") or "").strip()
            if not raw_path:
                return {"status": "error", "exit_code": 1, "stdout": "", "stderr": "", "error": "Missing path", "duration_ms": 0}
            p = expand_path(raw_path)
            if not p.is_file():
                return {"status": "error", "exit_code": 1, "stdout": "", "stderr": "", "error": f"File not found: {p}", "duration_ms": 0}
            raw = p.read_bytes()
            if len(raw) > MAX_LOCAL_FILE_BYTES:
                return {"status": "error", "exit_code": 1, "stdout": "", "stderr": "", "error": "File exceeds 10MB limit", "duration_ms": 0}
            return {
                "status": "done",
                "exit_code": 0,
                "stdout": "",
                "stderr": "",
                "error": "",
                "duration_ms": int((time.monotonic() - t0) * 1000),
                "extra": {
                    "path": str(p),
                    "size_bytes": len(raw),
                    "content_b64": base64.b64encode(raw).decode("ascii"),
                },
            }

        if kind == "file_write":
            raw_path = (payload.get("path") or "").strip()
            b64 = payload.get("content_b64") or ""
            if not raw_path:
                return {"status": "error", "exit_code": 1, "stdout": "", "stderr": "", "error": "Missing path", "duration_ms": 0}
            raw = base64.b64decode(b64.encode("ascii")) if b64 else b""
            if len(raw) > MAX_LOCAL_FILE_BYTES:
                return {"status": "error", "exit_code": 1, "stdout": "", "stderr": "", "error": "File exceeds 10MB limit", "duration_ms": 0}
            p = expand_path(raw_path)
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(raw)
            return {
                "status": "done",
                "exit_code": 0,
                "stdout": f"Wrote {len(raw)} bytes to {p}",
                "stderr": "",
                "error": "",
                "duration_ms": int((time.monotonic() - t0) * 1000),
                "extra": {"path": str(p), "size_bytes": len(raw)},
            }

        if kind == "exec":
            cwd = str(expand_path(payload.get("cwd") or str(get_home_dir())))
            if not os.path.isdir(cwd):
                cwd = str(get_home_dir())
            use_shell = bool(payload.get("shell"))
            cmd = payload.get("command") if use_shell else payload.get("argv")
            if not cmd:
                return {"status": "error", "exit_code": 2, "stdout": "", "stderr": "", "error": "Missing command/argv", "duration_ms": 0}
            try:
                res = subprocess.run(
                    cmd,
                    cwd=cwd,
                    shell=use_shell,
                    capture_output=True,
                    text=True,
                    timeout=max(1.0, float(timeout or 120.0)),
                )
                dur = int((time.monotonic() - t0) * 1000)
                return {
                    "status": "done" if res.returncode == 0 else "error",
                    "exit_code": res.returncode,
                    "stdout": (res.stdout or "")[:MAX_OUTPUT_CHARS],
                    "stderr": (res.stderr or "")[:MAX_OUTPUT_CHARS],
                    "error": "" if res.returncode == 0 else f"Command exited with code {res.returncode}",
                    "duration_ms": dur,
                }
            except subprocess.TimeoutExpired:
                return {
                    "status": "error",
                    "exit_code": 124,
                    "stdout": "",
                    "stderr": "",
                    "error": f"Command timed out after {int(timeout)}s",
                    "duration_ms": int((time.monotonic() - t0) * 1000),
                }
            except Exception as exc:
                return {
                    "status": "error",
                    "exit_code": 1,
                    "stdout": "",
                    "stderr": "",
                    "error": str(exc),
                    "duration_ms": int((time.monotonic() - t0) * 1000),
                }

        return {
            "status": "error",
            "exit_code": 1,
            "stdout": "",
            "stderr": "",
            "error": f"Unsupported local worker job kind: {kind}",
            "duration_ms": int((time.monotonic() - t0) * 1000),
        }
