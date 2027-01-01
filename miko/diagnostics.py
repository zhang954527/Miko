"""Structured backend + frontend diagnostics & rotating audit logs for Miko.

Persists two rotating logs under `<state_dir>/logs/`:
  1. `miko.log`     — full Python & Tornado runtime log (10 MB × 5)
  2. `events.jsonl` — compact 1-line JSON structured event trail covering
                      conversation state transitions, ACP turns/wakeups,
                      HTTP/API errors, and batched browser UI clicks & JS errors.
"""
import datetime
import json
import logging
from logging.handlers import RotatingFileHandler
import pathlib
import threading
import time

from miko.config import get_state_dir

LOG = logging.getLogger("personal-agent.diag")

_INIT_LOCK = threading.Lock()
_EVENT_LOCK = threading.Lock()
_INITIALIZED = False
_EVENT_LOGGER = None
_LOG_DIR: pathlib.Path | None = None

_SENSITIVE_KEYS = ("token", "secret", "password", "passphrase", "cookie", "authorization", "api_key", "apikey", "data")


def get_logs_dir() -> pathlib.Path:
    d = get_state_dir() / "logs"
    d.mkdir(parents=True, exist_ok=True)
    return d


def _sanitize_value(val, depth=0):
    if depth > 3:
        return "..."
    if val is None or isinstance(val, (bool, int, float)):
        return val
    if isinstance(val, str):
        if len(val) > 500:
            return val[:500] + f"...(+{len(val) - 500}c)"
        return val
    if isinstance(val, dict):
        out = {}
        for k, v in list(val.items())[:24]:
            ks = str(k)
            kl = ks.lower()
            if any(s in kl for s in _SENSITIVE_KEYS):
                out[ks] = "<redacted>"
            else:
                out[ks] = _sanitize_value(v, depth + 1)
        return out
    if isinstance(val, (list, tuple)):
        return [_sanitize_value(x, depth + 1) for x in list(val)[:16]]
    s = str(val)
    return s[:300] + "..." if len(s) > 300 else s


def init_logging() -> pathlib.Path:
    """Attach rotating file handlers for `miko.log` and `events.jsonl` (idempotent)."""
    global _INITIALIZED, _EVENT_LOGGER, _LOG_DIR
    with _INIT_LOCK:
        if _INITIALIZED and _LOG_DIR is not None:
            return _LOG_DIR
        log_dir = get_logs_dir()
        _LOG_DIR = log_dir

        # 1. Main rotating runtime log (`miko.log`)
        root_logger = logging.getLogger()
        app_log_path = log_dir / "miko.log"
        already = any(
            isinstance(h, RotatingFileHandler) and getattr(h, "baseFilename", "") == str(app_log_path)
            for h in root_logger.handlers
        )
        if not already:
            fh = RotatingFileHandler(
                str(app_log_path),
                maxBytes=10 * 1024 * 1024,
                backupCount=5,
                encoding="utf-8",
            )
            fh.setLevel(logging.INFO)
            fh.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(name)s: %(message)s"))
            root_logger.addHandler(fh)

        # 2. Structured JSONL event trail (`events.jsonl`)
        ev_logger = logging.getLogger("miko.events")
        ev_logger.setLevel(logging.INFO)
        ev_logger.propagate = False
        ev_log_path = log_dir / "events.jsonl"
        ev_already = any(
            isinstance(h, RotatingFileHandler) and getattr(h, "baseFilename", "") == str(ev_log_path)
            for h in ev_logger.handlers
        )
        if not ev_already:
            efh = RotatingFileHandler(
                str(ev_log_path),
                maxBytes=10 * 1024 * 1024,
                backupCount=5,
                encoding="utf-8",
            )
            efh.setFormatter(logging.Formatter("%(message)s"))
            ev_logger.addHandler(efh)
        _EVENT_LOGGER = ev_logger
        _INITIALIZED = True
        return log_dir


def record_event(
    event: str,
    *,
    level: str = "info",
    source: str = "backend",
    conv_id: str = "",
    sid: str = "",
    **detail,
) -> None:
    """Write a single structured JSONL diagnostic event (thread-safe, never raises)."""
    try:
        if not _INITIALIZED:
            init_logging()
        lvl = str(level or "info").lower()
        if lvl not in ("debug", "info", "warn", "warning", "error"):
            lvl = "info"
        if lvl == "warning":
            lvl = "warn"
        now = time.time()
        ts = datetime.datetime.fromtimestamp(now).astimezone().isoformat(timespec="milliseconds")
        entry = {
            "ts": ts,
            "epoch": round(now, 3),
            "level": lvl,
            "source": str(source or "backend")[:32],
            "event": str(event or "unknown")[:80],
        }
        if conv_id:
            entry["conv_id"] = str(conv_id)[:64]
        if sid:
            entry["sid"] = str(sid)[:64]
        if detail:
            entry["detail"] = _sanitize_value(detail)
        line = json.dumps(entry, ensure_ascii=False, separators=(",", ":"))
        with _EVENT_LOCK:
            if _EVENT_LOGGER is not None:
                _EVENT_LOGGER.info(line)
        # Mirror client errors/warnings into main runtime log so journalctl/miko.log shows full timeline
        if source == "client" and lvl in ("warn", "error"):
            msg = f"[CLIENT:{lvl.upper()}] {entry['event']} conv={conv_id[:8] if conv_id else '-'} detail={entry.get('detail')}"
            if lvl == "error":
                LOG.error("%s", msg)
            else:
                LOG.warning("%s", msg)
    except Exception:
        pass


def tail_events(
    *,
    limit: int = 200,
    level: str = "",
    source: str = "",
    conv_id: str = "",
    event_prefix: str = "",
    q: str = "",
) -> list[dict]:
    """Read recent structured events from `events.jsonl` (newest last)."""
    limit = max(1, min(int(limit or 200), 1000))
    ev_path = get_logs_dir() / "events.jsonl"
    if not ev_path.is_file():
        return []
    lvl_f = (level or "").strip().lower()
    src_f = (source or "").strip().lower()
    cid_f = (conv_id or "").strip()
    pfx_f = (event_prefix or "").strip().lower()
    q_f = (q or "").strip().lower()

    try:
        st = ev_path.stat()
        read_bytes = min(st.st_size, 1024 * 1024)  # Last 1 MiB
        with ev_path.open("rb") as fp:
            if st.st_size > read_bytes:
                fp.seek(st.st_size - read_bytes)
            raw = fp.read().decode("utf-8", errors="replace")
    except OSError:
        return []

    out = []
    for line in raw.splitlines():
        line = line.strip()
        if not line or not line.startswith("{"):
            continue
        try:
            obj = json.loads(line)
        except ValueError:
            continue
        if lvl_f and str(obj.get("level") or "").lower() != lvl_f:
            continue
        if src_f and str(obj.get("source") or "").lower() != src_f:
            continue
        if cid_f and str(obj.get("conv_id") or "") != cid_f:
            continue
        if pfx_f and not str(obj.get("event") or "").lower().startswith(pfx_f):
            continue
        if q_f and q_f not in line.lower():
            continue
        out.append(obj)
    return out[-limit:]
