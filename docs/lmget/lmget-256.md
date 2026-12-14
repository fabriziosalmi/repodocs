# lmget

Get open models from their sources, verified.

- Source: https://github.com/fabriziosalmi/lmget
- Site: https://lmget.org
- Language: Go
- License: Apache-2.0

Get open models from their sources, verified.
[lmget.org](https://lmget.org)

lmget resolves a model, shows what it is about to download, fetches it with resumable parallel requests, checks every file against the hash the source publishes (for a direct URL that publishes none, the hash you give or the one recorded at the first download), and links it where your tools already look for it.

Status: early development. Sources in this build: Hugging Face (with ModelScope as a second origin), the Ollama registry, OCI registries (Docker Hub's `ai/` models, ghcr.io, ...), and direct https URLs.

## Install

```sh
curl -fsSL https://lmget.org/install.sh | sh
```

On Windows (amd64 and arm64), in PowerShell:

```powershell
irm https://lmget.org/install.ps1 | iex
```

[Cut here. The rest is in the README at the source.]
