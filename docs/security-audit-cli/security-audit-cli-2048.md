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

| Failure | What `sec-audit` does instead |
| :--- | :--- |
| Citations to files or lines that do not exist | Every `file:line` in a candidate or record is opened through `os.OpenRoot` and checked against the real line count before it is accepted. |
| The agent that found a bug also confirms it | Roles are separate agents with single-use ids. `verifier != hunter`, `record_verifier != hunter, verifier`, enforced at assignment and again at submission. |
| Silent coverage gaps | Work is a ledger of coverage units derived from entrypoints, trust boundaries and attack-class playbooks. Render refuses while units are planned or in progress, while hunter-reported gaps have not been reviewed by a coverage critic, or before the closing critic pass (`final_clean` for `standard` and `deep`, `post_wave` for `quick`). |
| Report describes code that has changed | Every reviewed source file is pinned by SHA-256. `validate`, `status` and `render` re-hash them and refuse on drift. |
| Evidence files that point elsewhere | Agent scratch output is promoted to evidence through an 11-step descriptor-based copy: no symlinks, no hardlinks, no FIFOs, byte caps, re-`fstat` after read. |
| Ambiguous JSON | Every payload is pre-scanned: duplicate keys at any depth are rejected (`{"verdict":"rejected","verdict":"confirmed"}`), with caps on depth, fields, tokens and size. |
| Different output on every run | Units, findings and prompts are sorted before serialization; the run ends with a SHA-256 manifest of every artifact. |

The audit method and the 11 embedded playbooks (`ATTACK-CLASSES.md` plus 10 domain companions) come from [`cloudflare/security-audit-skill`](https://github.com/cloudflare/security-audit-skill/tree/main/skills/security-audit). `sec-audit` replaces its prompt-only rules with checks in code.

## How a run works

```mermaid
flowchart LR
    C["Coordinator<br/>(your agent)"] -->|init, architecture,<br/>ledger-seed| L[(coverage ledger)]
    C -->|agent-assign| H["Hunter subagents<br/>(per wave)"]
    H -->|hunter-submit<br/>citations checked| L
    C -->|agent-assign| K["Coverage critic"]
    K -->|critic-submit<br/>reopen or add units| L
    C -->|agent-assign| V["Verifier<br/>(not the hunter)"]
    V -->|verifier-submit<br/>confirm, reject, needs_validation| F[(findings)]
    C -->|agent-assign| R["Record verifier<br/>(neither of them)"]
    R -->|record-verify-submit| F
    F -->|validate, render| O["REPORT.md, SARIF,<br/>advisories, manifest"]
```

`agent-assign` compiles the exact prompt for each role from the architecture summary, the assigned units and the verbatim playbook blocks, and creates the agent's isolated scratch directory. `status` returns `next_required_actions`, so the coordinator never has to guess what comes next.

## What the demo checks

These are the real gate messages from `sec-audit demo`:

| Bad submission | Gate | Message |
| :--- | :--- | :--- |
| Evidence file is a symlink to `/etc/passwd` | `artifact-promote` | `scratch leaf "poc-output.txt" is not a regular non-symlink file` |
| Trace cites `internal/notes/handler.go:999` | `hunter-submit` | `line 999 out of range (file has 68 lines)` |
| The hunter asks to verify its own finding | `agent-assign` | `agent_id "hunter-wave1-a" was already used in this run` |
| An audited file is edited before render | `status`, `render` | SHA-256 drift on `internal/notes/handler.go`, render refused |

It also shows `render` refusing before the Phase 5 record check, a verifier rejecting a plausible-looking SQL injection because the query uses placeholders, and `--fail-on high` failing the CI gate.

## Install

**Homebrew** (macOS and Linux, builds from the tagged source):

```sh
brew tap fabriziosalmi/sec-audit https://github.com/fabriziosalmi/security-audit-cli
brew install sec-audit
```

**Release binary** (macOS and Linux, amd64 and arm64), with SLSA build provenance:

```sh
gh release download --repo fabriziosalmi/security-audit-cli --pattern "sec-audit-darwin-arm64.tar.gz"
gh attestation verify sec-audit-darwin-arm64.tar.gz --repo fabriziosalmi/security-audit-cli
tar -xzf sec-audit-darwin-arm64.tar.gz
install -m 0755 sec-audit-darwin-arm64 ~/.local/bin/sec-audit
```

**Go** 1.24 or newer:

```sh
go install github.com/fabriziosalmi/security-audit-cli/cmd/sec-audit@latest
```

**From source:** `git clone` this repository and run `make install` (installs to `~/.local/bin`, with an ad-hoc code signature on macOS).

## Connect your agent

`sec-audit setup <client>` writes the configuration for you:

| Client | What `setup` does |
| :--- | :--- |
| `claude` | Runs `claude mcp add --scope user sec-audit -- <binary> mcp` |
| `cursor` | Adds `sec-audit` to `~/.cursor/mcp.json`, keeps every other key, saves the old file as `mcp.json.bak` |
| `claude-desktop` | Same, for `claude_desktop_config.json` (macOS and Linux) |
| `print` | Prints the snippets for these and for Codex, changes nothing |

Add `--print` to any client to see the change without making it. For any other MCP client:

```json
{
  "mcpServers": {
    "sec-audit": { "command": "/absolute/path/to/sec-audit", "args": ["mcp"] }
  }
}
```

## CLI and CI

Every step is a subcommand and the MCP tool `sec_audit_<step>`, generated from one registry, so the two cannot drift. Inputs come from flags, `--input file.json`, or `--json '<object>'` (`--json -` reads stdin).

On a terminal, `init`, `status`, `validate`, `render` and `version` print readable text; everywhere else (pipes, CI, agents, the VS Code extension) they

[Cut here. The rest is in the README at the source.]
