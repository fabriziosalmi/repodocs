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

[Cut here. The rest is in the README at the source.]
