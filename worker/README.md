# Miko Worker Client (`pa_worker.py`)

Lightweight, **zero-dependency** (Python 3.9+ standard library only) remote execution daemon for Miko. Runs on macOS (Apple Silicon / Intel) or any Linux machine, opens an **outbound persistent WebSocket** to your Miko Hub, auto-discovers local AI CLIs (`claude`, `codex`, `agy`, plus custom profiles) and system tools (`blender`, `ffmpeg`, `git`, `osascript`, etc.), and executes authorized sessions and commands under strict local guardrails.

## 1. Generate a Pairing Token on Hub

Choose any of the following:
- **Web UI (Recommended)**: Open **Settings → Worker Nodes & CLIs** → enter a node name (e.g. `macbook-pro`) → click **Generate Pairing Token & Command** and copy the one-liner.
- **Workbench Panel**: Open the right-hand **Nodes** tab → click **+ Add Node**.
- **Hub Terminal**:
  ```bash
  ./bin/pa-ctl node token-create --name macbook-pro
  ```

Once connected, discovered CLIs automatically appear in the sidebar (with a remote node badge) and become dispatchable by Miko's Main Agent.

## 2. Start on Your Laptop or Remote Machine (1 Minute)

1. Preview discovered capabilities locally (offline dry-run):
   ```bash
   python3 ~/.local/bin/pa_worker.py --scan-only
   ```
2. Connect to your Hub (press `Ctrl+C` anytime to disconnect; prefix `caffeinate -i` on macOS for long runs):
   ```bash
   python3 ~/.local/bin/pa_worker.py \
     --server 'http://<your-hub-host>:14500' \
     --token '<your-pairing-token>' \
     --name 'macbook-pro' \
     --policy allowlist
   ```
3. *(Optional)* Install as a macOS `LaunchAgent` (token saved with `0600` permissions in `~/.config/pa-worker/config.json`):
   ```bash
   python3 ~/.local/bin/pa_worker.py \
     --server 'http://<your-hub-host>:14500' \
     --token '<your-pairing-token>' \
     --name 'macbook-pro' \
     --policy allowlist \
     --install-launchagent
   ```

## 3. Local Security Policies (Enforced on Worker)

| `--policy` | Behavior | Recommended For |
| :--- | :--- | :--- |
| `allowlist` *(default)* | Only executes allowlisted `argv` commands (no `shell=True`); extend with `--allow <cmd>` | Everyday laptops & workstations |
| `prompt` | Auto-allows read-only inspection; shows a native macOS approval dialog (60s auto-deny) for writes/commands | Human-in-the-loop approval |
| `full` | Allows `argv` and `shell` commands (still scoped by `--allowed-root`) | Dedicated build/GPU servers |

- **Directory Sandbox**: `cwd`, `file_read`, and `file_write` default to `$HOME` (extend with `--allowed-root`).
- **Local Audit Log**: Every received job, allow/deny decision, exit code, and latency is appended to `~/.local/share/pa-worker/audit.jsonl`.
- **Instant Revoke**: Revoke any node immediately from the Web UI or via `./bin/pa-ctl node revoke <node_id>`.

## 4. Control Nodes from Hub CLI

```bash
# List LocalWorker + connected remote Worker nodes
./bin/pa-ctl node list

# Run a command on LocalWorker or any remote Worker
./bin/pa-ctl node exec local -- python3 --version
./bin/pa-ctl node exec macbook-pro -- blender --version

# Push/pull small files (<=10MB)
./bin/pa-ctl node push macbook-pro ./script.py ~/script.py
./bin/pa-ctl node pull macbook-pro ~/output.png ./output.png
```
