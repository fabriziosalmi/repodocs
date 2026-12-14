# homebrew-proxymate

Homebrew tap for Proxymate — install the notarized macOS menu-bar proxy

- Source: https://github.com/fabriziosalmi/homebrew-proxymate
- Language: Ruby
- License: MIT
- Topics: homebrew, homebrew-cask, homebrew-tap, macos, privacy, proxy, proxymate, security, waf

Homebrew tap for [Proxymate](https://fabriziosalmi.github.io/proxymate/) — a privacy-first macOS menu-bar proxy with built-in WAF, TLS interception, and AI agent controls.

## Install

```bash
brew tap fabriziosalmi/proxymate
brew install --cask proxymate
```

That's it — Proxymate appears in `/Applications` and in your menu bar on next launch.

## Update

```bash
brew update
brew upgrade --cask proxymate
```

## Uninstall

```bash
brew uninstall --cask proxymate       # removes the app
brew untap fabriziosalmi/proxymate    # optional: removes this tap
```

The `zap` stanza cleans up user data (`~/Library/Application Support/Proxymate`, caches, preferences).

[Cut here. The rest is in the README at the source.]
