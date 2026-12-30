#!/usr/bin/env python3
"""Miko built-in SessionStart hook for Shared Compiled Wiki memory (Agy / Codex).

Reads Miko's mirrored `memory_wiki_config.json` in ~1ms (zero SQLite lock / zero server dependency).
- Respects `enabled`: when disabled, immediately returns `{}` so no CLI injects shared memory.
- Uses the user-configured `root` directory dynamically.
- Skips duplicate injection when `BOTMUX_WIKI_ROOT` is already set by Botmux.
- Fail-open: always returns valid JSON and exit code 0.
"""
import argparse
import json
import os
import sys
from pathlib import Path

HOME_DIR = Path.home().resolve()
DEFAULT_CONFIG_PATHS = (
    Path(os.environ.get("MIKO_MEMORY_CONFIG", "")) if os.environ.get("MIKO_MEMORY_CONFIG") else None,
    HOME_DIR / ".local/share/miko/data/memory_wiki_config.json",
    HOME_DIR / ".local/share/personal-agent-studio/data/memory_wiki_config.json",
    HOME_DIR / ".config/miko/memory_wiki_config.json",
)
DEFAULT_WIKI_ROOT = HOME_DIR / "Documents/miko-memory-wiki"
MAX_INDEX_LINES = 200
MAX_INDEX_BYTES = 12 * 1024
MAX_INBOX_ITEMS = 50
MAX_LOG_ENTRIES = 15


def load_config() -> dict:
    for p in DEFAULT_CONFIG_PATHS:
        if p and p.is_file():
            try:
                data = json.loads(p.read_text(encoding="utf-8"))
                if isinstance(data, dict):
                    return data
            except Exception:
                continue
    return {
        "enabled": (DEFAULT_WIKI_ROOT / "index.md").is_file(),
        "root": str(DEFAULT_WIKI_ROOT),
    }


def read_bounded_text(path: Path, max_lines: int, max_bytes: int) -> str:
    if not path.is_file() or path.is_symlink():
        return ""
    raw = path.read_bytes()[: max_bytes + 512]
    text = raw.decode("utf-8", errors="ignore")
    lines = text.splitlines()
    if len(lines) > max_lines:
        lines = lines[:max_lines] + ["... (truncated)"]
    out = "\n".join(lines).strip()
    encoded = out.encode("utf-8")
    if len(encoded) > max_bytes:
        out = encoded[:max_bytes].decode("utf-8", errors="ignore").rstrip() + "\n... (truncated)"
    return out


def collect_inbox_titles(wiki_root: Path) -> list:
    inbox_dir = wiki_root / "inbox"
    if not inbox_dir.is_dir():
        return []
    items = []
    for p in sorted(inbox_dir.glob("*.md"), reverse=True):
        if p.name.lower() == "readme.md" or p.is_symlink():
            continue
        title = p.stem
        try:
            for line in p.read_text(encoding="utf-8", errors="ignore").splitlines()[:20]:
                if line.startswith("title:"):
                    val = line.split(":", 1)[1].strip().strip('"').strip("'")
                    if val:
                        title = val
                        break
                if line.startswith("# "):
                    title = line[2:].strip()
                    break
        except Exception:
            pass
        items.append(f"- `{p.name}`: {title}")
        if len(items) >= MAX_INBOX_ITEMS:
            break
    return items


def collect_recent_log_titles(wiki_root: Path) -> list:
    log_path = wiki_root / "log.md"
    if not log_path.is_file() or log_path.is_symlink():
        return []
    headings = []
    try:
        for line in log_path.read_text(encoding="utf-8", errors="ignore").splitlines():
            if line.startswith("## ["):
                headings.append(f"- {line[3:].strip()}")
    except Exception:
        return []
    return headings[-MAX_LOG_ENTRIES:]


def build_context(wiki_root: Path) -> str:
    if not wiki_root.is_dir():
        return ""
    index_text = read_bounded_text(wiki_root / "index.md", MAX_INDEX_LINES, MAX_INDEX_BYTES)
    if not index_text:
        return ""
    parts = [
        f'<shared_compiled_wiki root="{wiki_root}" index="{wiki_root / "index.md"}">',
        "<instruction>Miko Shared Long-Term Memory (Compiled Wiki) across codex, codex-ark, agy, agy-ark, and Miko Studio. "
        "Load linked L2 pages under root on demand. Never edit index.md or formal pages directly during normal sessions; "
        "for high-reuse personal preferences, decisions, pitfalls, or meeting takeaways, append a <=50-line sanitized note "
        f"under {wiki_root / 'inbox'}/ (no secrets or raw Feishu IDs). Memory is a pointer; always verify code/runtime against ground truth.</instruction>",
        index_text,
    ]
    inbox_items = collect_inbox_titles(wiki_root)
    if inbox_items:
        parts.append("\n### Pending Inbox Notes (today / uncurated)\n" + "\n".join(inbox_items))
    log_items = collect_recent_log_titles(wiki_root)
    if log_items:
        parts.append("\n### Recent Wiki Log\n" + "\n".join(log_items))
    parts.append("</shared_compiled_wiki>")
    return "\n".join(parts)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--engine", choices=("codex", "agy"), required=True)
    args = parser.parse_args()

    try:
        if not sys.stdin.isatty():
            sys.stdin.read()
    except Exception:
        pass

    if os.environ.get("BOTMUX_WIKI_ROOT", "").strip():
        sys.stdout.write("{}\n")
        return 0

    cfg = load_config()
    if not cfg.get("enabled", True):
        sys.stdout.write("{}\n")
        return 0

    root_str = str(cfg.get("root") or "").strip()
    if not root_str:
        sys.stdout.write("{}\n")
        return 0

    ctx = build_context(Path(root_str))
    if not ctx:
        sys.stdout.write("{}\n")
        return 0

    if args.engine == "codex":
        payload = {
            "hookSpecificOutput": {
                "hookEventName": "SessionStart",
                "additionalContext": ctx,
            }
        }
    else:
        payload = {
            "injectSteps": [
                {
                    "systemMessage": {
                        "systemMessage": ctx,
                    }
                }
            ]
        }

    sys.stdout.write(json.dumps(payload, ensure_ascii=False) + "\n")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception:
        sys.stdout.write("{}\n")
        raise SystemExit(0)
