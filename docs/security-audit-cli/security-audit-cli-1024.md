# security-audit-cli

Deterministic 6-phase security audit CLI, MCP server, and VS Code extension (1:1:1 parity, *os.Root confinement, SARIF 2.1.0, GHSA advisories)

- Source: https://github.com/fabriziosalmi/security-audit-cli
- Site: https://github.com/fabriziosalmi/security-audit-cli#readme
- Language: Go
- License: MIT
- Topics: ai-agents, appsec, coordinated-disclosure, devsecops, golang, mcp, mcp-server, sarif, sbom, security, security-audit, slsa, static-analysis, vscode-extension, vulnerability-scanner

# sec-audit

**Security audits run by AI agents, where nothing counts until it is checked on disk.**

`sec-audit` is a single Go binary that turns an agent-driven code audit into a state machine with hard gates. Agents propose; the binary decides. A citation to a line that does not exist, a hunter grading its own finding, evidence that is really a symlink to `/etc/passwd`, or a source file edited after review is rejected in code, not by asking a model to be careful. The output is a `REPORT.md`, SARIF for code scanning, GHSA-style advisories, and a `sha256sum -c` manifest over all of it.

It runs as an MCP server for Claude Code, Cursor, Claude Desktop, Codex and other MCP clients, as a CLI, and as a VS Code extension. Standard library only, no dependencies.

## Try it in 30 seconds

```sh
go install github.com/fabriziosalmi/security-audit-cli/cmd/sec-audit@latest   # or a release binary, see Install
sec-audit demo
```

`demo` audits a small Go API bundled in the binary, with scripted agents instead of a model: 22 steps, two confirmed findings, one false positive rejected by an independent verifier, four bad submissions blocked. It takes about a third of a second (median 351 ms over 5 runs on an Apple M4) and leaves everything on disk, so you can open `REPORT.md` and run `shasum -a 256 -c manifest.sha256` yourself. If any gate lets a bad submission through, `demo` exits non-zero.

## Audit your own repository

```sh
sec-audit setup claude      # or: cursor, claude-desktop, print
```

Then, in a new Claude Code session:

```text
/mcp__sec-audit__audit /absolute/path/to/repo
```

or just ask "audit this repository with sec-audit". The server sends the agent its operating instructions on connect, and the `audit` prompt carries the full procedure: recon, coverage plan, hunting waves, coverage critics, adversarial verification, independent record verification, render. The agent you talk to becomes the coordinator and starts a fresh subagent for every role.

## Why

Asking a model to audit code produces confident prose. In practice it fails in a few predictable ways:

[Cut here. The rest is in the README at the source.]
