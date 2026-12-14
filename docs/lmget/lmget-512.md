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

For macOS and Linux, amd64 and arm64. The [script](https://github.com/fabriziosalmi/lmget/blob/main/site/install.sh) downloads the latest release, checks the archive against the release's `checksums.txt` and, when the GitHub CLI (`gh`) is installed and signed in, its build provenance attestation, then installs `lmget` into `~/.local/bin` (`LMGET_INSTALL_DIR` changes it, `LMGET_VERSION=v0.1.0` picks a release). It uses no sudo and writes nothing else. The archives are also on the [releases page](https://github.com/fabriziosalmi/lmget/releases), and `go install github.com/fabriziosalmi/lmget/cmd/lmget@latest` builds it from source (a source build reports its version as `dev`). The [PowerShell script](https://github.com/fabriziosalmi/lmget/blob/main/site/install.ps1) does the same on Windows and installs `lmget.exe` into `%LOCALAPPDATA%\Programs\lmget` (`LMGET_INSTALL_DIR` changes it); it does not change your PATH, it says how.

[Cut here. The rest is in the README at the source.]
