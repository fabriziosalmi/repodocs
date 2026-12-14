# homebrew-flareover

Homebrew tap for flareover — deterministic Cloudflare → EU-sovereign migration engine (0% false positives)

- Source: https://github.com/fabriziosalmi/homebrew-flareover
- Language: Ruby
- License: MIT
- Topics: cloudflare, devops, flareover, homebrew, homebrew-tap, infrastructure, migration, self-hosted

Homebrew tap for **[flareover](https://github.com/fabriziosalmi/flareover)** — a deterministic engine
that migrates a Cloudflare zone onto EU-sovereign, self-hosted infrastructure, with a 0%
false-positive contract (it never emits config that silently changes behavior).

## Install

```bash
brew install fabriziosalmi/flareover/flareover
```

The formula here is published automatically by GoReleaser on every
[flareover release](https://github.com/fabriziosalmi/flareover/releases). AGPL-3.0.
