# homebrew-ipvp

Homebrew tap for ipvp: decentralized dual-stack naming with Ed25519-pinned TLS 1.3 and QUIC

- Source: https://github.com/fabriziosalmi/homebrew-ipvp
- Language: Ruby
- License: MIT

Homebrew tap for [ipvp](https://github.com/fabriziosalmi/ipvp): decentralized dual-stack naming with Ed25519-pinned TLS 1.3 and QUIC transport.

## Install

```bash
brew install fabriziosalmi/ipvp/ipvp
```

Or tap first, then install:

```bash
brew tap fabriziosalmi/ipvp
brew install ipvp
ipvp version
```

## What you get

The formula installs the pre-built static release binary (built with `CGO_ENABLED=0`):

- macOS: Apple Silicon (arm64) and Intel (amd64)
- Linux: amd64 and arm64

These are the same archives published on the [GitHub releases](https://github.com/fabriziosalmi/ipvp/releases) page, which also ships a `SHA256SUMS` file and the technical report PDF for each version.

## Maintenance

The `url` and `sha256` lines in `Formula/ipvp.rb` are updated by hand on each upstream release, from the published `SHA256SUMS`. This repository is only the tap: issues and source live at [fabriziosalmi/ipvp](https://github.com/fabriziosalmi/ipvp).
