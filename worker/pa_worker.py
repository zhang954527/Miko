#!/usr/bin/env python3
"""pa_worker.py — Zero-dependency remote Worker daemon for Personal Agent Studio.

Runs on macOS (e.g. MacBook M4 Pro) or Linux, establishes an outbound persistent
WebSocket connection to the Personal Agent Studio Master (`ws(s)://<host>:14500/ws/worker`),
automatically discovers & configures local AI CLIs (agy, agy-ark, codex, codex-ark, claude)
with their real model catalogs as well as local tools (blender, ffmpeg, osascript, etc.),
and executes both full multi-turn AI CLI sessions (`cli_turn`) and authorized commands/files.

Standard library only (Python 3.9+) — no pip install required.
"""
import argparse
import base64
import datetime
import glob
import hashlib
import json
import logging
import os
import pathlib
import platform
import plistlib
import re
import shlex
import shutil
import signal
import socket
import sqlite3
import ssl
import struct
import subprocess
import sys
import tempfile
import threading
import time
import urllib.parse
import urllib.request

VERSION = "0.3.1"
WS_GUID = "258EAFA5-E914-47DA-95CA-C5AB0DC85B11"
DEFAULT_CONFIG_PATH = pathlib.Path.home() / ".config" / "pa-worker" / "config.json"
DEFAULT_STATE_DIR = pathlib.Path.home() / ".local" / "share" / "pa-worker"
MAX_FILE_BYTES = 10 * 1024 * 1024  # 10 MB per file transfer
MAX_OUTPUT_CHARS = 512 * 1024

EXTRA_SEARCH_DIRS = [
    "/opt/homebrew/bin",
    "/opt/homebrew/sbin",
    "/usr/local/bin",
    str(pathlib.Path.home() / ".local" / "bin"),
    str(pathlib.Path.home() / ".npm-global" / "bin"),
    str(pathlib.Path.home() / "bin"),
]

MACOS_APP_BINARIES = {
    "blender": [
        "/Applications/Blender.app/Contents/MacOS/Blender",
        str(pathlib.Path.home() / "Applications" / "Blender.app" / "Contents" / "MacOS" / "Blender"),
    ],
}

SCAN_TOOL_SPECS = [
    ("agy", "ai-cli", ["--version"]),
    ("agy-ark", "ai-cli", ["--version"]),
    ("codex", "ai-cli", ["--version"]),
    ("codex-ark", "ai-cli", ["--version"]),
    ("claude", "ai-cli", ["--version"]),
    ("blender", "3d", ["--version"]),
    ("ffmpeg", "media", ["-version"]),
    ("ffprobe", "media", ["-version"]),
    ("python3", "runtime", ["--version"]),
    ("node", "runtime", ["--version"]),
    ("git", "dev", ["--version"]),
    ("rsync", "dev", ["--version"]),
    ("osascript", "macos", None),
    ("shortcuts", "macos", None),
    ("screencapture", "macos", None),
    ("open", "macos", None),
    ("caffeinate", "macos", None),
]

AI_CLI_DEFAULTS = {
    "agy": {
        "name": "Antigravity",
        "short": "Agy",
        "protocol": "acp",
        "color": "#6dd58c",
        "default_model": "gemini-4-neon",
        "efforts": ["low", "medium", "high", "xhigh"],
        "models": [
            {"id": "gemini-4-neon", "label": "Gemini Neon", "efforts": ["low", "medium", "high", "xhigh"]},
            {"id": "gemini-4-carbon", "label": "Gemini Carbon", "efforts": ["low", "medium", "high", "xhigh"]},
            {"id": "gemini-helium", "label": "Gemini Helium", "efforts": ["low", "medium", "high", "xhigh"]},
            {"id": "gemini-4-hydrogen", "label": "Gemini Hydrogen", "efforts": ["low", "medium", "high", "xhigh"]},
        ],
    },
    "agy-ark": {
        "name": "Antigravity · Ark",
        "short": "Agy·Ark",
        "protocol": "acp",
        "color": "#8ab4f8",
        "default_model": "gemini-4-neon",
        "efforts": ["low", "medium", "high", "xhigh"],
        "models": [
            {"id": "gemini-4-neon", "label": "Gemini 4 Neon", "efforts": ["low", "medium", "high", "xhigh"]},
            {"id": "gemini-4-carbon", "label": "Gemini 4 Carbon", "efforts": ["low", "medium", "high", "xhigh"]},
            {"id": "gemini-4-hydrogen", "label": "Gemini 4 Hydrogen", "efforts": ["low", "medium", "high", "xhigh"]},
        ],
    },
    "codex": {
        "name": "Codex",
        "short": "Codex",
        "protocol": "codex_exec",
        "color": "#34d399",
        "default_model": "gpt-6.1-sol",
        "efforts": ["low", "medium", "high", "xhigh"],
        "models": [
            {"id": "gpt-6.1-sol", "label": "GPT-6.1-Sol", "efforts": ["low", "medium", "high", "xhigh"]},
        ],
    },
    "codex-ark": {
        "name": "Codex · Ark",
        "short": "Codex·Ark",
        "protocol": "codex_exec",
        "color": "#f5b942",
        "default_model": "deepseek-v4.1-flash-1214",
        "efforts": ["low", "medium", "high", "max"],
        "models": [
            {"id": "deepseek-v4.1-flash-1214", "label": "deepseek-v4.1-flash-1214", "efforts": ["low", "high", "max"]},
        ],
    },
    "claude": {
        "name": "Claude Code",
        "short": "Claude",
        "protocol": "claude_exec",
        "color": "#e09f67",
        "default_model": "claude-sonnet-4-6",
        "efforts": ["low", "medium", "high"],
        "models": [
            {"id": "claude-sonnet-4-6", "label": "Claude Sonnet", "efforts": ["low", "medium", "high"]},
            {"id": "claude-opus-4-6", "label": "Claude Opus", "efforts": ["low", "medium", "high"]},
        ],
    },
}

DEFAULT_ALLOWLIST_CMDS = {
    # 3D / media / runtimes
    "blender", "python3", "ffmpeg", "ffprobe", "node", "git",
    # AI CLIs
    "agy", "agy-ark", "codex", "codex-ark", "claude",
    # Safe inspection & file listing
    "ls", "pwd", "uname", "sw_vers", "sysctl", "system_profiler",
    "which", "echo", "cat", "head", "tail", "wc", "du", "df", "find",
    "stat", "file", "date", "whoami", "hostname", "env", "mkdir", "cp",
    # macOS desktop helpers
    "open", "osascript", "shortcuts", "screencapture", "pbpaste", "pbcopy", "caffeinate",
}

PROMPT_READONLY_CMDS = {
    "ls", "pwd", "uname", "sw_vers", "sysctl", "system_profiler",
    "which", "echo", "cat", "head", "tail", "wc", "du", "df", "stat", "file",
    "date", "whoami", "hostname", "ffprobe",
}

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s [pa-worker] %(message)s",
)
LOG = logging.getLogger("pa-worker")


def _mask_payload(data: bytes, mask: bytes) -> bytes:
    n = len(data)
    if n == 0:
        return b""
    if n >= 256:
        full_mask = (mask * ((n // 4) + 1))[:n]
        masked_int = int.from_bytes(data, "big") ^ int.from_bytes(full_mask, "big")
        return masked_int.to_bytes(n, "big")
    return bytes(b ^ mask[i & 3] for i, b in enumerate(data))


class WebSocketClosed(Exception):
    pass


class SimpleWebSocketClient:
    """Minimal, RFC 6455 compliant WebSocket client using only Python stdlib."""

    def __init__(self, url: str, headers=None, connect_timeout: float = 15.0, insecure: bool = False):
        self.url = url
        self.headers = dict(headers or {})
        self.connect_timeout = connect_timeout
        self.insecure = insecure
        self._sock = None
        self._buf = bytearray()
        self._send_lock = threading.Lock()
        self._closed = False

    def connect(self):
        parsed = urllib.parse.urlparse(self.url)
        scheme = parsed.scheme.lower()
        if scheme not in ("ws", "wss"):
            raise ValueError(f"Unsupported WebSocket scheme: {scheme}")
        host = parsed.hostname
        if not host:
            raise ValueError(f"Invalid WebSocket URL: {self.url}")
        port = parsed.port or (443 if scheme == "wss" else 80)
        path = parsed.path or "/"
        if parsed.query:
            path = f"{path}?{parsed.query}"

        raw_sock = socket.create_connection((host, port), timeout=self.connect_timeout)
        raw_sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        if scheme == "wss":
            ctx = ssl.create_default_context()
            if self.insecure:
                ctx.check_hostname = False
                ctx.verify_mode = ssl.CERT_NONE
            raw_sock = ctx.wrap_socket(raw_sock, server_hostname=host)
        self._sock = raw_sock

        ws_key = base64.b64encode(os.urandom(16)).decode("ascii")
        host_header = f"{host}:{port}" if (port not in (80, 443)) else host
        if ":" in host and not host.startswith("["):
            host_header = f"[{host}]:{port}" if (port not in (80, 443)) else f"[{host}]"

        req_lines = [
            f"GET {path} HTTP/1.1",
            f"Host: {host_header}",
            "Upgrade: websocket",
            "Connection: Upgrade",
            f"Sec-WebSocket-Key: {ws_key}",
            "Sec-WebSocket-Version: 13",
            f"User-Agent: pa-worker/{VERSION}",
        ]
        for k, v in self.headers.items():
            req_lines.append(f"{k}: {v}")
        req_bytes = ("\r\n".join(req_lines) + "\r\n\r\n").encode("utf-8")
        self._sock.sendall(req_bytes)

        resp_buf = bytearray()
        while b"\r\n\r\n" not in resp_buf:
            chunk = self._sock.recv(4096)
            if not chunk:
                raise ConnectionError("Server closed connection during WebSocket handshake")
            resp_buf.extend(chunk)
            if len(resp_buf) > 65536:
                raise ConnectionError("HTTP handshake header too large")

        sep = resp_buf.index(b"\r\n\r\n")
        header_bytes = bytes(resp_buf[:sep])
        leftover = bytes(resp_buf[sep + 4 :])
        if leftover:
            self._buf.extend(leftover)

        lines = header_bytes.decode("iso-8859-1", errors="replace").split("\r\n")
        status_line = lines[0] if lines else ""
        parts = status_line.split(" ", 2)
        status_code = int(parts[1]) if len(parts) >= 2 and parts[1].isdigit() else 0
        if status_code != 101:
            raise ConnectionError(f"WebSocket handshake failed: {status_line}")

        resp_headers = {}
        for line in lines[1:]:
            if ":" in line:
                k, v = line.split(":", 1)
                resp_headers[k.strip().lower()] = v.strip()

        expected_accept = base64.b64encode(
            hashlib.sha1((ws_key + WS_GUID).encode("ascii")).digest()
        ).decode("ascii")
        actual_accept = resp_headers.get("sec-websocket-accept", "")
        if actual_accept != expected_accept:
            raise ConnectionError("Invalid Sec-WebSocket-Accept from server")

    def _send_frame(self, opcode: int, payload: bytes):
        if self._closed or self._sock is None:
            raise WebSocketClosed("WebSocket already closed")
        mask = os.urandom(4)
        masked = _mask_payload(payload, mask)
        length = len(payload)
        header = bytearray([0x80 | (opcode & 0x0F)])
        if length < 126:
            header.append(0x80 | length)
        elif length < 65536:
            header.append(0x80 | 126)
            header.extend(struct.pack("!H", length))
        else:
            header.append(0x80 | 127)
            header.extend(struct.pack("!Q", length))
        header.extend(mask)
        frame = bytes(header) + masked
        with self._send_lock:
            self._sock.sendall(frame)

    def send_text(self, text: str):
        self._send_frame(0x1, text.encode("utf-8"))

    def send_json(self, obj: dict):
        self.send_text(json.dumps(obj, ensure_ascii=False))

    def send_pong(self, payload: bytes = b""):
        self._send_frame(0xA, payload[:125])

    def close(self, code: int = 1000, reason: str = ""):
        if self._closed:
            return
        self._closed = True
        try:
            payload = struct.pack("!H", code) + reason.encode("utf-8")[:120]
            self._send_frame(0x8, payload)
        except Exception:
            pass
        try:
            if self._sock is not None:
                self._sock.close()
        except Exception:
            pass
        self._sock = None

    def _read_exact(self, n: int, timeout: float) -> bytes:
        deadline = time.monotonic() + timeout
        while len(self._buf) < n:
            rem = deadline - time.monotonic()
            if rem <= 0:
                raise TimeoutError("recv timeout")
            self._sock.settimeout(min(rem, 1.0))
            try:
                chunk = self._sock.recv(max(4096, n - len(self._buf)))
            except socket.timeout:
                continue
            if not chunk:
                raise WebSocketClosed("EOF from server")
            self._buf.extend(chunk)
        out = bytes(self._buf[:n])
        del self._buf[:n]
        return out

    def recv_text(self, timeout: float = 1.0):
        if self._closed or self._sock is None:
            raise WebSocketClosed("closed")

        fragments = []
        frag_opcode = None
        deadline = time.monotonic() + timeout

        while True:
            rem = deadline - time.monotonic()
            if rem <= 0 and not fragments:
                return None
            wait = max(0.2, rem) if not fragments else 30.0
            try:
                hdr = self._read_exact(2, wait)
            except TimeoutError:
                if not fragments:
                    return None
                raise WebSocketClosed("Incomplete fragmented frame timeout")

            b1, b2 = hdr[0], hdr[1]
            fin = bool(b1 & 0x80)
            opcode = b1 & 0x0F
            masked = bool(b2 & 0x80)
            length = b2 & 0x7F

            if length == 126:
                length = struct.unpack("!H", self._read_exact(2, 10.0))[0]
            elif length == 127:
                length = struct.unpack("!Q", self._read_exact(8, 10.0))[0]

            mask_key = self._read_exact(4, 10.0) if masked else b""
            payload = self._read_exact(length, 30.0) if length > 0 else b""
            if masked:
                payload = _mask_payload(payload, mask_key)

            if opcode == 0x8:
                self.close()
                raise WebSocketClosed("Server sent Close frame")
            if opcode == 0x9:
                try:
                    self.send_pong(payload)
                except Exception:
                    pass
                continue
            if opcode == 0xA:
                continue

            if opcode in (0x1, 0x2):
                frag_opcode = opcode
                fragments = [payload]
            elif opcode == 0x0:
                fragments.append(payload)
            else:
                continue

            if fin:
                full = b"".join(fragments)
                return full.decode("utf-8", errors="replace")


# ---------- Capability & AI CLI Auto-Discovery ----------
def _build_extended_path() -> str:
    cur = os.environ.get("PATH", "")
    parts = [p for p in cur.split(os.pathsep) if p]
    home = pathlib.Path.home()
    dynamic_dirs = list(EXTRA_SEARCH_DIRS)
    # Auto-discover nvm / fnm / volta / asdf node bins so macOS LaunchAgent / non-login shells find codex & claude
    nvm_versions = home / ".nvm" / "versions" / "node"
    if nvm_versions.is_dir():
        try:
            ver_bins = sorted(
                (str(p / "bin") for p in nvm_versions.iterdir() if (p / "bin").is_dir()),
                reverse=True,
            )
            dynamic_dirs.extend(ver_bins)
        except OSError:
            pass
    for extra in (
        home / ".volta" / "bin",
        home / ".fnm" / "current" / "bin",
        home / ".asdf" / "shims",
        home / ".bun" / "bin",
    ):
        dynamic_dirs.append(str(extra))
    for d in dynamic_dirs:
        if d not in parts and os.path.isdir(d):
            parts.append(d)
    return os.pathsep.join(parts)


def _find_binary(name: str, search_path: str) -> str:
    found = shutil.which(name, path=search_path)
    if found:
        return found
    for candidate in MACOS_APP_BINARIES.get(name, []):
        if os.path.isfile(candidate) and os.access(candidate, os.X_OK):
            return candidate
    return ""


def _probe_version(binary_path: str, args) -> str:
    if not args:
        return "available"
    try:
        proc = subprocess.run(
            [binary_path, *args],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            timeout=3.0,
            check=False,
        )
        for line in (proc.stdout or "").splitlines():
            s = line.strip()
            if s:
                return s[:120]
        return f"exit {proc.returncode}"
    except Exception:
        return "installed"


def _read_toml_default_model(path: pathlib.Path) -> str:
    if not path.is_file():
        return ""
    try:
        for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
            s = line.strip()
            if s.startswith("model ") or s.startswith("model="):
                val = s.split("=", 1)[1].strip().strip("\"'")
                if val:
                    return val
    except OSError:
        pass
    return ""


def _load_codex_models_from_disk(json_path: pathlib.Path, config_toml: pathlib.Path):
    default_model = _read_toml_default_model(config_toml)
    if not json_path.is_file():
        if default_model:
            return {
                "default_model": default_model,
                "efforts": ["low", "medium", "high", "xhigh"],
                "models": [{"id": default_model, "label": default_model, "efforts": ["low", "medium", "high", "xhigh"]}],
                "source": "config.toml",
            }
        return None
    try:
        raw = json.loads(json_path.read_text(encoding="utf-8"))
        entries = raw.get("models", raw) if isinstance(raw, dict) else raw
        if not isinstance(entries, list):
            return None
        models = []
        for m in entries:
            if not isinstance(m, dict):
                continue
            if (m.get("visibility") or "list").lower() == "hide":
                continue
            slug = (m.get("slug") or m.get("id") or "").strip()
            if not slug:
                continue
            label = (m.get("display_name") or m.get("name") or slug).strip()
            efforts = []
            for lv in m.get("supported_reasoning_levels") or []:
                ef = lv.get("effort") if isinstance(lv, dict) else str(lv)
                if ef and ef not in efforts:
                    efforts.append(ef)
            if not efforts:
                efforts = ["low", "medium", "high"]
            models.append(
                {
                    "id": slug,
                    "label": label,
                    "efforts": efforts,
                    "defaultEffort": m.get("default_reasoning_level") or "high",
                }
            )
        if not models:
            return None
        if not default_model or not any(x["id"] == default_model for x in models):
            default_model = models[0]["id"]
        all_efforts = []
        for x in models:
            for ef in x["efforts"]:
                if ef not in all_efforts:
                    all_efforts.append(ef)
        return {
            "default_model": default_model,
            "efforts": all_efforts or ["low", "medium", "high"],
            "models": models,
            "source": json_path.name,
        }
    except Exception:
        return None


def _probe_agy_acp_models(agy_bin: str, ark_mode: bool = False):
    """Best-effort live `agy acp` configOptions probe (short timeout so worker boot stays fast)."""
    home = pathlib.Path.home()
    env = os.environ.copy()
    env["PATH"] = _build_extended_path()
    if ark_mode:
        ark_home = home / ".local" / "share" / "agy-ark-home"
        if ark_home.is_dir():
            env["HOME"] = str(ark_home)
    proc = None
    try:
        proc = subprocess.Popen(
            [agy_bin, "acp"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            env=env,
            text=True,
        )

        def _rpc(req_id, method, params, timeout=6.0):
            proc.stdin.write(json.dumps({"jsonrpc": "2.0", "id": req_id, "method": method, "params": params}) + "\n")
            proc.stdin.flush()
            deadline = time.monotonic() + timeout
            while time.monotonic() < deadline:
                line = proc.stdout.readline()
                if not line:
                    return None
                line = line.strip()
                if not line:
                    continue
                try:
                    msg = json.loads(line)
                except Exception:
                    continue
                if msg.get("id") == req_id:
                    return msg.get("result")
            return None

        if not _rpc(1, "initialize", {"protocolVersion": 1, "clientInfo": {"name": "pa-worker", "version": VERSION}}):
            return None
        res = _rpc(2, "session/new", {"cwd": str(home), "mcpServers": []}, timeout=8.0)
        if not isinstance(res, dict):
            return None
        opts = res.get("configOptions") or []
        model_opt = next((o for o in opts if o.get("id") == "model" or o.get("category") == "model"), None)
        if not model_opt:
            return None
        by_base = {}
        order = []
        default_model = ""
        cur_val = str(model_opt.get("currentValue") or "")
        for choice in model_opt.get("options") or []:
            val = str(choice.get("value") or choice.get("id") or "")
            name = str(choice.get("name") or val)
            if not val:
                continue
            parts = val.rsplit("-", 1)
            if len(parts) == 2 and parts[1] in ("low", "medium", "high", "xhigh", "minimal", "max"):
                base_id, eff = parts[0], parts[1]
            else:
                base_id, eff = val, "high"
            clean_label = name
            for suf in (" (Low)", " (Medium)", " (High)", " (XHigh)", " (Minimal)"):
                if clean_label.endswith(suf):
                    clean_label = clean_label[: -len(suf)]
            if base_id not in by_base:
                by_base[base_id] = {"id": base_id, "label": clean_label, "efforts": []}
                order.append(base_id)
            if eff not in by_base[base_id]["efforts"]:
                by_base[base_id]["efforts"].append(eff)
            if val == cur_val:
                default_model = base_id
        models = [by_base[k] for k in order]
        if not models:
            return None
        if not default_model:
            default_model = models[0]["id"]
        all_eff = []
        for m in models:
            for ef in m["efforts"]:
                if ef not in all_eff:
                    all_eff.append(ef)
        return {"default_model": default_model, "efforts": all_eff or ["low", "medium", "high"], "models": models, "source": "acp-live"}
    except Exception:
        return None
    finally:
        if proc is not None:
            try:
                proc.terminate()
                proc.wait(timeout=2)
            except Exception:
                try:
                    proc.kill()
                except Exception:
                    pass


def _ark_proxy_ok() -> bool:
    tok_file = pathlib.Path.home() / ".config" / "antigravity-ark" / "local_token.json"
    if not tok_file.is_file():
        return False
    try:
        tok = json.loads(tok_file.read_text(encoding="utf-8")).get("local_token", "")
        if not tok:
            return False
        req = urllib.request.Request("http://127.0.0.1:18750/v1beta/models", headers={"x-goog-api-key": tok})
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        with opener.open(req, timeout=1.0) as resp:
            return resp.status == 200
    except Exception:
        return False


def scan_ai_clis(search_path: str, probe_acp: bool = False) -> dict:
    """Auto-discover installed AI CLIs and load their real local config/models."""
    home = pathlib.Path.home()
    clis = {}

    # 1. Antigravity (Official OAuth)
    agy_bin = _find_binary("agy", search_path)
    if agy_bin:
        base = dict(AI_CLI_DEFAULTS["agy"])
        probed = _probe_agy_acp_models(agy_bin, ark_mode=False) if probe_acp else None
        if probed:
            base["default_model"] = probed["default_model"]
            base["efforts"] = probed["efforts"]
            base["models"] = probed["models"]
            base["catalog_source"] = probed["source"]
        else:
            base["catalog_source"] = "default"
        clis["agy"] = {
            "id": "agy",
            **base,
            "ok": True,
            "installed": True,
            "configured": (home / ".gemini").exists(),
            "binary": agy_bin,
            "version": _probe_version(agy_bin, ["--version"]),
            "detail": "OAuth ACP",
        }

        # 2. Antigravity · Ark (only if Ark proxy config exists on this machine)
        ark_tok = home / ".config" / "antigravity-ark" / "local_token.json"
        ark_home = home / ".local" / "share" / "agy-ark-home"
        if ark_tok.is_file() or ark_home.is_dir():
            ark_base = dict(AI_CLI_DEFAULTS["agy-ark"])
            ark_ok = _ark_proxy_ok()
            probed_ark = _probe_agy_acp_models(agy_bin, ark_mode=True) if (probe_acp and ark_ok) else None
            if probed_ark:
                ark_base["default_model"] = probed_ark["default_model"]
                ark_base["efforts"] = probed_ark["efforts"]
                ark_base["models"] = probed_ark["models"]
                ark_base["catalog_source"] = probed_ark["source"]
            else:
                ark_base["catalog_source"] = "default"
            clis["agy-ark"] = {
                "id": "agy-ark",
                **ark_base,
                "ok": ark_ok,
                "installed": True,
                "configured": ark_tok.is_file(),
                "binary": agy_bin,
                "version": clis["agy"]["version"],
                "detail": "127.0.0.1:18750",
            }

    # 3. Codex (~/.codex)
    codex_bin = _find_binary("codex", search_path)
    if codex_bin:
        codex_dir = home / ".codex"
        loaded = _load_codex_models_from_disk(codex_dir / "models_cache.json", codex_dir / "config.toml")
        cbase = dict(AI_CLI_DEFAULTS["codex"])
        if loaded:
            cbase["default_model"] = loaded["default_model"]
            cbase["efforts"] = loaded["efforts"]
            cbase["models"] = loaded["models"]
            cbase["catalog_source"] = loaded["source"]
        else:
            cbase["catalog_source"] = "default"
        ver = _probe_version(codex_bin, ["--version"])
        clis["codex"] = {
            "id": "codex",
            **cbase,
            "ok": (codex_dir / "auth.json").is_file() or (codex_dir / "config.toml").is_file() or True,
            "installed": True,
            "configured": (codex_dir / "auth.json").is_file() or (codex_dir / "config.toml").is_file(),
            "binary": codex_bin,
            "version": ver,
            "detail": "~/.codex",
        }

        # 4. Codex · Ark (only if ~/.codex-ark exists on this machine)
        codex_ark_dir = home / ".codex-ark"
        if codex_ark_dir.is_dir():
            loaded_ark = _load_codex_models_from_disk(codex_ark_dir / "models.json", codex_ark_dir / "config.toml")
            cabase = dict(AI_CLI_DEFAULTS["codex-ark"])
            if loaded_ark:
                cabase["default_model"] = loaded_ark["default_model"]
                cabase["efforts"] = loaded_ark["efforts"]
                cabase["models"] = loaded_ark["models"]
                cabase["catalog_source"] = loaded_ark["source"]
            else:
                cabase["catalog_source"] = "default"
            clis["codex-ark"] = {
                "id": "codex-ark",
                **cabase,
                "ok": (codex_ark_dir / "config.toml").is_file(),
                "installed": True,
                "configured": (codex_ark_dir / "config.toml").is_file(),
                "binary": codex_bin,
                "version": ver,
                "detail": "~/.codex-ark",
            }

    # 5. Claude Code CLI (if installed)
    claude_bin = _find_binary("claude", search_path)
    if claude_bin:
        clbase = dict(AI_CLI_DEFAULTS["claude"])
        clbase["catalog_source"] = "default"
        clis["claude"] = {
            "id": "claude",
            **clbase,
            "ok": True,
            "installed": True,
            "configured": (home / ".claude").exists() or (home / ".claude.json").is_file(),
            "binary": claude_bin,
            "version": _probe_version(claude_bin, ["--version"]),
            "detail": "Claude Code",
        }

    return clis


def _detect_memory_gb() -> float:
    sys_name = platform.system()
    try:
        if sys_name == "Darwin":
            out = subprocess.check_output(["sysctl", "-n", "hw.memsize"], text=True, timeout=2.0).strip()
            return round(int(out) / (1024 ** 3), 1)
        if os.path.isfile("/proc/meminfo"):
            for line in pathlib.Path("/proc/meminfo").read_text(encoding="utf-8", errors="ignore").splitlines():
                if line.startswith("MemTotal:"):
                    kb = int(line.split()[1])
                    return round(kb / (1024 ** 2), 1)
    except Exception:
        pass
    return 0.0


def _detect_gpu_hint() -> str:
    sys_name = platform.system()
    try:
        if sys_name == "Darwin":
            out = subprocess.check_output(
                ["system_profiler", "SPDisplaysDataType"],
                text=True,
                stderr=subprocess.DEVNULL,
                timeout=3.5,
            )
            models = []
            for line in out.splitlines():
                s = line.strip()
                if s.startswith("Chipset Model:") or s.startswith("Total Number of Cores:"):
                    models.append(s.split(":", 1)[1].strip())
            if models:
                return " · ".join(models[:2])[:120]
        else:
            nvidia = shutil.which("nvidia-smi")
            if nvidia:
                out = subprocess.check_output(
                    [nvidia, "--query-gpu=name", "--format=csv,noheader"],
                    text=True,
                    stderr=subprocess.DEVNULL,
                    timeout=2.0,
                ).strip()
                if out:
                    return out.splitlines()[0][:120]
    except Exception:
        pass
    return ""


def _detect_os_version() -> str:
    if platform.system() == "Darwin":
        try:
            ver = subprocess.check_output(["sw_vers", "-productVersion"], text=True, timeout=2.0).strip()
            return f"macOS {ver}"
        except Exception:
            pass
    return f"{platform.system()} {platform.release()}"


def scan_capabilities(policy: str, allowed_cmds: set, allowed_roots: list, probe_acp: bool = False) -> dict:
    search_path = _build_extended_path()
    tools = {}
    for name, cat, ver_args in SCAN_TOOL_SPECS:
        bp = _find_binary(name, search_path)
        if bp:
            tools[name] = {
                "ok": True,
                "path": bp,
                "category": cat,
                "version": _probe_version(bp, ver_args),
            }
    clis = scan_ai_clis(search_path, probe_acp=probe_acp)
    return {
        "worker_version": VERSION,
        "os": platform.system(),
        "os_version": _detect_os_version(),
        "arch": platform.machine(),
        "hostname": socket.gethostname(),
        "cpu_count": os.cpu_count() or 0,
        "memory_gb": _detect_memory_gb(),
        "gpu": _detect_gpu_hint(),
        "home_dir": str(pathlib.Path.home()),
        "cwd": os.getcwd(),
        "policy": policy,
        "allowed_cmds": sorted(allowed_cmds) if policy == "allowlist" else [],
        "allowed_roots": [str(r) for r in allowed_roots],
        "tools": tools,
        "clis": clis,
    }


# ---------- Local Native History Discovery & Parsing (Bidirectional Sync) ----------
_USER_REQ_RE = re.compile(r"<USER_REQUEST>\s*([\s\S]*?)\s*</USER_REQUEST>", re.IGNORECASE)
_STRIP_XML_RE = re.compile(
    r"<(?:ADDITIONAL_METADATA|USER_SETTINGS_CHANGE|SYSTEM_MESSAGE|EPHEMERAL_MESSAGE|shared_compiled_wiki|environment_context|permissions|collaboration_mode|user_instructions|turn_aborted|dot_protocol|dot_world_state)\b[^>]*>[\s\S]*?</(?:ADDITIONAL_METADATA|USER_SETTINGS_CHANGE|SYSTEM_MESSAGE|EPHEMERAL_MESSAGE|shared_compiled_wiki|environment_context|permissions|collaboration_mode|user_instructions|turn_aborted|dot_protocol|dot_world_state)>",
    re.IGNORECASE,
)


def _clean_hist_user_text(raw: str) -> str:
    if not raw:
        return ""
    s = str(raw).strip()
    m = _USER_REQ_RE.search(s)
    if m:
        s = m.group(1).strip()
    s = _STRIP_XML_RE.sub("", s).strip()
    if "\n---\n用户消息：\n" in s:
        s = s.split("\n---\n用户消息：\n", 1)[1].strip()
    elif s.startswith("---\n用户消息：\n"):
        s = s[len("---\n用户消息：\n") :].strip()
    s = re.sub(r"^The following is a <SYSTEM_MESSAGE>[\s\S]*$", "", s).strip()
    return s


def _parse_hist_ts(raw) -> float:
    if raw is None or raw == "":
        return 0.0
    if isinstance(raw, (int, float)):
        val = float(raw)
        return val / 1000.0 if val > 1e12 else val
    s = str(raw).strip()
    try:
        return float(s)
    except ValueError:
        pass
    try:
        s = s.replace(" ", "T")
        if "." in s:
            head, tail = s.split(".", 1)
            tz_idx = max(tail.find("+"), tail.find("-"), tail.find("Z"))
            if tz_idx > 0:
                s = f"{head}.{tail[:tz_idx][:6]}{tail[tz_idx:]}"
        s = s.replace("Z", "+00:00")
        return datetime.datetime.fromisoformat(s).timestamp()
    except Exception:
        return 0.0


def _extract_hist_text(content) -> str:
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        out = []
        for it in content:
            if isinstance(it, str):
                out.append(it)
            elif isinstance(it, dict):
                t = it.get("text") or it.get("input_text") or it.get("output_text") or ""
                if t:
                    out.append(str(t))
        return "\n".join(out)
    if isinstance(content, dict):
        return str(content.get("text") or "")
    return ""


def _infer_hist_purpose(title: str, cwd: str = "") -> str:
    t = (title or "").lower()
    c = (cwd or "").lower()
    if "botmux" in t or "botmux" in c:
        return "Botmux"
    if any(k in t for k in ("debug", "bug", "error", "fix", "排查", "失败", "超时", "报错", "异常")):
        return "问题排查"
    if any(k in t for k in ("review", "mr", "pr", "diff", "评审", "审计")):
        return "代码评审"
    if any(k in t for k in ("调研", "研究", "论文", "paper", "research", "分析", "评估")):
        return "调研分析"
    if any(k in t for k in ("文档", "整理", "纪要", "飞书", "doc", "readme", "wiki", "报告")):
        return "文档与纪要"
    if any(k in t for k in ("巡检", "监控", "watcher", "cron", "radar")):
        return "自动化巡检"
    return "开发实现"


def _hist_paths_for_cli(base_cli: str):
    home = pathlib.Path.home()
    if base_cli == "codex":
        return {"kind": "codex", "db": home / ".codex" / "state_5.sqlite", "sessions": home / ".codex" / "sessions"}
    if base_cli == "codex-ark":
        return {"kind": "codex", "db": home / ".codex-ark" / "state_5.sqlite", "sessions": home / ".codex-ark" / "sessions"}
    if base_cli == "agy":
        return {
            "kind": "agy",
            "db": home / ".gemini" / "antigravity-cli" / "conversation_summaries.db",
            "brain": home / ".gemini" / "antigravity-cli" / "brain",
        }
    if base_cli == "agy-ark":
        base = home / ".local" / "share" / "agy-ark-home" / ".gemini" / "antigravity-cli"
        return {"kind": "agy", "db": base / "conversation_summaries.db", "brain": base / "brain"}
    return None


def _list_local_cli_history(base_cli: str, limit: int = 30) -> list:
    cfg = _hist_paths_for_cli(base_cli)
    if not cfg or not cfg["db"].is_file():
        return []
    home_str = str(pathlib.Path.home())
    out = []

    if cfg["kind"] == "codex":
        try:
            conn = sqlite3.connect(f"file:{cfg['db']}?mode=ro", uri=True)
            conn.row_factory = sqlite3.Row
            tcols = {r[1] for r in conn.execute("PRAGMA table_info(threads)").fetchall()}
            tables = {r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()}
            has_recency = "recency_at" in tcols
            has_pid = "project_id" in tcols
            has_name = "name" in tcols
            has_preview = "preview" in tcols
            ts_expr = "CASE WHEN recency_at > 0 THEN recency_at ELSE updated_at END" if has_recency else "updated_at"
            pid_sel = ", project_id" if has_pid else ", '' AS project_id"
            name_sel = ", name" if has_name else ", '' AS name"
            preview_sel = ", preview" if has_preview else ", '' AS preview"
            where_parts = ["archived = 0"]
            if "source" in tcols:
                # Hide Codex internal subagents (e.g. Guardian auto-review `{"subagent":{"other":"guardian"}}`)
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
                       {ts_expr} AS effective_ts, created_at{pid_sel}{name_sel}{preview_sel}
                FROM threads
                WHERE {where_sql}
                ORDER BY effective_ts DESC
                LIMIT ?
                """,
                (max(1, min(int(limit), 100)),),
            ).fetchall()
            conn.close()
            for r in rows:
                cand_name = (r["name"] or "").strip()
                cand_title = (r["title"] or "").strip()
                cand_preview = (r["preview"] or "").strip()
                cand_first = (r["first_user_message"] or "").strip()
                if cand_name.lower() == "guardian review" or cand_title.lower() == "guardian review":
                    continue
                # Prefer Codex Desktop's clean summarized `name`; skip raw injected annotation/file headers
                def _pick_clean_title(*cands):
                    for c in cands:
                        s = (c or "").strip()
                        if not s:
                            continue
                        first_ln = s.splitlines()[0].strip()
                        if (
                            first_ln.startswith("# Response annotations")
                            or first_ln.startswith("# Files mentioned")
                            or first_ln.startswith("# AGENTS.md")
                            or first_ln.startswith("<environment_context>")
                            or first_ln.startswith("<INSTRUCTIONS>")
                            or first_ln.startswith("TRANSCRIPT DELTA")
                        ):
                            continue
                        return first_ln
                    return ""
                title = (_pick_clean_title(cand_name, cand_preview, cand_title, cand_first) or "Codex Session")[:80]
                cwd = r["cwd"] or home_str
                eff_ts = _parse_hist_ts(r["effective_ts"])
                pname = proj_map.get(r["project_id"] or "") or ""
                if not pname and cwd not in (home_str, "~", "/"):
                    pname = pathlib.Path(cwd).name
                out.append(
                    {
                        "cli": base_cli,
                        "external_session_id": r["id"],
                        "title": title,
                        "cwd": cwd,
                        "project_name": pname,
                        "project_prefix": "",
                        "purpose": _infer_hist_purpose(title, cwd),
                        "model_id": r["model"] or "",
                        "thought_level": r["reasoning_effort"] or "high",
                        "updated_at": eff_ts,
                        "created_at": _parse_hist_ts(r["created_at"]) or eff_ts,
                        "status": "done",
                    }
                )
        except Exception as exc:
            LOG.warning("Failed listing local %s history: %s", base_cli, exc)

    elif cfg["kind"] == "agy":
        try:
            conn = sqlite3.connect(f"file:{cfg['db']}?mode=ro", uri=True)
            conn.row_factory = sqlite3.Row
            cols = {r[1] for r in conn.execute("PRAGMA table_info(conversation_summaries)").fetchall()}
            where = "WHERE non_top_level = 0" if "non_top_level" in cols else ""
            rows = conn.execute(
                f"""
                SELECT conversation_id, title, preview, last_modified_time, workspace_uris, status
                FROM conversation_summaries
                {where}
                ORDER BY last_modified_time DESC
                LIMIT ?
                """,
                (max(1, min(int(limit), 100)),),
            ).fetchall()
            conn.close()
            for r in rows:
                cid = r["conversation_id"]
                raw_t = (r["title"] or r["preview"] or "Antigravity Session").strip()
                title = (raw_t.splitlines()[0] if raw_t else "Antigravity Session")[:80]
                cwd = home_str
                try:
                    uris = json.loads(r["workspace_uris"] or "[]")
                    if isinstance(uris, list) and uris:
                        u = str(uris[0])
                        cwd = urllib.parse.unquote(urllib.parse.urlparse(u).path or home_str) if u.startswith("file://") else u
                except Exception:
                    pass
                ts = _parse_hist_ts(r["last_modified_time"])
                st = "running" if "RUNNING" in str(r["status"] or "").upper() else "done"
                pname = pathlib.Path(cwd).name if cwd not in (home_str, "~", "/") else ""
                out.append(
                    {
                        "cli": base_cli,
                        "external_session_id": cid,
                        "title": title,
                        "cwd": cwd,
                        "project_name": pname,
                        "project_prefix": "",
                        "purpose": _infer_hist_purpose(title, cwd),
                        "model_id": "gemini-4-neon",
                        "thought_level": "high",
                        "updated_at": ts,
                        "created_at": ts,
                        "status": st,
                    }
                )
        except Exception as exc:
            LOG.warning("Failed listing local %s history: %s", base_cli, exc)

    return out


def _resolve_local_transcript_file(base_cli: str, sid: str):
    cfg = _hist_paths_for_cli(base_cli)
    if not cfg or not sid:
        return None
    if cfg["kind"] == "codex":
        if cfg["db"].is_file():
            try:
                conn = sqlite3.connect(f"file:{cfg['db']}?mode=ro", uri=True)
                row = conn.execute("SELECT rollout_path FROM threads WHERE id = ?", (sid,)).fetchone()
                conn.close()
                if row and row[0]:
                    p = pathlib.Path(row[0])
                    if p.is_file():
                        return p
            except Exception:
                pass
        sess_dir = cfg.get("sessions")
        if sess_dir and sess_dir.is_dir():
            matches = glob.glob(str(sess_dir / "**" / f"*{sid}*.jsonl"), recursive=True)
            if matches:
                return pathlib.Path(matches[0])
        return None
    if cfg["kind"] == "agy":
        brain = cfg.get("brain")
        if not brain:
            return None
        log_dir = brain / sid / ".system_generated" / "logs"
        full_p = log_dir / "transcript_full.jsonl"
        compact_p = log_dir / "transcript.jsonl"
        try:
            if full_p.is_file() and full_p.stat().st_size <= 8 * 1024 * 1024:
                return full_p
        except OSError:
            pass
        if compact_p.is_file():
            return compact_p
    return None


def _parse_local_codex_rollout(path_obj: pathlib.Path) -> list:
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
            s = line.strip()
            if not s:
                continue
            try:
                obj = json.loads(s)
            except ValueError:
                continue
            ts = _parse_hist_ts(obj.get("timestamp"))
            if obj.get("type") != "response_item":
                continue
            payload = obj.get("payload") if isinstance(obj.get("payload"), dict) else {}
            ptype = payload.get("type")
            if ptype == "message":
                role = payload.get("role")
                txt = _extract_hist_text(payload.get("content")).strip()
                if not txt:
                    continue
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
                if role == "user" and txt.startswith("<send_user_message_question_reply>"):
                    inner = re.sub(r"</?send_user_message_question_reply>", "", txt).strip()
                    formatted_ans = []
                    try:
                        arr = json.loads(inner)
                        if isinstance(arr, list):
                            for it in arr:
                                if not isinstance(it, dict):
                                    continue
                                q = str(it.get("question") or "").strip()
                                a = it.get("answer") or it.get("answers") or it.get("selected") or ""
                                if isinstance(a, list):
                                    a = " / ".join(str(x) for x in a if x)
                                if a:
                                    formatted_ans.append(f"回答（{q[:32]}）：{a}" if q else f"回答：{a}")
                    except Exception:
                        pass
                    txt = "\n".join(formatted_ans).strip() if formatted_ans else ""
                    if not txt:
                        continue
                if role == "user":
                    cleaned = _clean_hist_user_text(txt)
                    if not cleaned:
                        continue
                    flush_asst()
                    msgs.append({"role": "user", "blocks": [{"type": "text", "text": cleaned}], "created_at": ts})
                elif role == "assistant":
                    cur_asst_ts = ts or cur_asst_ts
                    cur_asst_blocks.append({"type": "text", "text": txt})
            elif ptype == "reasoning":
                summary = payload.get("summary") or []
                stxt = "\n".join(x.get("text", "") for x in summary if isinstance(x, dict) and x.get("text")).strip()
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


def _parse_local_agy_transcript(path_obj: pathlib.Path) -> list:
    msgs = []
    cur_asst_blocks = []
    cur_asst_ts = 0.0

    def flush_asst():
        nonlocal cur_asst_blocks, cur_asst_ts
        if cur_asst_blocks:
            msgs.append({"role": "assistant", "blocks": cur_asst_blocks, "created_at": cur_asst_ts})
            cur_asst_blocks = []
            cur_asst_ts = 0.0

    try:
        for line in path_obj.read_text(encoding="utf-8", errors="replace").splitlines():
            s = line.strip()
            if not s:
                continue
            try:
                obj = json.loads(s)
            except ValueError:
                continue
            ts = _parse_hist_ts(obj.get("created_at") or obj.get("timestamp"))
            etype = (obj.get("type") or obj.get("role") or "").upper()
            if etype in ("USER_INPUT", "USER"):
                raw_txt = _extract_hist_text(obj.get("content") or obj.get("text") or obj.get("message"))
                cleaned = _clean_hist_user_text(raw_txt)
                if not cleaned:
                    continue
                flush_asst()
                msgs.append({"role": "user", "blocks": [{"type": "text", "text": cleaned}], "created_at": ts})
            elif etype in ("PLANNER_RESPONSE", "ASSISTANT", "MODEL", "AGENT"):
                cur_asst_ts = ts or cur_asst_ts
                thought = obj.get("thinking") or obj.get("thought") or ""
                if thought:
                    cur_asst_blocks.append({"type": "thought", "text": str(thought)})
                for tc in obj.get("tool_calls") or []:
                    if isinstance(tc, dict):
                        name = tc.get("name") or "tool"
                        cur_asst_blocks.append(
                            {
                                "type": "tool",
                                "toolCallId": tc.get("id") or "",
                                "name": name,
                                "title": tc.get("title") or name,
                                "kind": "execute" if "command" in name else "other",
                                "status": "completed",
                                "args": tc.get("args") or {},
                                "output": "",
                            }
                        )
                resp_txt = _extract_hist_text(obj.get("content") or obj.get("response") or obj.get("text")).strip()
                if resp_txt:
                    cur_asst_blocks.append({"type": "text", "text": resp_txt})
            elif etype == "GENERIC":
                out_txt = _extract_hist_text(obj.get("content")).strip()
                if out_txt and cur_asst_blocks:
                    for b in reversed(cur_asst_blocks):
                        if b.get("type") == "tool" and not b.get("output"):
                            b["output"] = out_txt[:3000]
                            break
        flush_asst()
    except Exception as exc:
        LOG.warning("Failed parsing agy transcript %s: %s", path_obj, exc)
    return msgs[-120:]


def _load_local_history_messages(base_cli: str, sid: str, prev_sig=None) -> dict:
    p = _resolve_local_transcript_file(base_cli, sid)
    if not p:
        return {"changed": False, "sig": None, "running": False, "messages": []}
    try:
        st = p.stat()
        sig = [st.st_mtime_ns, st.st_size]
        age = time.time() - st.st_mtime
    except OSError:
        return {"changed": False, "sig": None, "running": False, "messages": []}

    if isinstance(prev_sig, (list, tuple)) and list(prev_sig) == sig:
        return {"changed": False, "sig": sig, "running": bool(age <= 10.0), "messages": []}

    cfg = _hist_paths_for_cli(base_cli) or {}
    if cfg.get("kind") == "codex":
        msgs = _parse_local_codex_rollout(p)
    elif cfg.get("kind") == "agy":
        msgs = _parse_local_agy_transcript(p)
    else:
        msgs = []

    running = False
    if age <= 15.0 and msgs:
        last = msgs[-1]
        if last.get("role") == "user":
            running = True
        else:
            blocks = last.get("blocks") or []
            if blocks and blocks[-1].get("type") in ("thought", "tool", "steps"):
                running = True
    return {"changed": True, "sig": sig, "running": running, "messages": msgs}


# ---------- Worker Engine ----------
class WorkerDaemon:
    def __init__(
        self,
        server_url: str,
        token: str,
        name: str = "",
        policy: str = "allowlist",
        extra_allow=None,
        allowed_roots=None,
        insecure: bool = False,
        probe_acp: bool = False,
        state_dir: pathlib.Path = DEFAULT_STATE_DIR,
    ):
        self.server_url = server_url.rstrip("/")
        self.token = token.strip()
        self.name = name.strip() or socket.gethostname()
        self.policy = policy if policy in ("allowlist", "prompt", "full") else "allowlist"
        self.allowed_cmds = set(DEFAULT_ALLOWLIST_CMDS)
        for item in (extra_allow or []):
            for tok in str(item).split(","):
                t = tok.strip()
                if t:
                    self.allowed_cmds.add(t)
        self.allowed_roots = [pathlib.Path(r).expanduser().resolve() for r in (allowed_roots or [])]
        self.insecure = insecure
        self.probe_acp = probe_acp
        self.state_dir = pathlib.Path(state_dir)
        self.state_dir.mkdir(parents=True, exist_ok=True)
        self.audit_path = self.state_dir / "audit.jsonl"

        self._stop = threading.Event()
        self._ws = None
        self._active_procs = {}  # job_id -> subprocess.Popen
        self._proc_lock = threading.Lock()
        self._caps = scan_capabilities(self.policy, self.allowed_cmds, self.allowed_roots, probe_acp=probe_acp)

    def _ws_url(self) -> str:
        u = self.server_url
        if u.startswith("https://"):
            base = "wss://" + u[len("https://") :]
        elif u.startswith("http://"):
            base = "ws://" + u[len("http://") :]
        elif u.startswith("ws://") or u.startswith("wss://"):
            base = u
        else:
            base = "ws://" + u
        if not base.endswith("/ws/worker"):
            base = base.rstrip("/") + "/ws/worker"
        return base

    def _audit(self, entry: dict):
        try:
            rec = {"ts": time.time(), "iso": time.strftime("%Y-%m-%dT%H:%M:%S%z"), **entry}
            with open(self.audit_path, "a", encoding="utf-8") as f:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        except Exception:
            pass

    def _check_path_allowed(self, raw_path: str) -> pathlib.Path:
        p = pathlib.Path(os.path.expanduser(raw_path or str(pathlib.Path.home()))).resolve()
        if not self.allowed_roots:
            return p
        for root in self.allowed_roots:
            try:
                p.relative_to(root)
                return p
            except ValueError:
                continue
        raise PermissionError(f"Path '{p}' is outside allowed roots: {[str(r) for r in self.allowed_roots]}")

    def _resolve_cli_cwd(self, raw_cwd: str) -> pathlib.Path:
        """Resolve working directory for remote CLI turns; gracefully fall back to $HOME if a Master path doesn't exist locally."""
        home = pathlib.Path.home().resolve()
        cand = (raw_cwd or "").strip()
        if cand:
            try:
                p = pathlib.Path(os.path.expanduser(cand)).resolve()
                if p.is_dir():
                    return self._check_path_allowed(str(p))
            except PermissionError:
                raise
            except Exception:
                pass
        return self._check_path_allowed(str(home))

    def _resolve_executable(self, exe: str) -> str:
        if os.path.sep in exe:
            return exe
        tools = self._caps.get("tools") or {}
        if exe in tools and tools[exe].get("path"):
            return tools[exe]["path"]
        found = _find_binary(exe, _build_extended_path())
        return found or exe

    def _ask_macos_confirmation(self, summary: str) -> bool:
        if platform.system() != "Darwin" or not shutil.which("osascript"):
            LOG.warning("Prompt policy requested on non-macOS host; denying by default: %s", summary)
            return False
        safe_msg = summary.replace("\\", "\\\\").replace('"', '\\"')[:400]
        script = (
            f'display dialog "Personal Agent 请求在本机执行：\n\n{safe_msg}" '
            f'with title "Personal Agent Worker 审批" '
            f'buttons {{"拒绝", "允许执行"}} default button "拒绝" giving up after 60'
        )
        try:
            proc = subprocess.run(
                ["osascript", "-e", script],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                timeout=65,
                check=False,
            )
            return proc.returncode == 0 and "允许执行" in (proc.stdout or "")
        except Exception:
            return False

    def _authorize_exec(self, argv, shell_cmd, use_shell) -> tuple:
        if self.policy == "full":
            return True, ""
        if use_shell:
            if self.policy == "allowlist":
                return False, "Shell execution is disabled under policy=allowlist; pass argv list or restart worker with --policy prompt/full"
            if self.policy == "prompt":
                ok = self._ask_macos_confirmation(f"[shell] {shell_cmd}")
                return (True, "") if ok else (False, "User rejected command in macOS confirmation dialog")
        if not argv:
            return False, "Empty argv"
        cmd_base = os.path.basename(str(argv[0]))
        if self.policy == "allowlist":
            if cmd_base not in self.allowed_cmds:
                return (
                    False,
                    f"Command '{cmd_base}' is not in worker allowlist. Start worker with --allow {cmd_base} or --policy prompt/full.",
                )
            return True, ""
        if self.policy == "prompt":
            if cmd_base in PROMPT_READONLY_CMDS:
                return True, ""
            preview = " ".join(str(x) for x in argv)
            ok = self._ask_macos_confirmation(preview)
            return (True, "") if ok else (False, "User rejected command in macOS confirmation dialog")
        return False, f"Unknown policy: {self.policy}"

    def _safe_send(self, ws: SimpleWebSocketClient, obj: dict):
        try:
            ws.send_json(obj)
        except Exception:
            pass

    def _run_job_thread(self, ws: SimpleWebSocketClient, msg: dict):
        job_id = str(msg.get("job_id") or "")
        kind = str(msg.get("kind") or "exec")
        payload = msg.get("payload") if isinstance(msg.get("payload"), dict) else {}
        t0 = time.monotonic()

        try:
            if kind == "rescan":
                probe = bool(payload.get("probe_acp", self.probe_acp))
                self._caps = scan_capabilities(self.policy, self.allowed_cmds, self.allowed_roots, probe_acp=probe)
                dur = int((time.monotonic() - t0) * 1000)
                self._audit({"job_id": job_id, "kind": "rescan", "status": "done", "duration_ms": dur})
                self._safe_send(
                    ws,
                    {
                        "type": "capabilities",
                        "job_id": job_id,
                        "policy": self.policy,
                        "capabilities": self._caps,
                        "duration_ms": dur,
                    },
                )
                return

            if kind == "cli_turn":
                self._execute_cli_turn_job(ws, job_id, payload, t0)
                return

            if kind == "history_list":
                limit_per_cli = max(1, min(int(payload.get("limit_per_cli") or 30), 100))
                req_clis = payload.get("clis")
                if not isinstance(req_clis, list) or not req_clis:
                    req_clis = [c for c in ("codex", "codex-ark", "agy", "agy-ark") if c in (self._caps.get("clis") or {})]
                all_threads = []
                for bc in req_clis:
                    all_threads.extend(_list_local_cli_history(str(bc), limit=limit_per_cli))
                dur = int((time.monotonic() - t0) * 1000)
                self._safe_send(
                    ws,
                    {
                        "type": "job_result",
                        "job_id": job_id,
                        "status": "done",
                        "exit_code": 0,
                        "stdout": "",
                        "stderr": "",
                        "error": "",
                        "threads": all_threads,
                        "duration_ms": dur,
                    },
                )
                return

            if kind == "history_messages":
                base_cli = str(payload.get("cli") or "").strip().lower()
                ext_sid = str(payload.get("external_session_id") or "").strip()
                prev_sig = payload.get("prev_sig")
                res = _load_local_history_messages(base_cli, ext_sid, prev_sig=prev_sig)
                dur = int((time.monotonic() - t0) * 1000)
                self._safe_send(
                    ws,
                    {
                        "type": "job_result",
                        "job_id": job_id,
                        "status": "done",
                        "exit_code": 0,
                        "stdout": "",
                        "stderr": "",
                        "error": "",
                        "history": res,
                        "duration_ms": dur,
                    },
                )
                return

            if kind == "file_read":
                raw_path = str(payload.get("path") or "")
                target = self._check_path_allowed(raw_path)
                if not target.is_file():
                    raise FileNotFoundError(f"File not found: {target}")
                size = target.stat().st_size
                if size > MAX_FILE_BYTES:
                    raise ValueError(f"File too large ({size} bytes > {MAX_FILE_BYTES} bytes limit)")
                data = target.read_bytes()
                b64 = base64.b64encode(data).decode("ascii")
                dur = int((time.monotonic() - t0) * 1000)
                self._audit({"job_id": job_id, "kind": "file_read", "path": str(target), "size": size, "status": "done"})
                self._safe_send(
                    ws,
                    {
                        "type": "job_result",
                        "job_id": job_id,
                        "status": "done",
                        "exit_code": 0,
                        "stdout": f"Read {size} bytes from {target}",
                        "stderr": "",
                        "path": str(target),
                        "size_bytes": size,
                        "content_b64": b64,
                        "duration_ms": dur,
                    },
                )
                return

            if kind == "file_write":
                raw_path = str(payload.get("path") or "")
                b64 = str(payload.get("content_b64") or "")
                target = self._check_path_allowed(raw_path)
                raw = base64.b64decode(b64.encode("ascii"))
                if len(raw) > MAX_FILE_BYTES:
                    raise ValueError(f"Payload too large ({len(raw)} bytes > {MAX_FILE_BYTES} bytes limit)")
                if self.policy == "prompt":
                    if not self._ask_macos_confirmation(f"[file_write] {target} ({len(raw)} bytes)"):
                        self._audit({"job_id": job_id, "kind": "file_write", "path": str(target), "status": "denied"})
                        self._safe_send(
                            ws,
                            {
                                "type": "job_result",
                                "job_id": job_id,
                                "status": "denied",
                                "exit_code": None,
                                "error": "User rejected file write in macOS dialog",
                                "duration_ms": int((time.monotonic() - t0) * 1000),
                            },
                        )
                        return
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(raw)
                dur = int((time.monotonic() - t0) * 1000)
                self._audit({"job_id": job_id, "kind": "file_write", "path": str(target), "size": len(raw), "status": "done"})
                self._safe_send(
                    ws,
                    {
                        "type": "job_result",
                        "job_id": job_id,
                        "status": "done",
                        "exit_code": 0,
                        "stdout": f"Wrote {len(raw)} bytes to {target}",
                        "stderr": "",
                        "path": str(target),
                        "size_bytes": len(raw),
                        "duration_ms": dur,
                    },
                )
                return

            if kind == "exec":
                self._execute_command_job(ws, job_id, payload, t0)
                return

            raise ValueError(f"Unsupported job kind: {kind}")

        except PermissionError as exc:
            dur = int((time.monotonic() - t0) * 1000)
            self._audit({"job_id": job_id, "kind": kind, "status": "denied", "error": str(exc)})
            self._safe_send(
                ws,
                {
                    "type": "job_result",
                    "job_id": job_id,
                    "status": "denied",
                    "exit_code": None,
                    "stdout": "",
                    "stderr": "",
                    "error": str(exc),
                    "duration_ms": dur,
                },
            )
        except Exception as exc:
            dur = int((time.monotonic() - t0) * 1000)
            self._audit({"job_id": job_id, "kind": kind, "status": "error", "error": str(exc)})
            self._safe_send(
                ws,
                {
                    "type": "job_result",
                    "job_id": job_id,
                    "status": "error",
                    "exit_code": None,
                    "stdout": "",
                    "stderr": "",
                    "error": str(exc),
                    "duration_ms": dur,
                },
            )

    # ---------- Multi-Turn Remote AI CLI Execution (`cli_turn`) ----------
    def _emit_cli_event(self, ws: SimpleWebSocketClient, job_id: str, event: dict):
        self._safe_send(ws, {"type": "cli_event", "job_id": job_id, "event": event})

    def _execute_cli_turn_job(self, ws: SimpleWebSocketClient, job_id: str, payload: dict, t0: float):
        base_cli = str(payload.get("cli") or "").strip().lower()
        prompt = str(payload.get("prompt") or "")
        model_id = str(payload.get("model_id") or "").strip()
        effort = str(payload.get("thought_level") or "high").strip().lower()
        permission_mode = str(payload.get("permission_mode") or "auto").strip().lower()
        session_id = str(payload.get("session_id") or "").strip()
        images = payload.get("images") if isinstance(payload.get("images"), list) else []
        timeout = max(30.0, min(float(payload.get("timeout") or 900.0), 3600.0))

        clis = self._caps.get("clis") or {}
        cli_info = clis.get(base_cli)
        if not cli_info or not cli_info.get("binary"):
            raise RuntimeError(f"CLI '{base_cli}' is not installed on this worker ({self.name})")

        ok, reason = self._authorize_exec([base_cli, f"prompt({len(prompt)} chars)"], "", False)
        if not ok:
            dur = int((time.monotonic() - t0) * 1000)
            self._audit({"job_id": job_id, "kind": "cli_turn", "cli": base_cli, "status": "denied", "error": reason})
            self._safe_send(
                ws,
                {"type": "job_result", "job_id": job_id, "status": "denied", "exit_code": None, "error": reason, "duration_ms": dur},
            )
            return

        cwd_path = self._resolve_cli_cwd(str(payload.get("cwd") or ""))
        self._safe_send(ws, {"type": "job_started", "job_id": job_id})
        LOG.info("CLI turn %s starting: cli=%s model=%s cwd=%s", job_id, base_cli, model_id or "default", cwd_path)

        if base_cli in ("codex", "codex-ark"):
            self._run_local_codex_turn(ws, job_id, base_cli, cli_info["binary"], cwd_path, prompt, model_id, effort, permission_mode, session_id, images, timeout, t0)
        elif base_cli in ("agy", "agy-ark"):
            self._run_local_agy_turn(ws, job_id, base_cli, cli_info["binary"], cwd_path, prompt, model_id, effort, permission_mode, session_id, images, timeout, t0)
        elif base_cli == "claude":
            self._run_local_claude_turn(ws, job_id, cli_info["binary"], cwd_path, prompt, model_id, session_id, timeout, t0)
        else:
            raise ValueError(f"Unsupported remote CLI: {base_cli}")

    def _run_local_codex_turn(self, ws, job_id, base_cli, binary, cwd_path, prompt, model_id, effort, permission_mode, session_id, images, timeout, t0):
        home = pathlib.Path.home()
        env = os.environ.copy()
        env["PATH"] = _build_extended_path()
        env["CODEX_HOME"] = str(home / (".codex-ark" if base_cli == "codex-ark" else ".codex"))

        tmp_imgs = []
        img_args = []
        try:
            for idx, img in enumerate(images or []):
                b64 = img.get("data") or ""
                if not b64:
                    continue
                mime = img.get("mimeType") or "image/png"
                ext = ".jpg" if "jpeg" in mime else (".webp" if "webp" in mime else ".png")
                tf = tempfile.NamedTemporaryFile(prefix=f"paw_img_{idx}_", suffix=ext, delete=False)
                tf.write(base64.b64decode(b64))
                tf.close()
                tmp_imgs.append(tf.name)
                img_args.extend(["-i", tf.name])

            approval_cfg = 'approval_policy="never"' if permission_mode == "auto" else 'approvals_reviewer="auto_review"'
            cmd = [binary, "exec"]
            if session_id:
                cmd.extend(["resume", session_id])
            cmd.extend(["--json", "--skip-git-repo-check"])
            if not session_id:
                cmd.extend(["-C", str(cwd_path)])
            if model_id:
                cmd.extend(["-m", model_id])
            if effort:
                cmd.extend(["-c", f'model_reasoning_effort="{effort}"'])
            cmd.extend(["-c", approval_cfg])
            cmd.extend(img_args)
            cmd.append("-")

            proc = subprocess.Popen(
                cmd,
                cwd=str(cwd_path),
                env=env,
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                start_new_session=True,
                text=True,
                bufsize=1,
            )
            with self._proc_lock:
                self._active_procs[job_id] = proc

            try:
                proc.stdin.write(prompt)
                proc.stdin.close()
            except Exception:
                pass

            stderr_lines = []
            def _read_err():
                try:
                    for ln in proc.stderr:
                        stderr_lines.append(ln)
                except Exception:
                    pass
            t_err = threading.Thread(target=_read_err, daemon=True)
            t_err.start()

            final_text_parts = []
            discovered_sid = session_id
            deadline = time.monotonic() + timeout
            timed_out = False

            for raw_line in proc.stdout:
                if time.monotonic() > deadline:
                    timed_out = True
                    self._kill_proc_group(proc)
                    break
                s = raw_line.strip()
                if not s:
                    continue
                try:
                    ev = json.loads(s)
                except Exception:
                    continue
                etype = ev.get("type", "")
                if etype == "thread.started":
                    tid = ev.get("thread_id") or ""
                    if tid:
                        discovered_sid = tid
                        self._emit_cli_event(ws, job_id, {"kind": "session_id", "session_id": tid})
                elif etype == "item.completed":
                    item = ev.get("item") or {}
                    itype = item.get("type", "")
                    if itype == "reasoning":
                        txt = item.get("text") or ""
                        if txt:
                            self._emit_cli_event(ws, job_id, {"kind": "thought", "text": txt})
                    elif itype == "command_execution":
                        self._emit_cli_event(
                            ws,
                            job_id,
                            {
                                "kind": "tool_call",
                                "id": item.get("id") or f"cmd-{int(time.time()*1000)}",
                                "title": f"Shell: {(item.get('command') or '')[:120]}",
                                "status": "completed" if item.get("exit_code") in (0, None) else "failed",
                                "output": (item.get("aggregated_output") or "")[:4000],
                            },
                        )
                    elif itype == "agent_message":
                        txt = item.get("text") or ""
                        if txt:
                            final_text_parts.append(txt)
                            self._emit_cli_event(ws, job_id, {"kind": "text", "text": txt})
                elif etype == "turn.completed":
                    usage = ev.get("usage")
                    if isinstance(usage, dict):
                        self._emit_cli_event(ws, job_id, {"kind": "usage", "usage": usage})
                elif etype == "error":
                    msg = ev.get("message") or str(ev)
                    stderr_lines.append(msg + "\n")

            try:
                proc.wait(timeout=10)
            except Exception:
                self._kill_proc_group(proc)
            t_err.join(timeout=2.0)

            with self._proc_lock:
                canceled = self._active_procs.pop(job_id, None) is None

            dur = int((time.monotonic() - t0) * 1000)
            rc = proc.returncode
            err_txt = "".join(stderr_lines)[:16384]
            if canceled:
                status, err_msg = "canceled", "Canceled by Master"
            elif timed_out:
                status, err_msg = "error", f"CLI turn timed out after {int(timeout)}s"
            elif rc == 0:
                status, err_msg = "done", ""
            else:
                status, err_msg = "error", err_txt.strip()[:400] or f"codex exited with code {rc}"

            self._audit({"job_id": job_id, "kind": "cli_turn", "cli": base_cli, "status": status, "exit_code": rc, "duration_ms": dur})
            self._safe_send(
                ws,
                {
                    "type": "job_result",
                    "job_id": job_id,
                    "status": status,
                    "exit_code": rc,
                    "stdout": "\n".join(final_text_parts),
                    "stderr": err_txt,
                    "error": err_msg,
                    "session_id": discovered_sid,
                    "duration_ms": dur,
                },
            )
        finally:
            for p in tmp_imgs:
                try:
                    os.unlink(p)
                except OSError:
                    pass

    def _run_local_agy_turn(self, ws, job_id, base_cli, binary, cwd_path, prompt, model_id, effort, permission_mode, session_id, images, timeout, t0):
        home = pathlib.Path.home()
        env = os.environ.copy()
        env["PATH"] = _build_extended_path()
        if base_cli == "agy-ark":
            ark_home = home / ".local" / "share" / "agy-ark-home"
            if ark_home.is_dir():
                env["HOME"] = str(ark_home)

        proc = subprocess.Popen(
            [binary, "acp"],
            cwd=str(cwd_path),
            env=env,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            start_new_session=True,
            text=True,
            bufsize=1,
        )
        with self._proc_lock:
            self._active_procs[job_id] = proc

        stderr_lines = []
        def _read_err():
            try:
                for ln in proc.stderr:
                    stderr_lines.append(ln)
            except Exception:
                pass
        t_err = threading.Thread(target=_read_err, daemon=True)
        t_err.start()

        next_id = [1]
        final_text = []
        discovered_sid = session_id

        def _send_rpc(obj):
            proc.stdin.write(json.dumps(obj, ensure_ascii=False) + "\n")
            proc.stdin.flush()

        def _call_rpc(method, params, call_timeout=60.0):
            rid = next_id[0]
            next_id[0] += 1
            _send_rpc({"jsonrpc": "2.0", "id": rid, "method": method, "params": params})
            deadline = time.monotonic() + call_timeout
            while time.monotonic() < deadline:
                line = proc.stdout.readline()
                if not line:
                    raise RuntimeError("agy acp exited unexpectedly")
                line = line.strip()
                if not line:
                    continue
                try:
                    msg = json.loads(line)
                except Exception:
                    continue
                # Incoming server->client request (e.g. session/request_permission)
                if "method" in msg and "id" in msg:
                    if msg["method"] == "session/request_permission":
                        opts = (msg.get("params") or {}).get("options") or []
                        chosen = None
                        for o in opts:
                            if o.get("kind") in ("allow_once", "allow_always"):
                                chosen = o.get("optionId")
                                break
                        if chosen and permission_mode == "auto":
                            _send_rpc({"jsonrpc": "2.0", "id": msg["id"], "result": {"outcome": {"outcome": "selected", "optionId": chosen}}})
                        else:
                            _send_rpc({"jsonrpc": "2.0", "id": msg["id"], "result": {"outcome": {"outcome": "cancelled"}}})
                    continue
                # Incoming notification (session/update)
                if "method" in msg and "id" not in msg:
                    if msg["method"] == "session/update":
                        upd = (msg.get("params") or {}).get("update") or {}
                        ut = upd.get("sessionUpdate") or ""
                        if ut == "agent_message_chunk":
                            content = upd.get("content") or {}
                            if content.get("type") == "text" and content.get("text"):
                                final_text.append(content["text"])
                                self._emit_cli_event(ws, job_id, {"kind": "text", "text": content["text"]})
                        elif ut == "agent_thought_chunk":
                            content = upd.get("content") or {}
                            if content.get("type") == "text" and content.get("text"):
                                self._emit_cli_event(ws, job_id, {"kind": "thought", "text": content["text"]})
                        elif ut in ("tool_call", "tool_call_update"):
                            self._emit_cli_event(
                                ws,
                                job_id,
                                {
                                    "kind": "tool_call",
                                    "id": upd.get("toolCallId") or f"tc-{int(time.time()*1000)}",
                                    "title": upd.get("title") or upd.get("kind") or "Tool",
                                    "status": upd.get("status") or "in_progress",
                                    "output": "",
                                },
                            )
                    continue
                if msg.get("id") == rid:
                    if "error" in msg:
                        raise RuntimeError(str((msg["error"] or {}).get("message") or msg["error"]))
                    return msg.get("result") or {}
            raise TimeoutError(f"ACP RPC {method} timed out")

        err_msg = ""
        status = "done"
        try:
            _call_rpc("initialize", {"protocolVersion": 1, "clientInfo": {"name": "pa-worker", "version": VERSION}}, call_timeout=20.0)
            if discovered_sid:
                try:
                    _call_rpc("session/load", {"sessionId": discovered_sid, "cwd": str(cwd_path), "mcpServers": []}, call_timeout=30.0)
                except Exception:
                    discovered_sid = ""
            if not discovered_sid:
                sres = _call_rpc("session/new", {"cwd": str(cwd_path), "mcpServers": []}, call_timeout=30.0)
                discovered_sid = str(sres.get("sessionId") or "")
                if discovered_sid:
                    self._emit_cli_event(ws, job_id, {"kind": "session_id", "session_id": discovered_sid})
            if model_id and discovered_sid:
                target_val = f"{model_id}-{effort}" if effort and not model_id.endswith(f"-{effort}") else model_id
                try:
                    _call_rpc("session/set_config_option", {"sessionId": discovered_sid, "configId": "model", "value": target_val}, call_timeout=15.0)
                except Exception:
                    try:
                        _call_rpc("session/set_config_option", {"sessionId": discovered_sid, "configId": "model", "value": model_id}, call_timeout=15.0)
                    except Exception:
                        pass
            p_blocks = []
            if prompt:
                p_blocks.append({"type": "text", "text": prompt})
            for img in images or []:
                if img.get("data"):
                    p_blocks.append({"type": "image", "data": img["data"], "mimeType": img.get("mimeType", "image/png")})
            _call_rpc("session/prompt", {"sessionId": discovered_sid, "prompt": p_blocks}, call_timeout=timeout)
        except Exception as exc:
            status = "error"
            err_msg = str(exc)
        finally:
            self._kill_proc_group(proc)
            with self._proc_lock:
                canceled = self._active_procs.pop(job_id, None) is None
            t_err.join(timeout=2.0)

        if canceled:
            status = "canceled"
            err_msg = "Canceled by Master"
        dur = int((time.monotonic() - t0) * 1000)
        self._audit({"job_id": job_id, "kind": "cli_turn", "cli": base_cli, "status": status, "duration_ms": dur})
        self._safe_send(
            ws,
            {
                "type": "job_result",
                "job_id": job_id,
                "status": status,
                "exit_code": 0 if status == "done" else 1,
                "stdout": "".join(final_text),
                "stderr": "".join(stderr_lines)[:16384],
                "error": err_msg,
                "session_id": discovered_sid,
                "duration_ms": dur,
            },
        )

    def _run_local_claude_turn(self, ws, job_id, binary, cwd_path, prompt, model_id, session_id, timeout, t0):
        env = os.environ.copy()
        env["PATH"] = _build_extended_path()
        cmd = [binary, "-p", prompt, "--output-format", "stream-json", "--verbose"]
        if session_id:
            cmd.extend(["--resume", session_id])
        if model_id:
            cmd.extend(["--model", model_id])

        proc = subprocess.Popen(
            cmd,
            cwd=str(cwd_path),
            env=env,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            start_new_session=True,
            text=True,
            bufsize=1,
        )
        with self._proc_lock:
            self._active_procs[job_id] = proc
        stderr_lines = []
        t_err = threading.Thread(target=lambda: stderr_lines.extend(proc.stderr.readlines()), daemon=True)
        t_err.start()

        final_parts = []
        discovered_sid = session_id
        deadline = time.monotonic() + timeout
        timed_out = False
        for raw_line in proc.stdout:
            if time.monotonic() > deadline:
                timed_out = True
                self._kill_proc_group(proc)
                break
            s = raw_line.strip()
            if not s:
                continue
            try:
                ev = json.loads(s)
            except Exception:
                continue
            if ev.get("session_id") and not discovered_sid:
                discovered_sid = str(ev["session_id"])
                self._emit_cli_event(ws, job_id, {"kind": "session_id", "session_id": discovered_sid})
            if ev.get("type") == "assistant":
                msg_obj = ev.get("message") or {}
                for blk in msg_obj.get("content") or []:
                    if blk.get("type") == "text" and blk.get("text"):
                        final_parts.append(blk["text"])
                        self._emit_cli_event(ws, job_id, {"kind": "text", "text": blk["text"]})
            elif ev.get("type") == "result" and ev.get("result") and not final_parts:
                final_parts.append(str(ev["result"]))
                self._emit_cli_event(ws, job_id, {"kind": "text", "text": str(ev["result"])})

        try:
            proc.wait(timeout=10)
        except Exception:
            self._kill_proc_group(proc)
        t_err.join(timeout=2.0)
        with self._proc_lock:
            canceled = self._active_procs.pop(job_id, None) is None
        dur = int((time.monotonic() - t0) * 1000)
        rc = proc.returncode
        if canceled:
            status, err_msg = "canceled", "Canceled by Master"
        elif timed_out:
            status, err_msg = "error", f"Claude CLI timed out after {int(timeout)}s"
        elif rc == 0:
            status, err_msg = "done", ""
        else:
            status, err_msg = "error", "".join(stderr_lines).strip()[:400] or f"claude exited with code {rc}"
        self._audit({"job_id": job_id, "kind": "cli_turn", "cli": "claude", "status": status, "exit_code": rc, "duration_ms": dur})
        self._safe_send(
            ws,
            {
                "type": "job_result",
                "job_id": job_id,
                "status": status,
                "exit_code": rc,
                "stdout": "\n".join(final_parts),
                "stderr": "".join(stderr_lines)[:16384],
                "error": err_msg,
                "session_id": discovered_sid,
                "duration_ms": dur,
            },
        )

    # ---------- Direct Command Execution (`exec`) ----------
    def _execute_command_job(self, ws: SimpleWebSocketClient, job_id: str, payload: dict, t0: float):
        use_shell = bool(payload.get("shell"))
        shell_cmd = str(payload.get("command") or "").strip()
        argv = payload.get("argv") if isinstance(payload.get("argv"), list) else []
        argv = [str(x) for x in argv if x is not None]
        if not argv and shell_cmd and not use_shell:
            argv = shlex.split(shell_cmd)

        ok, reason = self._authorize_exec(argv, shell_cmd, use_shell)
        if not ok:
            dur = int((time.monotonic() - t0) * 1000)
            self._audit({"job_id": job_id, "kind": "exec", "argv": argv, "shell": use_shell, "status": "denied", "error": reason})
            self._safe_send(
                ws,
                {
                    "type": "job_result",
                    "job_id": job_id,
                    "status": "denied",
                    "exit_code": None,
                    "stdout": "",
                    "stderr": "",
                    "error": reason,
                    "duration_ms": dur,
                },
            )
            return

        cwd_path = self._check_path_allowed(str(payload.get("cwd") or str(pathlib.Path.home())))
        if not cwd_path.is_dir():
            raise NotADirectoryError(f"Working directory does not exist: {cwd_path}")

        timeout = max(1.0, min(float(payload.get("timeout") or 120.0), 3600.0))
        env = os.environ.copy()
        env["PATH"] = _build_extended_path()
        extra_env = payload.get("env") if isinstance(payload.get("env"), dict) else {}
        for k, v in extra_env.items():
            ks = str(k)
            if ks and ks not in ("PATH", "LD_PRELOAD", "DYLD_INSERT_LIBRARIES"):
                env[ks] = str(v)

        if use_shell:
            popen_target = shell_cmd
        else:
            resolved_exe = self._resolve_executable(argv[0])
            popen_target = [resolved_exe, *argv[1:]]

        LOG.info("Job %s starting (%s) cwd=%s", job_id, popen_target if not use_shell else shell_cmd[:100], cwd_path)
        self._safe_send(ws, {"type": "job_started", "job_id": job_id})

        proc = subprocess.Popen(
            popen_target,
            cwd=str(cwd_path),
            env=env,
            shell=use_shell,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            start_new_session=True,
        )
        with self._proc_lock:
            self._active_procs[job_id] = proc

        stdout_chunks = []
        stderr_chunks = []
        out_len = [0]
        err_len = [0]
        truncated = [False]

        def _pump(pipe, stream_name, buf_list, len_box):
            try:
                while True:
                    chunk = pipe.read(4096)
                    if not chunk:
                        break
                    text = chunk.decode("utf-8", errors="replace")
                    if len_box[0] < MAX_OUTPUT_CHARS:
                        take = text[: MAX_OUTPUT_CHARS - len_box[0]]
                        buf_list.append(take)
                        len_box[0] += len(take)
                        self._safe_send(
                            ws,
                            {"type": "job_chunk", "job_id": job_id, "stream": stream_name, "data": take},
                        )
                    else:
                        truncated[0] = True
            except Exception:
                pass

        t_out = threading.Thread(target=_pump, args=(proc.stdout, "stdout", stdout_chunks, out_len), daemon=True)
        t_err = threading.Thread(target=_pump, args=(proc.stderr, "stderr", stderr_chunks, err_len), daemon=True)
        t_out.start()
        t_err.start()

        timed_out = False
        canceled = False
        try:
            proc.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            timed_out = True
            self._kill_proc_group(proc)
            try:
                proc.wait(timeout=5)
            except Exception:
                pass
        finally:
            with self._proc_lock:
                still_tracked = self._active_procs.pop(job_id, None)
                if still_tracked is None:
                    canceled = True

        t_out.join(timeout=3.0)
        t_err.join(timeout=3.0)
        dur = int((time.monotonic() - t0) * 1000)

        stdout_text = "".join(stdout_chunks)
        stderr_text = "".join(stderr_chunks)
        rc = proc.returncode
        if canceled:
            status = "canceled"
            err_msg = "Canceled by Master"
        elif timed_out:
            status = "error"
            err_msg = f"Command timed out after {int(timeout)}s"
        elif rc == 0:
            status = "done"
            err_msg = ""
        else:
            status = "error"
            err_msg = f"Process exited with code {rc}"

        self._audit(
            {
                "job_id": job_id,
                "kind": "exec",
                "argv": argv,
                "shell": use_shell,
                "cwd": str(cwd_path),
                "status": status,
                "exit_code": rc,
                "duration_ms": dur,
            }
        )
        self._safe_send(
            ws,
            {
                "type": "job_result",
                "job_id": job_id,
                "status": status,
                "exit_code": rc,
                "stdout": stdout_text,
                "stderr": stderr_text,
                "error": err_msg,
                "duration_ms": dur,
                "truncated": truncated[0],
            },
        )

    def _kill_proc_group(self, proc):
        try:
            os.killpg(proc.pid, signal.SIGTERM)
        except Exception:
            try:
                proc.terminate()
            except Exception:
                pass
        time.sleep(0.25)
        if proc.poll() is None:
            try:
                os.killpg(proc.pid, signal.SIGKILL)
            except Exception:
                try:
                    proc.kill()
                except Exception:
                    pass

    def _cancel_job(self, job_id: str):
        with self._proc_lock:
            proc = self._active_procs.pop(job_id, None)
        if proc is not None:
            LOG.info("Canceling job %s (pid=%s)", job_id, proc.pid)
            self._kill_proc_group(proc)

    def stop(self):
        self._stop.set()
        with self._proc_lock:
            procs = list(self._active_procs.values())
            self._active_procs.clear()
        for p in procs:
            self._kill_proc_group(p)
        if self._ws is not None:
            try:
                self._ws.close()
            except Exception:
                pass

    def run_forever(self):
        backoff = 1.0
        ws_url = self._ws_url()
        LOG.info(
            "Starting pa-worker v%s | master=%s | policy=%s | clis=%s | tools=%s",
            VERSION,
            ws_url,
            self.policy,
            ",".join(sorted((self._caps.get("clis") or {}).keys())) or "none",
            ",".join(sorted((self._caps.get("tools") or {}).keys())),
        )
        while not self._stop.is_set():
            ws = SimpleWebSocketClient(
                ws_url,
                headers={"Authorization": f"Bearer {self.token}"},
                connect_timeout=15.0,
                insecure=self.insecure,
            )
            self._ws = ws
            try:
                ws.connect()
                backoff = 1.0
                LOG.info("Connected to Master %s", ws_url)
                ws.send_json(
                    {
                        "type": "hello",
                        "name": self.name,
                        "platform": self._caps.get("os", ""),
                        "arch": self._caps.get("arch", ""),
                        "hostname": self._caps.get("hostname", ""),
                        "policy": self.policy,
                        "capabilities": self._caps,
                    }
                )
                last_hb = time.monotonic()
                while not self._stop.is_set():
                    raw = ws.recv_text(timeout=1.0)
                    now_m = time.monotonic()
                    if now_m - last_hb >= 20.0:
                        ws.send_json({"type": "heartbeat", "ts": time.time()})
                        last_hb = now_m
                    if raw is None:
                        continue
                    try:
                        msg = json.loads(raw)
                    except Exception:
                        continue
                    mtype = msg.get("type")
                    if mtype == "welcome":
                        LOG.info("Registered as node_id=%s (%s)", msg.get("node_id"), msg.get("name"))
                    elif mtype == "job_request":
                        threading.Thread(
                            target=self._run_job_thread,
                            args=(ws, msg),
                            daemon=True,
                        ).start()
                    elif mtype == "cancel":
                        self._cancel_job(str(msg.get("job_id") or ""))
                    elif mtype == "heartbeat_ack":
                        pass
            except WebSocketClosed as exc:
                if not self._stop.is_set():
                    LOG.warning("Connection closed (%s). Reconnecting in %.1fs...", exc, backoff)
            except Exception as exc:
                if not self._stop.is_set():
                    LOG.warning("Connection error (%s). Reconnecting in %.1fs...", exc, backoff)
            finally:
                try:
                    ws.close()
                except Exception:
                    pass
                self._ws = None
            if not self._stop.is_set():
                self._stop.wait(backoff)
                backoff = min(backoff * 1.8, 30.0)


# ---------- Config & macOS LaunchAgent Helpers ----------
def save_config(cfg_path: pathlib.Path, data: dict):
    cfg_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = cfg_path.with_suffix(".tmp")
    fd = os.open(str(tmp), os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    os.chmod(str(tmp), 0o600)
    os.replace(str(tmp), str(cfg_path))
    os.chmod(str(cfg_path), 0o600)


def install_macos_launchagent(cfg_path: pathlib.Path, script_path: pathlib.Path):
    plist_dir = pathlib.Path.home() / "Library" / "LaunchAgents"
    plist_dir.mkdir(parents=True, exist_ok=True)
    plist_path = plist_dir / "com.personal-agent.worker.plist"
    log_dir = DEFAULT_STATE_DIR / "logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    plist_obj = {
        "Label": "com.personal-agent.worker",
        "ProgramArguments": [
            sys.executable,
            str(script_path.resolve()),
            "--config",
            str(cfg_path.resolve()),
        ],
        "RunAtLoad": True,
        "KeepAlive": True,
        "StandardOutPath": str(log_dir / "worker.stdout.log"),
        "StandardErrorPath": str(log_dir / "worker.stderr.log"),
        "EnvironmentVariables": {
            "PATH": _build_extended_path(),
        },
    }
    with open(plist_path, "wb") as f:
        plistlib.dump(plist_obj, f)
    uid = os.getuid()
    print(f"Saved config (0600): {cfg_path}")
    print(f"Installed LaunchAgent: {plist_path}")
    print("\nTo start now on macOS, run:")
    print(f"  launchctl bootout gui/{uid} {plist_path} 2>/dev/null || true")
    print(f"  launchctl bootstrap gui/{uid} {plist_path}")
    print("\nTo stop & unload anytime:")
    print(f"  launchctl bootout gui/{uid} {plist_path}")


def main():
    parser = argparse.ArgumentParser(
        prog="pa_worker.py",
        description="Personal Agent Studio — Zero-dependency remote Worker client (macOS/Linux)",
    )
    parser.add_argument("--config", default="", help=f"Path to JSON config file (default: {DEFAULT_CONFIG_PATH})")
    parser.add_argument("--server", default="", help="Hub URL, e.g. http://<hub-host>:14500")
    parser.add_argument("--token", default="", help="Worker pairing token (or env PA_WORKER_TOKEN)")
    parser.add_argument("--name", default="", help="Display name for this node")
    parser.add_argument(
        "--policy",
        default="",
        choices=["", "allowlist", "prompt", "full"],
        help="Execution security policy: allowlist (default, safest), prompt (macOS dialog), full",
    )
    parser.add_argument("--allow", action="append", default=[], help="Extra allowed command basenames (repeatable)")
    parser.add_argument(
        "--allowed-root",
        action="append",
        default=[],
        help="Allowed working directory / file transfer root (repeatable; defaults to $HOME)",
    )
    parser.add_argument("--no-root-limit", action="store_true", help="Disable working directory root restriction")
    parser.add_argument("--probe-acp", action="store_true", help="Actively probe `agy acp` live model catalog on startup")
    parser.add_argument("--insecure", action="store_true", help="Skip TLS cert verification for self-signed wss://")
    parser.add_argument("--scan-only", action="store_true", help="Scan local AI CLIs/tools/hardware and print JSON, then exit")
    parser.add_argument(
        "--save-config",
        action="store_true",
        help="Persist --server/--token/--policy into 0600 config file",
    )
    parser.add_argument(
        "--install-launchagent",
        action="store_true",
        help="Save config (0600) and generate macOS LaunchAgent plist",
    )
    args = parser.parse_args()

    cfg_path = pathlib.Path(args.config).expanduser() if args.config else DEFAULT_CONFIG_PATH
    cfg = {}
    if cfg_path.is_file():
        try:
            cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
        except Exception as exc:
            LOG.warning("Failed reading config %s: %s", cfg_path, exc)

    server = args.server or os.environ.get("PA_WORKER_SERVER", "") or cfg.get("server", "")
    token = args.token or os.environ.get("PA_WORKER_TOKEN", "") or cfg.get("token", "")
    name = args.name or cfg.get("name", "") or socket.gethostname()
    policy = args.policy or cfg.get("policy", "") or "allowlist"
    extra_allow = list(cfg.get("allow") or []) + list(args.allow or [])
    if args.no_root_limit:
        allowed_roots = []
    elif args.allowed_root:
        allowed_roots = list(args.allowed_root)
    elif "allowed_roots" in cfg:
        allowed_roots = list(cfg.get("allowed_roots") or [])
    else:
        allowed_roots = [str(pathlib.Path.home())]
    insecure = bool(args.insecure or cfg.get("insecure"))
    probe_acp = bool(args.probe_acp or cfg.get("probe_acp"))

    if args.scan_only:
        allowed_cmds = set(DEFAULT_ALLOWLIST_CMDS)
        for item in extra_allow:
            for tok in str(item).split(","):
                if tok.strip():
                    allowed_cmds.add(tok.strip())
        caps = scan_capabilities(
            policy,
            allowed_cmds,
            [pathlib.Path(r).expanduser().resolve() for r in allowed_roots],
            probe_acp=probe_acp,
        )
        print(json.dumps(caps, ensure_ascii=False, indent=2))
        return

    if not server or not token:
        parser.error("Both --server and --token (or --config / PA_WORKER_TOKEN) are required.")

    if args.save_config or args.install_launchagent:
        save_config(
            cfg_path,
            {
                "server": server,
                "token": token,
                "name": name,
                "policy": policy,
                "allow": extra_allow,
                "allowed_roots": allowed_roots,
                "insecure": insecure,
                "probe_acp": probe_acp,
            },
        )
        if args.install_launchagent:
            install_macos_launchagent(cfg_path, pathlib.Path(__file__))
            return

    daemon = WorkerDaemon(
        server_url=server,
        token=token,
        name=name,
        policy=policy,
        extra_allow=extra_allow,
        allowed_roots=allowed_roots,
        insecure=insecure,
        probe_acp=probe_acp,
    )

    def _on_signal(signum, _frame):
        LOG.info("Received signal %s, shutting down worker cleanly...", signum)
        daemon.stop()

    signal.signal(signal.SIGINT, _on_signal)
    signal.signal(signal.SIGTERM, _on_signal)
    daemon.run_forever()


if __name__ == "__main__":
    main()
