# proxymate

macOS menu bar proxy with WAF, privacy, AI agent enforcement, and threat intelligence

- Source: https://github.com/fabriziosalmi/proxymate
- Site: https://fabriziosalmi.github.io/proxymate/
- Language: Swift
- License: MIT
- Topics: ai-agents, cybersecurity, macos, menubar, privacy, proxy, swift, threat-intelligence, waf

  Your Mac. Your traffic. Your rules.

A privacy-first **menu-bar HTTP/HTTPS/SOCKS proxy for macOS**, with a built-in WAF, transparent TLS interception, AI agent controls, credential-exfiltration scanner, and multi-upstream pool routing. Zero telemetry, zero cloud accounts, signed and notarized by Apple.

📖 **Full documentation:** [fabriziosalmi.github.io/proxymate](https://fabriziosalmi.github.io/proxymate/)

## Install

### Homebrew (recommended)

```bash
brew tap fabriziosalmi/proxymate
brew install --cask proxymate
```

### DMG

Download the latest `Proxymate-<version>.dmg` from the [releases page](https://github.com/fabriziosalmi/proxymate/releases/latest), verify the hash, and drag the app into `/Applications`:

```bash
shasum -a 256 ~/Downloads/Proxymate-*.dmg
# compare against the SHA-256 printed in the release notes
```

The DMG is notarized and stapled: no "Cannot verify developer" dialog. Requires macOS 26 (Tahoe) or newer, Apple Silicon.

## What it does

**Traffic routing**: local HTTP/HTTPS forward proxy on a loopback-bound port, SOCKS5 listener, transparent CONNECT tunnels with optional MITM interception.

**Filtering**: Block Domain / Block IP (CIDR) / Block Content (Aho-Corasick) rules. Ships with 18 curated blacklist feeds (ads, malware, phishing, crypto miners, telemetry, adult content, TOR exits). Shadow-mode evaluation for rule authoring without breaking traffic.

**Privacy rewriting**: strip `User-Agent`, `Referer`, `ETag`, tracking cookies; inject `DNT: 1` / `Sec-GPC: 1`. Applies to plain HTTP requests; HTTPS requests are sent unchanged.

**TLS interception**: per-installation Root CA stored AES-256 encrypted with a Keychain-bound passphrase; leaf certs forged on demand through a bundled `mitmproxy` sidecar. Decrypted traffic is observed (AI token counts and costs), not filtered: rules, blacklists and exfiltration scanning do not apply to it yet. A default exclude list covers common pinned hosts (Signal, WhatsApp, banking, Apple services).

**AI agent controls**: detects Claude Code, Cursor, Codex, Aider, MCP clients. Tracks tokens for 11 providers, estimates cost, enforces per-model allowlists, breaks runaway loops.

**Threat detection**: beaconing heuristic, C2 framework fingerprints (Cobalt Strike, Sliver, Mythic, Havoc, Empire, Metasploit), credential-exfiltration scanner with 7 pattern packs.

**Routing**: upstream pools with per-host routing overrides. The router supports 6 load-balancing strategies, health checks and a circuit breaker; the app creates one-member pools in this release.

**Everything else**: PAC server with smart bypass, DoH resolver, L1 RAM + L2 SQLite cache, Prometheus metrics endpoint, webhook events, iCloud sync for rule sets, persistent JSONL logs with rotation.

See the [features overview](https://fabriziosalmi.github.io/proxymate/guide/features) for a deeper tour.

## Quick start

1. Install the DMG, launch from `/Applications`
2. Menu-bar icon → **Enable** (one admin-password prompt for `networksetup`)
3. In **Preferences → MITM**, install the Root CA (another prompt for keychain trust)
4. Watch the **Logs** tab; every app's traffic now routes through Proxymate

The five-step onboarding wizard ships sensible defaults so the first-run experience is complete in ~30 seconds.

## Privacy

- **Zero telemetry.** The binary contains no analytics endpoint.
- **Zero cloud accounts.** No login, no sign-up, no server-side anything.
- **Local data only.** Everything lives under `~/Library/Application Support/Proxymate/` and your login Keychain.
- **Only outbound calls on its own:** blacklist refresh URLs you opt into, DoH resolver of your choosing.

[Cut here. The rest is in the README at the source.]
