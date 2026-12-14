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

### Diff modes

| Flag           | Revision pair                               |
|----------------|---------------------------------------------|
| *(default)*    | `git diff HEAD` — staged + unstaged         |
| `--staged`     | `git diff --cached` — what `git commit` records |
| `--working`    | `git diff` — unstaged only                  |
| `--diff=MODE`  | explicit: `head` \| `staged` \| `working`   |

### Severity matrix

| Level    | Triggers                                                        |
|----------|------------------------------------------------------------------|
| critical | security violation · syntax-invalid file · analyzer critical    |
| high     | mass > mass_critical · entropy > entropy_critical · infra / schema touched · analyzer high |
| medium   | mass > mass_warn · entropy > entropy_warn · ≥5 debt issues · analyzer medium |
| low      | any debt · network outbound call · analyzer low                 |
| none     | —                                                                |

Agents typically set `--fail-on=high` (block critical + high). Use
`--fail-on=critical` for "only hard-stop on leaked secrets and parse errors".

### Config & validation

```bash
./telemetry_observer.sh --validate                # checks config/main.yml + rules/*.yml
./telemetry_observer.sh --validate --config other.yml
```

See [`config/schema.json`](https://github.com/fabriziosalmi/occam-observer/blob/main/config/schema.json) for the full field contract.

## REST API

All endpoints live at `http://127.0.0.1:9999`. Override the port via
`API_PORT` and the bind host via `API_HOST`. Every `/analyze`, `/trend`,
`/` request accepts and echoes `X-Trace-Id` (generated if absent) and
forwards it to the engine so stderr logs correlate cleanly.

**Telemetry + observability**

| Endpoint                                    | Purpose                                      |
|---------------------------------------------|----------------------------------------------|
| `GET /`                                     | Last cached snapshot (O(1) file read)        |
| `GET /analyze?path=ABS_PATH`                | Run engine on demand, return JSON            |
| `GET /trend?target=&limit=&since=`          | Query SQLite TSDB (newest first, ≤ 1000)     |
| `GET /healthz`                              | Liveness — always 200 if process is up       |
| `GET /readyz`                               | Readiness — 200 once engine + cache/db present |
| `GET /metrics`                              | Prometheus text exposition                   |
| `GET /ui/`                                  | React dashboard                              |

**Coordination API** — see [docs/guide/coordination-api.md](https://github.com/fabriziosalmi/occam-observer/blob/main/docs/guide/coordination-api.md)

| Endpoint                                          | Purpose                                              |
|---------------------------------------------------|------------------------------------------------------|
| `GET /repo/context?target=`                       | languages / stack / churn / hot + stable files       |
| `GET /repo/blame/:path?target=`                   | per-line blame with agent-id + revert detection      |
| `GET /repo/churn/:path?target=&since=`            | per-file modifications / reverts / contributors      |
| `GET /repo/agent-log?since=&run_id=&agent=&limit=`| query observations                                   |
| `GET /diff?target=&base=&branch=`                 | touched files + AST top-level delta                  |
| `GET /file/fingerprint?path=`                     | git sha + content hash + AST hash                    |
| `GET /file/imports?path=`                         | Python imports                                       |
| `GET /file/exports?path=`                         | Python top-level defs                                |
| `GET /symbol?path=&name=`                         | signature + in-file callers/callees                  |
| `GET /agent/identity/:commit`                     | agent/run that authored a commit                     |
| `GET /contract?path=`                             | public API surface                                   |
| `POST /observation`                               | append an agent event                                |
| `POST /claim` · `DELETE /claim` · `GET /claim`    | file-level agent locks                               |

See [docs/api/telemetry.md](https://github.com/fabriziosalmi/occam-observer/blob/main/docs/api/telemetry.md) for the full response
schema and query parameters.

## MCP (for AI agents)

```bash
./occam mcp                        # prints ready-to-paste config for your client
```

The first invocation also builds `occam-mcp` if it's not there yet.
Example of the generated config (Claude Desktop — macOS:
`~/Library/Application Support/Claude/claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "occam": {
      "command": "/abs/path/to/occam-mcp",
      "env": {
        "ENGINE_SCRIPT": "/abs/path/to/telemetry_observer.sh",
        "OCCAM_API_URL": "http://127.0.0.1:9999",
        "OCCAM_DB":      "/abs/path/to/snapshots.db"
      }
    }
  }
}
```

`OCCAM_API_URL` is the gateway address the MCP server HTTP-proxies to for
the 15 coordination tools. The five core tools (`occam_analyze`,
`occam_check`, `occam_trend`, `occam_validate_config`, `occam_health`) work
without a running gateway — they spawn the bash engine directly.

Tools exposed:

| Tool                       | Purpose                                                        |
|----------------------------|-----------------------------------------------------------------|
| `occam_analyze`            | full telemetry on a path                                       |
| `occam_check`              | gate mode — pass/fail vs `fail_on`                             |
| `occam_trend`              | query historical snapshots (SQLite TSDB)                       |
| `occam_validate_config`    | validate YAML config against the schema                        |
| `occam_health`             | probe engine dependencies                                      |
| `occam_repo_context`       | repo-wide languages / stack / churn / hot & stable files       |
| `occam_repo_blame`         | per-line blame with agent-id + revert detection                |
| `occam_repo_churn`         | per-file modification count / reverts / contributors           |
| `occam_repo_agent_log`     | query the observations log                                     |
| `occam_observation`        | append an event to the agent log                               |
| `occam_agent_identity`     | look up the agent that produced a given commit                 |
| `occam_diff`               | semantic diff between revs (touched files + AST-level delta)   |
| `occam_file_fingerprint`   | sha + content + ast hashes for a file                          |
| `occam_file_imports`       | list imports (Python v1)                                       |
| `occam_file_exports`       | top-level defs (Python v1)                                     |
| `occam_symbol`             | symbol inspection: signature, callers, callees (Python v1)     |
| `occam_claim_acquire`      | try-lock a file path (agent-level mutex)                       |
| `occam_claim_release`      | release a claim (idempotent)                                   |
| `occam_claims_list`        | list active claims                                             |
| `occam_contract`           | public API surface of a file                                   |

See [docs/guide/mcp.md](https://github.com/fabriziosalmi/occam-observer/blob/main/docs/guide/mcp.md) for Cursor, Windsurf, VS Code /
Copilot Chat, Zed, Continue setup snippets.

## Coordination API (multi-agent)

A set of HTTP endpoints designed for autonomous-coder systems (planners,
workers, refiners) that need a shared source of truth for repo context, code
structure, and agent activity. Every endpoint is also exposed as an MCP tool
above.

**Ready** (git-backed): `/repo/context`, `/repo/blame/:path`,
`/repo/churn/:path`, `/diff`, `/file/fingerprint`, `/agent/identity/:commit`

[Cut here. The rest is in the README at the source.]
