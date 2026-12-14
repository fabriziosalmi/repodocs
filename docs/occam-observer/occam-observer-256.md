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
  Claude Desktop, Cursor, Windsurf

[Cut here. The rest is in the README at the source.]
