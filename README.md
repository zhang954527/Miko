<div align="center">
  <img src="static/logo-mochi.png" alt="Miko" width="92" />
  <h1>Miko</h1>
  <p><strong>Never wait on an AI agent again. One personal agent for Antigravity, Codex &amp; Claude Code - real-time chat, background tasks &amp; phone access.</strong></p>
  <p>
    <strong>English</strong> ·
    <a href="docs/README.zh-CN.md">简体中文</a> ·
    <a href="docs/README.ja.md">日本語</a> ·
    <a href="docs/README.ko.md">한국어</a> ·
    <a href="worker/README.md">Worker Guide</a>
  </p>
  <p>
    <img src="https://img.shields.io/badge/Python-3.9+-3776ab?logo=python&logoColor=white" alt="Python 3.9+" />
    <img src="https://img.shields.io/badge/License-MIT-22c55e" alt="MIT License" />
    <img src="https://img.shields.io/badge/UI_Languages-8_(EN|ZH|JA|KO|FR|PT|ES|DE)-6366f1" alt="8 UI Languages" />
    <img src="https://img.shields.io/badge/Local--First-SQLite%20%2B%20Zero--Telemetry-0ea5e9" alt="Local First" />
  </p>
</div>

---

## Interface Preview

<p align="center">
  <img src="docs/assets/en/miko-hero-desktop.png" alt="Miko Desktop Light — Full-Duplex Chat, Task Inbox & Proactive Radar" width="100%" />
  <br />
  <em>Full-Duplex Main Chat (Light Theme) · Instant System-1 reply + structured background task result cards + docked Task Inbox + Proactive Radar</em>
</p>

<p align="center">
  <img src="docs/assets/en/miko-dark-workbench.png" alt="Miko Desktop Dark — Native CLI Coding Session & Split Files Workbench" width="100%" />
  <br />
  <em>Native CLI Coding Session (Dark Theme) · Isolated Git branch + integrated multi-tab Files &amp; Code Workbench</em>
</p>

<p align="center">
  <img src="docs/assets/en/miko-mobile-pwa.png" alt="Miko Mobile PWA — Dark Theme Chat & Warm Cream Multi-CLI Drawer" width="100%" />
  <br />
  <em>Mobile PWA (60fps) · Dark Theme full-duplex chat &amp; Warm Cream multi-CLI session drawer</em>
</p>

---

## Full-Duplex Dual-Loop Architecture

Most AI coding tools force you to **sit and wait** while a single agent blocks your prompt box. **Miko separates instant conversation from deep execution via a full-duplex dual-loop architecture:**

<p align="center">
  <img src="docs/assets/en/miko-dual-loop-architecture.svg" alt="Miko Full-Duplex Dual-Loop Architecture" width="100%" />
</p>

### How Real-Time Conversation & Routing Work

1. **Loop 1 — System-1 Fast Frontdesk (`< 1s` TTFT, Zero Tool Calls)**
   - Reads an in-memory `<dot_world_state>` snapshot (active background jobs, recent completions, pinned sessions, connected worker CLIs, and Shared Memory Wiki index) in ~2 ms.
   - Immediately streams a natural reply to your screen with organic IM cadence (`Sent → Read → Typing → Stream`) while keeping the input box **100% non-blocking** — you can ask follow-ups, switch topics, or interrupt at any time.
2. **Deterministic 5-Lane Intent Router (`<dot_action>` Trailer)**
   - **`direct_reply`** — Casual chat, knowledge Q&A, or progress checks complete immediately inside Loop 1.
   - **`spawn_bg_job`** — Lightweight read-only lookups (weather, calendar, quick checks) run in an invisible background worker and push concise result cards straight back to the main chat.
   - **`dispatch_session`** — Coding, debugging, code reviews, or deep research automatically spin up an isolated Session with optional **auto Git Worktree** + unified TODO, forwarding your **verbatim raw prompt & images** (zero prompt rewriting).
   - **`continue_session`** — Reuses an existing or pinned Session with its full history, working directory, and worktree intact.
   - **`steer / cancel`** — Mid-flight course correction or instant cancellation of any running background job.
3. **Loop 2 — System-2 Async Execution Plane & Real-Time Return Bus**
   - Schedules up to 24 concurrent CLI turns across **LocalWorker** and remote **Worker Nodes** (`pa_worker.py`).
   - Completed tasks flow back through the WebSocket + SQLite WAL Return Bus: concise summary cards land in your main stream, the docked **Task Inbox** syncs read/unread state across all devices in real time, and `<dot_world_state>` refreshes immediately so System-1 always knows what just finished.

---

## Why Miko?

- **Instant Chat, Zero Waiting** — Talk to Miko continuously without ever being blocked. Miko replies immediately, dispatches work in the background, runs tasks in parallel, auto-switches context, and reports back the moment results are ready.
- **Native Harness First — Direct CLI Integration, Zero Injection** — We believe each frontier model achieves peak reliability inside its own co-trained native harness. Rather than rebuilding a custom agent harness or injecting intrusive wrapper prompts and tool schemas, Miko connects **directly at the native CLI layer** (**Claude Code**, **OpenAI Codex**, **Antigravity / Gemini**, plus custom proxy endpoints) — preserving 100% of native toolchains, reasoning quality, MCP servers, hooks, skills, permissions, and **two-way terminal history sync**.
- **Clean, Intuitive UI & Fluid 60fps Animations** — Minimalist, crystal-clear interface built for effortless daily speed (one-click compact focused sidebar, non-intrusive floating task inbox, mobile edge-swipe gestures, 3 refined themes: Dark / Light / Cream), paired with silky 60fps micro-animations (smooth streaming cadence, sent/read receipt choreography, animated inbox dismissal, and zero-jump anchor-locked history scrolling) across desktop and mobile.
- **8 Built-In UI Languages** — Real-time interface switching across **8 languages**: **English, 简体中文, 日本語, 한국어, Français, Português, Español, and Deutsch** — with instant zero-reload switching right from the sidebar or Settings.
- **Subscribe & Auto-Push Radar** — Follow arXiv papers, GitHub repositories, Hacker News discussions, or open questions. Miko reads the actual paper or repo deeply and proactively pushes crisp 3-bullet takeaways straight to your main stream.
- **A True Personal All-Round Agent** — Not just a code wrapper. Coding, isolated Git worktrees, inline diff review, issue tracking, research, unified TODOs, cross-machine automation (MacBook + Linux server + GPU box), and a phone-ready PWA in one lightweight workspace.
- **Unified Cross-CLI Long-Term Memory** — Built-in Markdown Compiled Wiki shared across every CLI via `SessionStart` hooks and scheduled curation. Switch from Claude to Codex to Antigravity without repeating yourself.
- **Local-First & Privacy-Safe** — Runs on your own hardware or private VPS. Local SQLite WAL storage, PBKDF2 + `HttpOnly` cookie auth, outbound-only Worker WebSockets with local command allowlists and audit logs — zero cloud lock-in, zero telemetry.
- **Custom CLI Branding** — Official HD vector logos for official CLIs, automatic sapphire-blue variants for unofficial/proxy endpoints, plus per-CLI custom image upload & one-click monochrome tinting.

---

## Deployment Topology: Control Plane (Hub) + Unified Workers

Everything executes through a clean **Hub + Worker** model — even the machine running the Hub executes via a built-in `LocalWorker` (which can be disabled with `--no-local-worker` to run a pure cloud Control Plane):

- **Hub runs on one machine** (your workstation, Mac mini, NAS, or VPS) and directly serves the Web UI to all your browsers and phones.
- **Any machine with CLIs or tools joins as a Worker** — no inbound ports required on your laptop (`pa_worker.py` opens an outbound WebSocket with Bearer token auth, command allowlist / OS prompt approval, and local audit logging).

---

## Quick Start

### 1. One-Command Install with Your AI Agent (Recommended)

Already using **Claude Code**, **Codex**, **Antigravity**, or **Cursor**? Just hand the setup to your agent — copy this single command into your terminal (replace `claude` with `codex` or `agy` if preferred):

```bash
claude "Clone https://github.com/zhang954527/Miko.git into ~/Miko, create a Python 3.10+ virtualenv (.venv), install requirements.txt, check which coding CLIs (claude, codex, agy) are installed on this machine, start Miko Hub in the background (with optional systemd/LaunchAgent auto-start if suitable) on port 14500 (or the next free port), verify http://127.0.0.1:<port> returns HTTP 200, troubleshoot and fix any errors automatically, and reply with the ready-to-open URL and detected CLIs."
```

Or paste the prompt directly into any AI coding assistant (Cursor, Windsurf, VS Code Copilot, etc.):

```text
Install and deploy Miko (https://github.com/zhang954527/Miko.git) on this machine until it is up and running:
1. Clone the repo into ~/Miko (or update if it already exists).
2. Create a Python 3.10+ virtualenv (.venv) and install requirements.txt.
3. Detect available coding CLIs (claude, codex, agy, etc.) and report what's ready.
4. Start Miko Hub cleanly in the background on 127.0.0.1:14500 (auto-pick another port if busy) and verify HTTP 200.
5. Automatically diagnose and fix any environment or dependency issues, then give me the URL to open in my browser.
```

### 2. Manual Install & Launch Hub

```bash
git clone https://github.com/zhang954527/Miko.git
cd Miko
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Start Miko Hub (default: http://127.0.0.1:14500)
python3 -m miko
```

Open `http://127.0.0.1:14500` in your browser — on first launch, the **built-in setup screen** lets you create your passphrase right away (or run `./bin/pa-ctl passwd` from the terminal).

> **Pure Cloud / Headless Hub Mode** (no local CLIs on the Hub host):
> ```bash
> python3 -m miko --host 0.0.0.0 --port 14500 --no-local-worker
> ```

### 3. Docker Quick Start

```bash
cp config.example.json config.json
docker compose up -d
```

### 4. Connect Your MacBook or Remote Server as a Worker

In Miko Web UI → **Settings → Worker Nodes & CLIs**, enter a node name (e.g. `macbook-pro`) and copy the one-liner. Zero `pip install` needed — `pa_worker.py` uses **Python 3 standard library only**:

```bash
python3 ~/.local/bin/pa_worker.py \
  --server 'http://<your-hub-host>:14500' \
  --token '<pairing-token>' \
  --name 'macbook-pro' \
  --policy allowlist
```

See [worker/README.md](worker/README.md) for security policies (`allowlist` / `prompt` / `full`) and macOS LaunchAgent auto-start.

---

## Configuration

Copy `config.example.json` to `~/.local/share/miko/config.json` (or set `MIKO_CONFIG=/path/to/config.json`):

- **Universal LLM Provider** (for Radar deep summaries & auxiliary tasks): automatically picks up `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `GEMINI_API_KEY`, or `OLLAMA_HOST`, or configure `llm_provider` in `config.json`.
- **Custom / Proxy CLI Profiles**: declare any custom endpoint in `cli_profiles` with `"is_official": false` — Miko automatically assigns the sapphire-blue unofficial logo variant, and you can further customize any CLI's logo image or monochrome color in **Settings → Appearance & Logos**.
- **Optional Integrations**: GitHub / GitLab / Linear / Jira issues, Shared Compiled Wiki memory, and optional Feishu sync only appear when configured/available.

---

## Project Structure

```text
Miko/
├── miko/                 # Core Python Hub package (dual-loop frontdesk, orchestrator, SQLite store, worker hub)
├── static/               # Zero-build Web / PWA frontend (60fps UI, 8 languages, 3 themes)
├── worker/               # Zero-dependency remote worker agent (`pa_worker.py`) & setup guide
├── bin/                  # Local control CLI (`pa-ctl`) & shared memory hooks
├── docs/                 # Multi-language READMEs, architecture diagrams & screenshots
├── tests/                # Automated test suite
├── Dockerfile            # Container image for cloud/headless Hub deployment
├── docker-compose.yml    # Ready-to-run Docker Compose stack
├── pyproject.toml        # Python packaging & `miko-hub` entrypoint
└── server.py             # Compatibility launcher (`python3 -m miko` or `python3 server.py`)
```

---

## Security Model

Miko provides real terminal, file explorer, and CLI execution capabilities:
- **Loopback by default**: binds to `127.0.0.1:14500` unless you explicitly set `MIKO_HOST=0.0.0.0` or `--host dual`.
- **Recommended remote access**: expose via **Tailscale**, **Cloudflare Tunnel**, or a TLS reverse proxy (Caddy/Nginx) — never expose plain HTTP directly to the public internet.
- **Worker guardrails**: remote workers enforce `allowlist` (default), interactive OS approval (`prompt`), or scoped `full` mode with `--allowed-root` path boundaries and JSONL audit logs.

---

## Acknowledgements

- Inspired by and referencing ideas from [nwverse/persona](https://github.com/nwverse/persona) — thank you for the great inspiration on personal agent interaction design.

---

## License

[MIT License](LICENSE)
