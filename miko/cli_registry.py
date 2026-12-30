"""Dynamic real model catalog loader & registry for local & custom AI CLIs.

Reads ground-truth model catalogs directly from each CLI's real config/cache/ACP:
  - agy       : live `agy acp` configOptions (Official OAuth)
  - codex     : ~/.codex/models_cache.json (Official OpenAI Codex)
  - claude    : Anthropic Claude Code CLI
  - Custom profiles (e.g. agy-ark, codex-ark, custom proxies) defined in config.json
    or auto-detected from local profile folders, tagged with `is_official: false`
    so the UI renders the dedicated sapphire-blue unofficial variant automatically.
"""
import json
import logging
import os
import pathlib
import re
import subprocess
import threading
import time
import urllib.request

from miko.config import expand_path, find_binary, get_config, get_home_dir

LOG = logging.getLogger("personal-agent.models")
REAL_HOME = get_home_dir()
AGY_BIN = pathlib.Path(find_binary("agy") or str(REAL_HOME / ".local/bin/agy"))
TOKEN_FILE = REAL_HOME / ".config/antigravity-ark/local_token.json"
ARK_HOME = REAL_HOME / ".local/share/agy-ark-home"

CLI_ORDER = ["agy", "agy-ark", "codex", "codex-ark", "claude"]

DEFAULT_PURPOSES = [
    {"id": "开发实现", "label": "开发实现", "icon": "code", "color": "#8ab4f8"},
    {"id": "调研分析", "label": "调研分析", "icon": "search", "color": "#c084fc"},
    {"id": "问题排查", "label": "问题排查", "icon": "bug", "color": "#f28b82"},
    {"id": "代码评审", "label": "代码评审", "icon": "review", "color": "#6dd58c"},
    {"id": "文档与纪要", "label": "文档与纪要", "icon": "doc", "color": "#f5b942"},
    {"id": "自动化巡检", "label": "自动化巡检", "icon": "radar", "color": "#38bdf8"},
    {"id": "Botmux", "label": "Botmux", "icon": "bot", "color": "#2dd4bf"},
    {"id": "日常协作", "label": "日常协作", "icon": "spark", "color": "#a1a1aa"},
]

# Static fallback only used if a CLI binary/file is temporarily unreachable
_FALLBACK_MODELS = {
    "agy-ark": (
        "gemini-4-neon",
        ["low", "medium", "high", "xhigh"],
        [
            {"id": "gemini-4-neon", "label": "Gemini 4 Neon", "efforts": ["low", "medium", "high", "xhigh"]},
            {"id": "gemini-4-carbon", "label": "Gemini 4 Carbon", "efforts": ["low", "medium", "high", "xhigh"]},
            {"id": "gemini-4-hydrogen", "label": "Gemini 4 Hydrogen", "efforts": ["low", "medium", "high", "xhigh"]},
            {"id": "gemini-4-argon", "label": "Gemini 4 Argon", "efforts": ["low", "medium", "high", "xhigh"]},
        ],
    ),
    "agy": (
        "gemini-4-neon",
        ["low", "medium", "high", "xhigh"],
        [
            {"id": "gemini-4-neon", "label": "Gemini Neon", "efforts": ["low", "medium", "high", "xhigh"]},
            {"id": "gemini-4-carbon", "label": "Gemini Carbon", "efforts": ["low", "medium", "high", "xhigh"]},
            {"id": "gemini-helium", "label": "Gemini Helium", "efforts": ["low", "medium", "high", "xhigh"]},
            {"id": "gemini-4-hydrogen", "label": "Gemini Hydrogen", "efforts": ["low", "medium", "high", "xhigh"]},
        ],
    ),
    "codex": (
        "gpt-6.1-sol",
        ["low", "medium", "high", "xhigh"],
        [{"id": "gpt-6.1-sol", "label": "GPT-6.1-Sol", "efforts": ["low", "medium", "high", "xhigh"]}],
    ),
    "codex-ark": (
        "deepseek-v4.1-flash-1214",
        ["low", "medium", "high", "max"],
        [{"id": "deepseek-v4.1-flash-1214", "label": "deepseek-v4.1-flash-1214", "efforts": ["low", "high", "max", "none"]}],
    ),
    "claude": (
        "claude-sonnet-4-6",
        ["low", "medium", "high"],
        [
            {"id": "claude-sonnet-4-6", "label": "Claude Sonnet", "efforts": ["low", "medium", "high"]},
            {"id": "claude-opus-4-6", "label": "Claude Opus", "efforts": ["low", "medium", "high"]},
        ],
    ),
}

_REMOTE_CLI_RE = re.compile(r"^w:([a-zA-Z0-9_-]{3,48}):(agy|agy-ark|codex|codex-ark|claude)$")


def parse_remote_cli_type(cli_type):
    """Parse remote worker CLI ID `w:<node_id>:<base_cli>` -> (node_id, base_cli) or (None, None)."""
    raw = (cli_type or "").strip()
    m = _REMOTE_CLI_RE.match(raw)
    if not m:
        return None, None
    return m.group(1), m.group(2)


def is_remote_cli_type(cli_type):
    node_id, _ = parse_remote_cli_type(cli_type)
    return bool(node_id)

_BASE_PROFILES = {
    "agy-ark": {
        "id": "agy-ark",
        "brand_family": "agy",
        "is_official": False,
        "name": "Antigravity · Ark",
        "short": "Agy·Ark",
        "vendor": "Antigravity (Custom Proxy)",
        "protocol": "acp",
        "color": "#3b82f6",
        "bg": "rgba(59, 130, 246, 0.14)",
        "border": "rgba(59, 130, 246, 0.34)",
        "default_effort": "high",
    },
    "agy": {
        "id": "agy",
        "brand_family": "agy",
        "is_official": True,
        "name": "Antigravity",
        "short": "Agy",
        "vendor": "Antigravity (Official OAuth)",
        "protocol": "acp",
        "color": "#6dd58c",
        "bg": "rgba(109, 213, 140, 0.14)",
        "border": "rgba(109, 213, 140, 0.34)",
        "default_effort": "high",
    },
    "codex": {
        "id": "codex",
        "brand_family": "codex",
        "is_official": True,
        "name": "Codex",
        "short": "Codex",
        "vendor": "OpenAI Codex (~/.codex)",
        "protocol": "codex_exec",
        "color": "#34d399",
        "bg": "rgba(52, 211, 153, 0.14)",
        "border": "rgba(52, 211, 153, 0.34)",
        "default_effort": "high",
    },
    "codex-ark": {
        "id": "codex-ark",
        "brand_family": "codex",
        "is_official": False,
        "name": "Codex · Ark",
        "short": "Codex·Ark",
        "vendor": "Codex Custom Endpoint (~/.codex-ark)",
        "protocol": "codex_exec",
        "color": "#3b82f6",
        "bg": "rgba(59, 130, 246, 0.14)",
        "border": "rgba(59, 130, 246, 0.34)",
        "default_effort": "high",
    },
    "claude": {
        "id": "claude",
        "brand_family": "claude",
        "is_official": True,
        "name": "Claude Code",
        "short": "Claude",
        "vendor": "Anthropic Claude Code",
        "protocol": "claude_exec",
        "color": "#d97757",
        "bg": "rgba(217, 119, 87, 0.14)",
        "border": "rgba(217, 119, 87, 0.34)",
        "default_effort": "high",
    },
}


def get_active_cli_order():
    """Return locally enabled/available CLI IDs in display order.

    Official CLIs are included when installed (or always keep at least one fallback);
    non-official custom profiles (e.g. agy-ark / codex-ark) are included only when
    configured in config.json or when their local profile directories exist on disk.
    """
    cfg_profiles = get_config().get("cli_profiles") or {}
    home = get_home_dir()
    order = []

    def _is_custom_enabled(cid, probe_path):
        c = cfg_profiles.get(cid)
        if isinstance(c, dict):
            return bool(c.get("enabled", True))
        return probe_path.exists()

    if find_binary("agy") or (home / ".gemini").exists():
        order.append("agy")
    if _is_custom_enabled("agy-ark", TOKEN_FILE):
        order.append("agy-ark")
    if find_binary("codex") or (home / ".codex").exists():
        order.append("codex")
    if _is_custom_enabled("codex-ark", home / ".codex-ark/config.toml"):
        order.append("codex-ark")
    if find_binary("claude") or (home / ".claude").exists():
        order.append("claude")

    # Append any additional user-defined custom profiles from config.json
    for cid, c in cfg_profiles.items():
        if cid.startswith("_") or cid in order or not isinstance(c, dict):
            continue
        if c.get("enabled", True):
            order.append(cid)

    if not order:
        order = ["agy", "codex", "claude"]
    return order

_CATALOG_LOCK = threading.RLock()
_ACP_CACHE = {}  # cli_type -> {"ts": float, "default_model": str, "efforts": list, "models": list}
_ACP_CACHE_TTL = 600


def _read_toml_default_model(path):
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


def _load_codex_json_models(json_path, config_toml_path, include_hidden=False):
    default_model = _read_toml_default_model(config_toml_path)
    if not json_path.is_file():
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
            vis = (m.get("visibility") or "list").lower()
            if not include_hidden and vis == "hide":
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
            "source": str(json_path),
        }
    except Exception as exc:
        LOG.warning("Failed reading codex catalog %s: %s", json_path, exc)
        return None


def _fetch_ark_proxy_base_models():
    """Return set of base model slugs actively served by local Ark 18750 proxy."""
    out = set()
    try:
        tok = json.loads(TOKEN_FILE.read_text())["local_token"]
        req = urllib.request.Request("http://127.0.0.1:18750/v1beta/models", headers={"x-goog-api-key": tok})
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        with opener.open(req, timeout=2.0) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        for m in data.get("models") or []:
            name = (m.get("name") or "").replace("models/", "")
            for suf in ("-low", "-medium", "-high", "-xhigh"):
                if name.endswith(suf):
                    name = name[: -len(suf)]
                    break
            if name:
                out.add(name)
    except Exception:
        pass
    return out


def probe_acp_catalog(cli_type):
    """Probe live ACP `session/new` configOptions for `agy` or `agy-ark`."""
    if not AGY_BIN.is_file():
        return None
    env = os.environ.copy()
    env.pop("DBUS_SESSION_BUS_ADDRESS", None)
    no_proxy = env.get("NO_PROXY", "")
    parts = [p for p in no_proxy.split(",") if p]
    for h in ("127.0.0.1", "localhost"):
        if h not in parts:
            parts.insert(0, h)
    env["NO_PROXY"] = ",".join(parts)
    env["no_proxy"] = env["NO_PROXY"]

    if cli_type == "agy-ark":
        if not TOKEN_FILE.is_file():
            return None
        tok = json.loads(TOKEN_FILE.read_text())["local_token"]
        env["HOME"] = str(ARK_HOME)
        env["GEMINI_API_KEY"] = tok
        env["GOOGLE_GEMINI_BASE_URL"] = "http://127.0.0.1:18750"
        env.pop("GOOGLE_API_KEY", None)
    else:
        env["HOME"] = str(REAL_HOME)
        env.pop("GEMINI_API_KEY", None)
        env.pop("GOOGLE_GEMINI_BASE_URL", None)
        env.pop("GOOGLE_API_KEY", None)

    proc = None
    try:
        proc = subprocess.Popen(
            [str(AGY_BIN), "acp", "--process-per-session"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True,
            bufsize=1,
            env=env,
        )

        def call(rid, method, params, timeout=15):
            proc.stdin.write(json.dumps({"jsonrpc": "2.0", "id": rid, "method": method, "params": params}) + "\n")
            proc.stdin.flush()
            t0 = time.time()
            while time.time() - t0 < timeout:
                line = proc.stdout.readline()
                if not line:
                    break
                try:
                    msg = json.loads(line)
                except ValueError:
                    continue
                if msg.get("id") == rid and "method" not in msg:
                    return msg
            return None

        r1 = call(1, "initialize", {"protocolVersion": 1, "clientCapabilities": {}}, timeout=12)
        if not r1 or "error" in r1:
            return None
        r2 = call(2, "session/new", {"cwd": str(REAL_HOME), "mcpServers": []}, timeout=15)
        if not r2 or "result" not in r2:
            return None
        cfg = r2["result"].get("configOptions") or []
        efforts = ["low", "medium", "high", "xhigh"]
        models = []
        default_model = "gemini-4-neon"
        for c in cfg:
            cid = c.get("id")
            if cid == "thought_level":
                ef_opts = [o.get("value") for o in (c.get("options") or []) if o.get("value")]
                if ef_opts:
                    efforts = ef_opts
            elif cid == "model":
                default_model = c.get("currentValue") or default_model
                for o in c.get("options") or []:
                    val = o.get("value")
                    if val:
                        models.append({"id": val, "label": o.get("name") or val})

        if cli_type == "agy-ark":
            ark_live = _fetch_ark_proxy_base_models()
            if ark_live:
                for m in models:
                    if m["id"] in ark_live:
                        m["arkBacked"] = True
                        m["label"] = f"{m['label']} (Ark 18750)"
                # Put Ark-backed models first so user immediately sees which models route cleanly through 18750
                models.sort(key=lambda m: (0 if m.get("arkBacked") else 1))

        for m in models:
            m["efforts"] = list(efforts)
        if not models:
            return None
        return {
            "ts": time.time(),
            "default_model": default_model,
            "efforts": efforts,
            "models": models,
            "source": "live-acp",
        }
    except Exception as exc:
        LOG.warning("ACP catalog probe failed for %s: %s", cli_type, exc)
        return None
    finally:
        if proc and proc.poll() is None:
            try:
                proc.terminate()
                proc.wait(timeout=2)
            except Exception:
                try:
                    proc.kill()
                except Exception:
                    pass


def update_acp_catalog_from_config_options(cli_type, config_options):
    """Update cached ACP catalog live whenever EngineManager runs session/new (zero extra cost)."""
    if not config_options:
        return
    efforts = ["low", "medium", "high", "xhigh"]
    models = []
    default_model = "gemini-4-neon"
    for c in config_options:
        cid = c.get("id")
        if cid == "thought_level":
            ef = [o.get("value") for o in (c.get("options") or []) if o.get("value")]
            if ef:
                efforts = ef
        elif cid == "model":
            default_model = c.get("currentValue") or default_model
            for o in c.get("options") or []:
                val = o.get("value")
                if val:
                    models.append({"id": val, "label": o.get("name") or val})
    if not models:
        return
    if cli_type == "agy-ark":
        ark_live = _fetch_ark_proxy_base_models()
        if ark_live:
            for m in models:
                if m["id"] in ark_live:
                    m["arkBacked"] = True
                    m["label"] = f"{m['label']} (Ark 18750)"
            models.sort(key=lambda m: (0 if m.get("arkBacked") else 1))
    for m in models:
        m["efforts"] = list(efforts)
    with _CATALOG_LOCK:
        _ACP_CACHE[cli_type] = {
            "ts": time.time(),
            "default_model": default_model,
            "efforts": efforts,
            "models": models,
            "source": "live-acp",
        }


def refresh_all_catalogs(probe_acp=True):
    """Force refresh real catalogs for all 4 CLIs."""
    if probe_acp:
        for ct in ("agy", "agy-ark"):
            res = probe_acp_catalog(ct)
            if res:
                with _CATALOG_LOCK:
                    _ACP_CACHE[ct] = res
    return get_cli_profiles(allow_probe=False)


def get_cli_profiles(allow_probe=False):
    """Build live CLI_PROFILES dict using real local catalogs + custom config profiles."""
    cfg_profiles = get_config().get("cli_profiles") or {}
    profiles = {}
    all_cids = list(dict.fromkeys([*CLI_ORDER, *get_active_cli_order()]))
    for cid in all_cids:
        if cid in _BASE_PROFILES:
            base = dict(_BASE_PROFILES[cid])
        else:
            c = cfg_profiles.get(cid) or {}
            bf = (c.get("base_cli") or c.get("brand_family") or "custom").strip().lower()
            is_off = bool(c.get("is_official", False))
            base = {
                "id": cid,
                "brand_family": bf,
                "is_official": is_off,
                "name": c.get("name") or cid,
                "short": c.get("short") or cid,
                "vendor": c.get("vendor") or "Custom CLI Profile",
                "protocol": c.get("protocol") or ("acp" if bf == "agy" else ("claude_exec" if bf == "claude" else "codex_exec")),
                "color": c.get("color") or ("#3b82f6" if not is_off else "#6dd58c"),
                "bg": "rgba(59, 130, 246, 0.14)",
                "border": "rgba(59, 130, 246, 0.34)",
                "default_effort": "high",
            }
        # Apply config overrides if provided
        c_ov = cfg_profiles.get(cid)
        if isinstance(c_ov, dict):
            for k in ("name", "short", "vendor", "color", "is_official", "brand_family"):
                if k in c_ov and c_ov[k] is not None and c_ov[k] != "":
                    base[k] = c_ov[k]
        loaded = None
        if cid == "codex-ark":
            ch = expand_path((c_ov or {}).get("codex_home") or "~/.codex-ark") if isinstance(c_ov, dict) else (REAL_HOME / ".codex-ark")
            loaded = _load_codex_json_models(
                ch / "models.json",
                ch / "config.toml",
                include_hidden=False,
            )
        elif cid == "codex":
            loaded = _load_codex_json_models(
                REAL_HOME / ".codex/models_cache.json",
                REAL_HOME / ".codex/config.toml",
                include_hidden=False,
            )
        elif cid in ("agy", "agy-ark"):
            with _CATALOG_LOCK:
                cached = _ACP_CACHE.get(cid)
            if cached and (time.time() - cached["ts"]) < _ACP_CACHE_TTL:
                loaded = cached
            elif allow_probe:
                probed = probe_acp_catalog(cid)
                if probed:
                    with _CATALOG_LOCK:
                        _ACP_CACHE[cid] = probed
                    loaded = probed
                elif cached:
                    loaded = cached
            elif cached:
                loaded = cached

        if loaded:
            base["default_model"] = loaded["default_model"]
            base["efforts"] = loaded["efforts"]
            base["models"] = loaded["models"]
            base["catalog_source"] = loaded.get("source", "live")
        else:
            fb_key = cid if cid in _FALLBACK_MODELS else (base.get("brand_family") if base.get("brand_family") in _FALLBACK_MODELS else "agy")
            dm, efs, ms = _FALLBACK_MODELS[fb_key]
            base["default_model"] = dm
            base["efforts"] = list(efs)
            base["models"] = list(ms)
            base["catalog_source"] = "fallback"
        profiles[cid] = base
    return profiles


# Keep a live property-like snapshot for static imports
CLI_PROFILES = get_cli_profiles(allow_probe=False)


def normalize_cli_type(cli_type):
    raw = (cli_type or "").strip()
    node_id, base_cli = parse_remote_cli_type(raw)
    if node_id and base_cli:
        return f"w:{node_id}:{base_cli}"
    val = raw.lower()
    if val in _BASE_PROFILES:
        return val
    aliases = {
        "antigravity-ark": "agy-ark",
        "agy_ark": "agy-ark",
        "antigravity": "agy",
        "openai-codex": "codex",
        "codex_ark": "codex-ark",
        "claude-code": "claude",
        "claude_code": "claude",
    }
    cfg_profiles = get_config().get("cli_profiles") or {}
    if val in cfg_profiles:
        return val
    return aliases.get(val, "agy")


def default_model_for_cli(cli_type):
    norm = normalize_cli_type(cli_type)
    node_id, base_cli = parse_remote_cli_type(norm)
    if node_id and base_cli:
        if base_cli in _FALLBACK_MODELS:
            return _FALLBACK_MODELS[base_cli][0]
        return "gemini-4-neon"
    profs = get_cli_profiles(allow_probe=False)
    return profs[norm]["default_model"]


def normalize_purpose(purpose):
    p = (purpose or "").strip()
    return p if p else "日常协作"


def format_prefixed_title(title, project_prefix=""):
    t = (title or "New Session").strip() or "New Session"
    pref = (project_prefix or "").strip().strip("[]").strip()
    if not pref:
        return t[:100]
    tag = f"[{pref}]"
    if t.startswith(tag):
        return t[:100]
    return f"{tag} {t}"[:100]
