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

**TLS interception**: per-installation Root CA stored AES-256

[Cut here. The rest is in the README at the source.]
