# homebrew-certmate

Homebrew tap for certmate-cli — the command-line client for CertMate, self-hosted TLS certificate lifecycle management

- Source: https://github.com/fabriziosalmi/homebrew-certmate
- Site: https://www.certmate.org
- Language: Ruby
- License: MIT
- Topics: certificates, certmate, cli, homebrew, homebrew-tap, tls

Homebrew tap for [**certmate-cli**](https://github.com/fabriziosalmi/certmate/tree/main/clients/certmate-cli), the command-line client for [CertMate](https://github.com/fabriziosalmi/certmate), the self-hosted TLS certificate lifecycle manager.

## Install

```bash
brew install fabriziosalmi/certmate/certmate-cli
```

Or tap first, then install:

```bash
brew tap fabriziosalmi/certmate
brew install certmate-cli
certmate --version
```

Point it at your instance:

```bash
export CERTMATE_URL=https://certmate.example.com
export CERTMATE_TOKEN=...   # an API key; prefer this over --token
certmate health
```

[Cut here. The rest is in the README at the source.]
