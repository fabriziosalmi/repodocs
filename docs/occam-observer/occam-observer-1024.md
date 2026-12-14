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

[Cut here. The rest is in the README at the source.]
