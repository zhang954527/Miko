"""Session authentication, PBKDF2 passphrase verification, and brute-force rate limiting."""
import hashlib
import hmac
import json
import os
import pathlib
import secrets
import threading
import time
import urllib.parse

COOKIE_NAME = "pa_dot_session"
SESSION_TTL_SECONDS = 30 * 24 * 3600  # 30 days
PBKDF2_ITERATIONS = 310_000
MAX_FAILURES = 5
WINDOW_SECONDS = 300


class AuthManager:
    def __init__(self, auth_file):
        self.auth_file = pathlib.Path(auth_file)
        self._lock = threading.Lock()
        self._cached_mtime = None
        self._cached_cfg = None
        self._failures = {}  # ip -> list[float timestamps]

    def _load_config(self):
        try:
            st = self.auth_file.stat()
        except FileNotFoundError:
            with self._lock:
                self._cached_mtime = None
                self._cached_cfg = None
            return None
        with self._lock:
            if self._cached_cfg is not None and self._cached_mtime == st.st_mtime:
                return self._cached_cfg
        try:
            data = json.loads(self.auth_file.read_text(encoding="utf-8"))
            if not (data.get("salt_hex") and data.get("hash_hex") and data.get("cookie_secret")):
                return None
        except Exception:
            return None
        with self._lock:
            self._cached_mtime = st.st_mtime
            self._cached_cfg = data
        return data

    def is_configured(self):
        return self._load_config() is not None

    def check_rate_limit(self, ip):
        now = time.time()
        with self._lock:
            times = [t for t in self._failures.get(ip, []) if now - t < WINDOW_SECONDS]
            self._failures[ip] = times
            if len(times) >= MAX_FAILURES:
                retry_after = max(1, int(WINDOW_SECONDS - (now - times[0])))
                return False, retry_after
            return True, 0

    def record_failure(self, ip):
        now = time.time()
        with self._lock:
            times = [t for t in self._failures.get(ip, []) if now - t < WINDOW_SECONDS]
            times.append(now)
            self._failures[ip] = times

    def clear_failures(self, ip):
        with self._lock:
            self._failures.pop(ip, None)

    def verify_password(self, password):
        cfg = self._load_config()
        if not cfg or not isinstance(password, str) or not password:
            return False
        try:
            salt = bytes.fromhex(cfg["salt_hex"])
            expected = bytes.fromhex(cfg["hash_hex"])
            iters = int(cfg.get("iterations") or PBKDF2_ITERATIONS)
        except Exception:
            return False
        derived = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, iters)
        return hmac.compare_digest(derived, expected)

    def issue_token(self):
        cfg = self._load_config()
        if not cfg:
            raise RuntimeError("Auth not configured")
        sv = int(cfg.get("session_version") or 1)
        exp = int(time.time()) + SESSION_TTL_SECONDS
        payload = f"v1.{sv}.{exp}"
        sig = hmac.new(
            cfg["cookie_secret"].encode("utf-8"),
            payload.encode("utf-8"),
            hashlib.sha256,
        ).hexdigest()
        return f"{payload}.{sig}"

    def verify_token(self, token):
        cfg = self._load_config()
        if not cfg or not token or not isinstance(token, str):
            return False
        parts = token.split(".")
        if len(parts) != 4 or parts[0] != "v1":
            return False
        ver_str, sv_str, exp_str, sig = parts
        try:
            sv = int(sv_str)
            exp = int(exp_str)
        except ValueError:
            return False
        if sv != int(cfg.get("session_version") or 1):
            return False
        if exp < int(time.time()):
            return False
        payload = f"{ver_str}.{sv_str}.{exp_str}"
        expected_sig = hmac.new(
            cfg["cookie_secret"].encode("utf-8"),
            payload.encode("utf-8"),
            hashlib.sha256,
        ).hexdigest()
        return hmac.compare_digest(sig, expected_sig)


def save_new_password(auth_file, password):
    path = pathlib.Path(auth_file)
    path.parent.mkdir(parents=True, exist_ok=True)
    prev_sv = 0
    if path.exists():
        try:
            prev_sv = int(json.loads(path.read_text(encoding="utf-8")).get("session_version") or 0)
        except Exception:
            prev_sv = 0
    salt = secrets.token_bytes(32)
    derived = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, PBKDF2_ITERATIONS)
    cfg = {
        "salt_hex": salt.hex(),
        "hash_hex": derived.hex(),
        "iterations": PBKDF2_ITERATIONS,
        "cookie_secret": secrets.token_hex(32),
        "session_version": prev_sv + 1,
        "updated_at": time.time(),
    }
    tmp = path.with_suffix(".tmp")
    fd = os.open(str(tmp), os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(cfg, f, indent=2)
    except Exception:
        try:
            tmp.unlink()
        except OSError:
            pass
        raise
    os.chmod(str(tmp), 0o600)
    os.replace(str(tmp), str(path))
    os.chmod(str(path), 0o600)
    return cfg["session_version"]


def same_origin_ok(request):
    origin = request.headers.get("Origin")
    if not origin:
        return True
    try:
        parsed = urllib.parse.urlparse(origin)
        return parsed.netloc.lower() == (request.host or "").lower()
    except Exception:
        return False
