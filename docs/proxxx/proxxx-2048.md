# proxxx

Terminal cockpit for Proxmox VE & PBS: Rust TUI + CLI, single static binary, eight-stage commit gate, no agent on the cluster.

- Source: https://github.com/fabriziosalmi/proxxx
- Site: https://fabriziosalmi.github.io/proxxx/
- Language: Rust
- License: MIT
- Topics: cli, devops, homelab, mcp, proxmox, proxmox-backup-server, proxmox-ve, ratatui, rust, terminal-ui

  **Terminal cockpit for Proxmox VE & Proxmox Backup Server.**

  Rust · async · single static binary · no installer · no agent.

  Talks to the things that already exist on your cluster — REST against PVE and PBS, SSH for the rest — instead of asking you to deploy a new daemon.

## Install

```bash
brew install fabriziosalmi/proxxx/proxxx
```

Homebrew covers macOS on Apple Silicon and Linux (x86_64 and aarch64). For a Proxmox VE node use the `.deb`; for a tarball with its checksum, sigstore signature and SBOM, or a build from source, see Other install methods.

## Quick start

```bash
proxxx init --interactive   # wizard: URL, TLS, token, optional SSH and Telegram, each checked live
proxxx ls nodes             # the connection works
proxxx                      # the TUI; ? shows the keymap
```

With root SSH to a node, `proxxx token bootstrap --yes` creates the API token for you instead of the web UI: see First run in detail.

### First run in detail

```bash
proxxx token bootstrap --yes            # with root SSH to a node: creates the API token with
                                        # pveum, stores the secret in the keychain or a 0600
                                        # file without printing it, prints the config lines.
                                        # Needs url, user, token_id and [ssh] in config.toml
                                        # (`proxxx init` writes them commented). PVEAuditor by
                                        # default; --role PVEAdmin to operate guests.
proxxx init --interactive               # 5-step wizard: prompts for URL, auth, TLS, optional
                                        # SSH + Telegram, validates each input against the
                                        # live cluster before write. Recommended for first
                                        # run — wrong field caught here, never lands in TOML.
proxxx init                             # non-interactive variant: writes a commented
                                        # starter config.toml; refuses to overwrite — pass
                                        # --force if you mean it. Edit url / user /
                                        # token_id / token_secret manually after.
proxxx ls nodes                         # validates the connection.
proxxx                                  # TUI (no args). Press ? for the keymap; the
                                        # bottom-row footer shows contextual binds always.
proxxx --help                           # full subcommand list.
proxxx version --json                   # build + capability metadata.
```

The starter `config.toml` carries inline comments for every secret-resolution path (CLI flag → env var → inline TOML → 0600 file → macOS Keychain). Optional sections — HITL via Telegram, SSH layer, PBS, alerts, policies — are commented out so the API-only operator doesn't have to delete anything.

  A delete of a running guest is refused by the pre-flight before any request is sent; a stop that a policy puts behind human approval does not run when no approval channel is configured. A terminal recording of the real binary against a lab Proxmox VE 9.1 cluster, unedited.

## Daily-driver TUI

Run with no arguments. Vim keys, fuzzy search across the cluster (`/`), command palette (`:`), quick-open palette (`Ctrl+K`). 18 views over the same Elm-pattern reducer:

| `1` Dashboard | `2` Nodes | `3` Guests | `4` Storage |
| :---: | :---: | :---: | :---: |
| `H` Heatmap | `B` Backup board | `G` Config grep | `Q` Operation queue |
| `T` Audit timeline | `Z` Snapshot tree | `D` Drift compare | `W` Hardware passthrough |

The table has the twelve with their own key (`Z` on a selected guest, `W` on a selected node, `D` with two or more guests selected). The other six open from where you are: guest detail (`Enter` on a guest), SSH session (`c` on a guest, or `:ssh <vmid>`), ISO library (`:iso`), HA console (`:ha`), the task log when a task starts, and the approval queue when an operation waits for HITL approval.

Plus a read-only **fleet view** (`proxxx fleet`) that aggregates every configured profile into one screen — `↑↓` select cluster, `Tab` toggle guest pane, `Enter` drill into a cluster, `q` quit.

Multi-select + bulk ops with pre-flight risk preview. Operation queue with dry-run, diff preview, replay-as-script export (proxxx CLI / pvesh / curl / Ansible), and HITL approval gate (Telegram, policy-driven).

The terminal is restored on every exit path — happy, `?` early-return, panic. RAII `TerminalGuard` plus a flight-recorder panic hook installed in `main()` before the runtime starts.

## Who is this for?

Pick the row that matches you and jump straight to the right page.

| If you are… | …you'll care about | Start here |
| :--- | :--- | :--- |
| **Homelab solo** running 1-3 nodes | wizard, fast TUI, single binary, no daemons | [5-min homelab quickstart](https://fabriziosalmi.github.io/proxxx/guide/quickstart-homelab) |
| **Platform / SRE** on 10-50 nodes with on-call | HITL Telegram gate, alert daemon, `--format json` for CI, `--profile` for multi-cluster | [Production checklist](https://fabriziosalmi.github.io/proxxx/guide/production-checklist) · [HITL](https://fabriziosalmi.github.io/proxxx/integrations/hitl) |
| **DevOps** scripting Proxmox in pipelines | typed exit codes, deterministic JSON, pre-flight risk gate, batch ops with `--yes` | [CLI reference](https://fabriziosalmi.github.io/proxxx/reference/cli) · [Exit codes](https://fabriziosalmi.github.io/proxxx/reference/exit-codes) |
| **LLM / agent integrator** wiring Claude/Cursor to a cluster | MCP server (stdio + Streamable HTTP), compile-time-fixed 25-tool registry, SHA-256 pinned for supply-chain audit | [LLM/MCP quickstart](https://fabriziosalmi.github.io/proxxx/guide/quickstart-llm-mcp) |
| **Security / compliance** evaluating before deploy | typed errors, HITL replay protection, sigstore-signed releases, CycloneDX SBOM, gate on every commit | [`THREAT_MODEL.md`](https://github.com/fabriziosalmi/proxxx/blob/main/THREAT_MODEL.md) · [`SECURITY.md`](https://github.com/fabriziosalmi/proxxx/blob/main/SECURITY.md) · [Production checklist](https://fabriziosalmi.github.io/proxxx/guide/production-checklist) |
| **EU-regulated ops** (NIS2 / ISO 27001 / GDPR) | append-only SQLite audit log with HMAC-SHA256 chain, `proxxx audit verify`, zero telemetry, fully self-hosted | EU & compliance |
| **Contributor** sending a PR | 8-stage commit gate (fmt + clippy + audit + cargo-deny + test+proptest + live cluster + mutation lifecycle), no-skip-flags policy | [`ARCHITECTURE.md`](https://github.com/fabriziosalmi/proxxx/blob/main/ARCHITECTURE.md) · [`CONTRIBUTING.md`](https://github.com/fabriziosalmi/proxxx/blob/main/CONTRIBUTING.md) · [Pre-commit gate](https://fabriziosalmi.github.io/proxxx/guide/pre-commit-gate) |

## What you get

- **One binary** — `proxxx`. CLI, TUI, MCP server, unified daemon (alerts + HITL + schedule) all in the same executable.
- **Cluster-wide read in a second** — `proxxx ls nodes`, `proxxx ls guests`, fuzzy search across the whole cluster from `/`. `--all-profiles` fans the read across every configured cluster in parallel.
- **GitOps for Proxmox** — `proxxx state {export,diff,apply}` produces a sorted TOML (only `meta.exported_at` changes between exports of an unchanged cluster) across **ten state families** (pools, ACL grants, storage definitions, backup jobs, cluster firewall, notification matchers, HA rules, HA resources, and PCI + USB device mappings — **passthrough-as-code**), diffs against live, converges via dispatched API calls.

[Cut here. The rest is in the README at the source.]
