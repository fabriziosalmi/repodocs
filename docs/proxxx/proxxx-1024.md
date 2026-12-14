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

[Cut here. The rest is in the README at the source.]
