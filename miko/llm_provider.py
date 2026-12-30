"""Universal zero-dependency LLM HTTP client for Miko (OpenAI / Anthropic / Gemini / Ollama).

Used by:
- Proactive Radar deep paper & GitHub repository summarization
- Optional standalone System-1 Frontdesk when no local ACP CLI is installed
- Auxiliary short-text completions without hardcoding any proprietary proxy
"""
import json
import logging
import os
import pathlib
import urllib.error
import urllib.request

from miko.config import expand_path, get_config, get_http_proxy

LOG = logging.getLogger("personal-agent.llm")


def _read_key_from_file(path_str: str, json_field: str = "") -> str:
    if not path_str:
        return ""
    p = expand_path(path_str)
    if not p.is_file():
        return ""
    try:
        txt = p.read_text(encoding="utf-8").strip()
        if json_field:
            obj = json.loads(txt)
            if isinstance(obj, dict):
                return str(obj.get(json_field) or "").strip()
        return txt
    except Exception:
        return ""


def resolve_llm_provider() -> dict:
    """Resolve active LLM provider config from config.json or standard env vars."""
    cfg = get_config().get("llm_provider") or {}
    kind = (cfg.get("kind") or "").strip().lower()
    base_url = (cfg.get("base_url") or "").strip().rstrip("/")
    model = (cfg.get("model") or "").strip()
    fallbacks = [m for m in (cfg.get("fallback_models") or []) if m]
    api_key = (cfg.get("api_key") or "").strip()
    if not api_key and cfg.get("api_key_env"):
        api_key = (os.environ.get(str(cfg["api_key_env"]).strip()) or "").strip()
    if not api_key and cfg.get("api_key_file"):
        api_key = _read_key_from_file(cfg.get("api_key_file"), cfg.get("api_key_json_field") or "")

    # Auto-detect from standard environment variables if not explicitly configured
    if not kind:
        if os.environ.get("OPENAI_API_KEY"):
            kind = "openai"
            api_key = os.environ["OPENAI_API_KEY"].strip()
            base_url = (os.environ.get("OPENAI_BASE_URL") or "https://api.openai.com/v1").rstrip("/")
            model = model or os.environ.get("MIKO_LLM_MODEL", "gpt-4o-mini")
        elif os.environ.get("ANTHROPIC_API_KEY"):
            kind = "anthropic"
            api_key = os.environ["ANTHROPIC_API_KEY"].strip()
            base_url = (os.environ.get("ANTHROPIC_BASE_URL") or "https://api.anthropic.com").rstrip("/")
            model = model or os.environ.get("MIKO_LLM_MODEL", "claude-3-5-haiku-latest")
        elif os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY"):
            kind = "gemini"
            api_key = (os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY") or "").strip()
            base_url = (
                os.environ.get("GOOGLE_GEMINI_BASE_URL")
                or "https://generativelanguage.googleapis.com"
            ).rstrip("/")
            model = model or os.environ.get("MIKO_LLM_MODEL", "gemini-2.5-flash")
        elif os.environ.get("OLLAMA_HOST"):
            kind = "ollama"
            base_url = os.environ["OLLAMA_HOST"].strip().rstrip("/")
            model = model or os.environ.get("MIKO_LLM_MODEL", "llama3.2")

    return {
        "configured": bool(kind and (api_key or kind == "ollama")),
        "kind": kind,
        "base_url": base_url,
        "api_key": api_key,
        "model": model,
        "fallback_models": fallbacks,
    }


def _http_post_json(url: str, headers: dict, payload: dict, timeout: float = 25.0) -> dict:
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    hdrs = {"Content-Type": "application/json", **headers}
    req = urllib.request.Request(url, data=body, headers=hdrs, method="POST")
    # Never send loopback traffic through HTTP proxy
    is_local = any(h in url for h in ("127.0.0.1", "localhost", "[::1]"))
    if is_local:
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    else:
        proxy = get_http_proxy()
        opener = (
            urllib.request.build_opener(urllib.request.ProxyHandler({"http": proxy, "https": proxy}))
            if proxy
            else urllib.request.build_opener()
        )
    with opener.open(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8", errors="replace"))


def generate_text(
    prompt: str,
    system_prompt: str = "",
    temperature: float = 0.2,
    max_tokens: int = 800,
    timeout: float = 25.0,
) -> str:
    """Call configured generic LLM provider and return plain text (empty string if unavailable)."""
    prov = resolve_llm_provider()
    if not prov["configured"]:
        return ""

    kind = prov["kind"]
    base = prov["base_url"]
    key = prov["api_key"]
    models = [m for m in [prov["model"], *prov["fallback_models"]] if m]
    if not models:
        return ""

    for model in models:
        try:
            if kind in ("gemini", "gemini_proxy"):
                root = base or "https://generativelanguage.googleapis.com"
                if "/v1beta/models" in root:
                    url = f"{root}/{model}:generateContent"
                else:
                    url = f"{root}/v1beta/models/{model}:generateContent"
                payload = {
                    "contents": [{"role": "user", "parts": [{"text": prompt}]}],
                    "generationConfig": {"temperature": temperature, "maxOutputTokens": max_tokens},
                }
                if system_prompt:
                    payload["systemInstruction"] = {"parts": [{"text": system_prompt}]}
                data = _http_post_json(url, {"x-goog-api-key": key}, payload, timeout=timeout)
                parts = (((data.get("candidates") or [{}])[0].get("content") or {}).get("parts")) or []
                txt = "".join(p.get("text", "") for p in parts if not p.get("thought")).strip()
                if txt:
                    return txt

            elif kind == "openai":
                root = base or "https://api.openai.com/v1"
                url = f"{root}/chat/completions" if not root.endswith("/chat/completions") else root
                msgs = []
                if system_prompt:
                    msgs.append({"role": "system", "content": system_prompt})
                msgs.append({"role": "user", "content": prompt})
                data = _http_post_json(
                    url,
                    {"Authorization": f"Bearer {key}"},
                    {"model": model, "messages": msgs, "temperature": temperature, "max_tokens": max_tokens},
                    timeout=timeout,
                )
                txt = (((data.get("choices") or [{}])[0].get("message") or {}).get("content") or "").strip()
                if txt:
                    return txt

            elif kind == "anthropic":
                root = base or "https://api.anthropic.com"
                url = f"{root}/v1/messages"
                payload = {
                    "model": model,
                    "max_tokens": max_tokens,
                    "temperature": temperature,
                    "messages": [{"role": "user", "content": prompt}],
                }
                if system_prompt:
                    payload["system"] = system_prompt
                data = _http_post_json(
                    url,
                    {"x-api-key": key, "anthropic-version": "2023-06-01"},
                    payload,
                    timeout=timeout,
                )
                blocks = data.get("content") or []
                txt = "".join(b.get("text", "") for b in blocks if b.get("type") == "text").strip()
                if txt:
                    return txt

            elif kind == "ollama":
                root = base or "http://127.0.0.1:11434"
                url = f"{root}/api/chat"
                msgs = []
                if system_prompt:
                    msgs.append({"role": "system", "content": system_prompt})
                msgs.append({"role": "user", "content": prompt})
                data = _http_post_json(
                    url,
                    {},
                    {"model": model, "messages": msgs, "stream": False},
                    timeout=timeout,
                )
                txt = ((data.get("message") or {}).get("content") or "").strip()
                if txt:
                    return txt
        except Exception as exc:
            LOG.debug("LLM provider %s/%s failed: %s", kind, model, exc)
            continue
    return ""
