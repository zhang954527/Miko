"""Unified configuration loader for Miko (Personal Agent Studio).

Single source of truth for paths, LocalWorker mode, custom CLI profiles,
generic LLM provider, network proxy, and optional integrations — with zero
hardcoded personal paths or corporate endpoints.

Config search order (first existing file wins, overridden by env vars):
  1. $MIKO_CONFIG
  2. <STATE_DIR>/config.json
  3. ~/.config/miko/config.json
"""
import copy
import json
import logging
import os
import pathlib
import shutil
import socket
import tempfile
import threading

LOG = logging.getLogger("personal-agent.config")

_LOCK = threading.RLock()
_CACHED_PATH = None
_CACHED_MTIME = None
_CACHED_DATA = None
_CLI_OVERRIDES = {}

DEFAULT_CONFIG = {
    "brand_name": "Miko",
    "default_language": "en",
    "local_worker": {
        "enabled": True,
        "node_id": "local",
        "name": "",
        "policy": "full",
        "workspace_roots": ["~/Code", "~"],
        "allowed_image_roots": [
            "~/.gemini",
            "~/.local/share",
            "~/.codex",
            "~/.codex-ark",
            "~/.claude",
        ],
    },
    "cli_profiles": {},
    "frontdesk": {
        "provider": "auto",  # "auto" | "cli" | "llm_api"
        "cli_type": "agy",
        "model_id": "",
    },
    "llm_provider": {
        "kind": "",          # "" | "openai" | "anthropic" | "gemini" | "ollama" | "gemini_proxy"
        "base_url": "",
        "api_key": "",
        "api_key_env": "",
        "api_key_file": "",
        "api_key_json_field": "",
        "model": "",
        "fallback_models": [],
    },
    "network": {
        "http_proxy": "",
    },
    "integrations": {
        "feishu": {
            "enabled": "auto",  # "auto" | true | false
            "lark_bin": "",
        },
        "memory_wiki": {
            "root": "",
            "archive_dir": "",
        },
        "radar": {
            "enabled": True,
        },
        "worktree": {
            "base_dir": "",
            "branch_prefix": "miko/",
        },
    },
    "project_aliases": {},
    "repo_intent_rules": [],
}


def _deep_merge(base, override):
    out = copy.deepcopy(base)
    if not isinstance(override, dict):
        return out
    for k, v in override.items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = _deep_merge(out[k], v)
        else:
            out[k] = copy.deepcopy(v)
    return out


def set_cli_override(key, value):
    with _LOCK:
        _CLI_OVERRIDES[key] = value


def get_raw_home_dir() -> pathlib.Path:
    env_home = (os.environ.get("MIKO_HOME") or "").strip()
    if env_home:
        return pathlib.Path(env_home).expanduser()
    return pathlib.Path.home()


def get_home_dir() -> pathlib.Path:
    return get_raw_home_dir().resolve()


def get_home_variants() -> tuple:
    raw = str(get_raw_home_dir())
    res = str(get_home_dir())
    return (res, raw) if res != raw else (res,)


def expand_path(raw_path: str) -> pathlib.Path:
    s = (raw_path or "").strip()
    if not s:
        return get_home_dir()
    if s == "~" or s.startswith("~/"):
        rel = s[2:] if s.startswith("~/") else ""
        return (get_home_dir() / rel).resolve() if rel else get_home_dir()
    return pathlib.Path(os.path.expandvars(s)).expanduser().resolve()


def is_home_or_generic_cwd(path_str: str) -> bool:
    p = (path_str or "").strip().rstrip("/")
    if not p or p == "~":
        return True
    homes = set(get_home_variants())
    code_dirs = {f"{h}/Code" for h in homes}
    return p in homes or p in code_dirs


def friendly_path(path_str: str) -> str:
    p = str(path_str or "").strip()
    if not p:
        return "~"
    for pref in get_home_variants():
        if p == pref:
            return "~"
        if p.startswith(pref + "/"):
            return "~" + p[len(pref):]
    return p


def get_state_dir() -> pathlib.Path:
    env_dir = (
        os.environ.get("MIKO_STATE_DIR")
        or os.environ.get("PERSONAL_AGENT_STATE_DIR")
        or ""
    ).strip()
    if env_dir:
        return expand_path(env_dir)
    # Prefer existing legacy dir if present so upgrades are seamless
    legacy = get_home_dir() / ".local" / "share" / "personal-agent-studio"
    if legacy.is_dir():
        return legacy.resolve()
    return (get_home_dir() / ".local" / "share" / "miko").resolve()


def get_data_dir() -> pathlib.Path:
    return get_state_dir() / "data"


def get_tmp_dir() -> pathlib.Path:
    base = (os.environ.get("MIKO_TMP_DIR") or os.environ.get("TMPDIR") or "").strip()
    if base:
        return expand_path(base) / "miko"
    return pathlib.Path(tempfile.gettempdir()).resolve() / "miko"


def _candidate_config_paths():
    cands = []
    env_cfg = (os.environ.get("MIKO_CONFIG") or "").strip()
    if env_cfg:
        cands.append(expand_path(env_cfg))
    cands.append(get_state_dir() / "config.json")
    cands.append(get_home_dir() / ".config" / "miko" / "config.json")
    return cands


def get_config_path() -> pathlib.Path:
    for p in _candidate_config_paths():
        if p.is_file():
            return p
    return get_state_dir() / "config.json"


def get_config(reload: bool = False) -> dict:
    global _CACHED_PATH, _CACHED_MTIME, _CACHED_DATA
    cfg_path = get_config_path()
    try:
        mtime = cfg_path.stat().st_mtime if cfg_path.is_file() else None
    except OSError:
        mtime = None

    with _LOCK:
        if not reload and _CACHED_DATA is not None and _CACHED_PATH == cfg_path and _CACHED_MTIME == mtime:
            return _CACHED_DATA
        raw = {}
        if cfg_path.is_file():
            try:
                loaded = json.loads(cfg_path.read_text(encoding="utf-8"))
                if isinstance(loaded, dict):
                    raw = loaded
            except Exception as exc:
                LOG.warning("Failed reading config %s: %s", cfg_path, exc)
        merged = _deep_merge(DEFAULT_CONFIG, raw)
        _CACHED_PATH = cfg_path
        _CACHED_MTIME = mtime
        _CACHED_DATA = merged
        return merged


def save_config_patch(patch: dict) -> dict:
    cfg_path = get_config_path()
    existing = {}
    if cfg_path.is_file():
        try:
            loaded = json.loads(cfg_path.read_text(encoding="utf-8"))
            if isinstance(loaded, dict):
                existing = loaded
        except Exception:
            existing = {}
    updated = _deep_merge(existing, patch or {})
    cfg_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = cfg_path.with_suffix(".tmp")
    tmp.write_text(json.dumps(updated, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(str(tmp), str(cfg_path))
    return get_config(reload=True)


def get_local_worker_enabled() -> bool:
    with _LOCK:
        if "local_worker_enabled" in _CLI_OVERRIDES:
            return bool(_CLI_OVERRIDES["local_worker_enabled"])
    env_val = (os.environ.get("MIKO_LOCAL_WORKER") or "").strip().lower()
    if env_val in ("0", "false", "no", "off"):
        return False
    if env_val in ("1", "true", "yes", "on"):
        return True
    return bool(get_config().get("local_worker", {}).get("enabled", True))


def get_local_node_name() -> str:
    cfg_name = (get_config().get("local_worker", {}).get("name") or "").strip()
    if cfg_name:
        return cfg_name
    env_name = (os.environ.get("MIKO_NODE_NAME") or "").strip()
    if env_name:
        return env_name
    return f"Local ({socket.gethostname()})"


def get_workspace_roots() -> list:
    roots = get_config().get("local_worker", {}).get("workspace_roots") or ["~/Code", "~"]
    out = []
    seen = set()
    for r in roots:
        p = expand_path(r)
        sp = str(p)
        if sp not in seen and p.is_dir():
            seen.add(sp)
            out.append(p)
    if not out:
        out.append(get_home_dir())
    return out


def get_default_code_dir() -> pathlib.Path:
    for r in get_workspace_roots():
        if r != get_home_dir() and r.is_dir():
            return r
    code = get_home_dir() / "Code"
    return code if code.is_dir() else get_home_dir()


def get_allowed_image_roots() -> tuple:
    roots = get_config().get("local_worker", {}).get("allowed_image_roots") or []
    out = []
    for r in roots:
        out.append(expand_path(r))
    out.append(get_state_dir())
    out.append(get_tmp_dir())
    return tuple(dict.fromkeys(out))


def get_wiki_root() -> pathlib.Path:
    env_val = (os.environ.get("MIKO_WIKI_ROOT") or "").strip()
    if env_val:
        return expand_path(env_val)
    cfg_val = (get_config().get("integrations", {}).get("memory_wiki", {}).get("root") or "").strip()
    if cfg_val:
        return expand_path(cfg_val)
    return (get_home_dir() / "Documents" / "miko-memory-wiki").resolve()


def get_wiki_archive_dir() -> pathlib.Path:
    cfg_val = (get_config().get("integrations", {}).get("memory_wiki", {}).get("archive_dir") or "").strip()
    if cfg_val:
        return expand_path(cfg_val)
    return (get_home_dir() / "Documents" / "miko-memory-archive" / "meetings").resolve()


def get_worktree_base_dir() -> str:
    env_val = (os.environ.get("MIKO_WORKTREE_ROOT") or "").strip()
    if env_val:
        return str(expand_path(env_val))
    cfg_val = (get_config().get("integrations", {}).get("worktree", {}).get("base_dir") or "").strip()
    if cfg_val:
        return str(expand_path(cfg_val))
    return str((get_state_dir() / "worktrees").resolve())


def get_worktree_branch_prefix() -> str:
    env_val = (os.environ.get("MIKO_WORKTREE_BRANCH_PREFIX") or "").strip()
    if env_val:
        return env_val
    cfg_val = (get_config().get("integrations", {}).get("worktree", {}).get("branch_prefix") or "").strip()
    return cfg_val or "miko/"


def get_http_proxy() -> str:
    for env_k in ("HTTPS_PROXY", "https_proxy", "HTTP_PROXY", "http_proxy"):
        v = (os.environ.get(env_k) or "").strip()
        if v:
            return v
    return (get_config().get("network", {}).get("http_proxy") or "").strip()


def find_binary(name: str, extra_dirs=None) -> str:
    if not name:
        return ""
    if os.path.sep in name:
        p = expand_path(name)
        return str(p) if p.is_file() and os.access(str(p), os.X_OK) else ""
    home = get_home_dir()
    search = [
        str(home / ".local" / "bin"),
        str(home / ".npm-global" / "bin"),
        "/opt/homebrew/bin",
        "/usr/local/bin",
        "/usr/bin",
        "/bin",
    ]
    if extra_dirs:
        search = list(extra_dirs) + search
    path_str = os.pathsep.join(search + [os.environ.get("PATH", "")])
    found = shutil.which(name, path=path_str)
    return found or ""


def get_lark_bin() -> str:
    cfg_bin = (get_config().get("integrations", {}).get("feishu", {}).get("lark_bin") or "").strip()
    if cfg_bin:
        p = expand_path(cfg_bin)
        return str(p) if p.is_file() else ""
    return find_binary("lark-cli")


def is_feishu_enabled() -> bool:
    mode = get_config().get("integrations", {}).get("feishu", {}).get("enabled", "auto")
    if mode is False or str(mode).lower() in ("false", "0", "off", "no"):
        return False
    if mode is True or str(mode).lower() in ("true", "1", "on", "yes"):
        return True
    return bool(get_lark_bin())


def get_project_aliases() -> dict:
    aliases = get_config().get("project_aliases")
    return dict(aliases) if isinstance(aliases, dict) else {}


def get_repo_intent_rules() -> list:
    rules = get_config().get("repo_intent_rules")
    return list(rules) if isinstance(rules, list) else []


def get_lan_ip_hint() -> str:
    env_url = (os.environ.get("MIKO_PUBLIC_URL") or "").strip()
    if env_url:
        return env_url
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        try:
            s.connect(("8.8.8.8", 80))
            ip = s.getsockname()[0]
        finally:
            s.close()
        if ip and not ip.startswith("127."):
            return ip
    except Exception:
        pass
    return "127.0.0.1"
