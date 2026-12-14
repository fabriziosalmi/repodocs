# occam-observer

An Out-of-Band, Event-Driven Git Telemetry Daemon

- Source: https://github.com/fabriziosalmi/occam-observer
- Site: https://fabriziosalmi.github.io/occam-observer/
- Language: Shell
- License: MIT
- Topics: daemon, developer-tools, devops, git, git-hooks, monitoring, observability, telemetry

**v0.3.0** · Changelog

> *Out-of-band, agent-friendly Git telemetry.*

Occam Observer watches a Git repository from the outside and turns every save
into structured telemetry: a health score, a severity-graded `check` verdict,
line-level violations with `git blame` provenance, and findings from
pluggable analyzers (Semgrep, AST, …). It ships three ways to consume the
data:

- a **Go HTTP gateway** with `/`, `/analyze`, `/trend`, `/healthz`, `/readyz`,
  `/metrics` (Prometheus) — for browsers, dashboards, cURL, and anything
  web-native
- an **MCP server** (`occam-mcp`) speaking stdio JSON-RPC 2.0 — for
  Claude Desktop, Cursor, Windsurf, VS Code Copilot, Zed, Continue, and any
  other Model Context Protocol client
- a **React dashboard** served at `/ui/` — for humans

A SQLite WAL time-series store backs the trend view, and every HTTP request
carries an `X-Trace-Id` correlated across the gateway and the bash engine
logs.

```
    ┌────────────┐           ┌──────────────────────────────┐
    │  ./occam   │──spawns──▶│ telemetry_observer.sh --watch │  bash engine,
    │  CLI       │──spawns─┐ │ (headless, fswatch/inotify)   │  debounced fs
    │  wrapper   │         │ └──────────────┬───────────────┘  watcher
    └──────┬─────┘         │                │
           │               │                ▼  write-through + persist
           │               │    /tmp/occam_state.json
           │               │    $XDG_DATA_HOME/occam-observer/snapshots.db
           │               │                ▲                ▲
           │               ▼                │                │
           │       ┌────────────────────────┴───────────┐    │
           │       │  api/  (Go HTTP gateway)           │    │
           │       │  127.0.0.1:9999                    │    │
           │       │  /  /analyze  /trend               │    │
           │       │  /healthz /readyz /metrics         │    │
           │       │  /repo/* /file/* /symbol           │    │
           │       │  /claim  /observation  /diff       │    │
           │       │  /agent/identity/:commit  /contract│    │
           │       │  /ui/*  (React dashboard)          │    │
           │       └────────────┬───────────────────────┘    │
           │                    ▲                            │
           └────────────────────┘                            │
                                                             │
              ┌──────────────────────────────────────────────┤
              │                                              │
              ▼                                              ▼
      curl · React UI                          ┌──────────────────────────┐
                                               │  mcp/  (stdio JSON-RPC)  │
                                               │  MCP 2024-11-05          │
                                               │  20 tools, HTTP-proxied  │
                                               └────────────┬─────────────┘
                                                            │
                                                            ▼
                                                Claude Desktop · Cursor ·
                                                Windsurf · VS Code · Zed ·
                                                Continue
```

## Requirements

| Purpose              | Tool                       | Install                                  |
|----------------------|----------------------------|------------------------------------------|
| Engine               | `bash` ≥ 3.2, `git` ≥ 2.x  | preinstalled                             |
| JSON handling        | `jq`                       | `brew install jq` · `apt install jq`     |
| File-system watcher  | `fswatch` (macOS)          | `brew install fswatch`                   |
|                      | `inotifywait` (Linux)      | `apt install inotify-tools`              |
| HTTP + MCP binaries  | `go` ≥ 1.21                | `brew install go`                        |
| TSDB + coordination  | `sqlite3`                  | preinstalled on macOS · `apt install sqlite3` |
| Analyzer: AST        | `python3` ≥ 3.8            | preinstalled                             |
| Analyzer: rules      | `semgrep` (optional)       | `pip install semgrep`                    |
| Dashboard dev / build| `node` ≥ 20 + `npm`        | `brew install node`                      |

All optional dependencies degrade gracefully — missing `sqlite3` disables
persistence and the coordination state (`/trend`, `/observation`, `/claim`);
missing `semgrep` makes that analyzer a no-op; missing `fswatch`/`inotifywait`
only affects the interactive TUI and the headless `--watch` mode (the
`--json`/`--check` one-shot paths still work). `./occam doctor` prints a
complete dependency probe.

## Install

```bash
git clone https://github.com/fabriziosalmi/occam-observer.git
cd occam-observer
chmod +x telemetry_observer.sh analyzers/* occam
```

## Quick-start — the `./occam` CLI

One script drives everything. No flags to memorise.

```bash
./occam doctor                 # probe deps + ports + config (first thing to run)
./occam start                  # build gateway if needed, spawn on 127.0.0.1:9999
./occam start /abs/repo        # …plus a headless filesystem watcher so the
                               #     dashboard updates live as you edit
./occam status                 # gateway + watcher PIDs, uptime, snapshot count
./occam analyze /abs/repo      # headless JSON telemetry
./occam check   /abs/repo high # gate: exit 1 if severity ≥ high
./occam logs -f                # follow the gateway log
./occam ui                     # Vite dev server (hot reload) for the dashboard
./occam ui-build               # static build → http://127.0.0.1:9999/ui/
./occam test                   # full regression suite
./occam mcp                    # MCP client configuration snippets
./occam stop                   # graceful stop (both gateway and watcher)
./occam clean [--all]          # wipe cache + log (add --all to wipe the TSDB)
```

Runtime state lives under `$XDG_RUNTIME_DIR` (falls back to `/tmp`); the
TSDB lives under `$XDG_DATA_HOME/occam-observer/snapshots.db`. Override
with `OCCAM_PORT`, `OCCAM_DB`, `NO_COLOR=1`.

## Usage

### Interactive TUI

```bash
./telemetry_observer.sh /absolute/path/to/repo
```

The script reads `config/main.yml` if present (target_path can be set there),
spawns the Go API gateway on `127.0.0.1:9999`, renders the dashboard, and
re-analyzes on every file save (debounced — configurable via
`OCCAM_DEBOUNCE_MS`, default 400).

### Headless JSON (for agents/scripts)

```bash
# one-shot analysis, JSON to stdout
./telemetry_observer.sh --json /path/to/repo

# pipeline gate with exit code
./telemetry_observer.sh --check --fail-on=high --staged /path/to/repo
# exit 0 = below threshold · 1 = at/above threshold · 2 = engine error · 3 = bad args
```

[Cut here. The rest is in the README at the source.]
