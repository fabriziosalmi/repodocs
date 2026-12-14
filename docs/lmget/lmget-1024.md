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

For macOS and Linux, amd64 and arm64. The [script](https://github.com/fabriziosalmi/lmget/blob/main/site/install.sh) downloads the latest release, checks the archive against the release's `checksums.txt` and, when the GitHub CLI (`gh`) is installed and signed in, its build provenance attestation, then installs `lmget` into `~/.local/bin` (`LMGET_INSTALL_DIR` changes it, `LMGET_VERSION=v0.1.0` picks a release). It uses no sudo and writes nothing else. The archives are also on the [releases page](https://github.com/fabriziosalmi/lmget/releases), and `go install github.com/fabriziosalmi/lmget/cmd/lmget@latest` builds it from source (a source build reports its version as `dev`). The [PowerShell script](https://github.com/fabriziosalmi/lmget/blob/main/site/install.ps1) does the same on Windows and installs `lmget.exe` into `%LOCALAPPDATA%\Programs\lmget` (`LMGET_INSTALL_DIR` changes it); it does not change your PATH, it says how. Both scripts take `LMGET_RELEASE_URL` to download from a mirror (with `LMGET_VERSION`); `checksums.txt` then comes from the mirror too, so only the attestation check proves where the archive was built. The maintainer tools `lmget-index` and `lmget-node` are not in the archives: build them from source. lmget also builds on FreeBSD, OpenBSD and NetBSD, with no release.

With Scoop, from this repository, which is its own bucket (`bucket/lmget.json`, checked by CI with Scoop on Windows Server 2025):

```powershell
scoop bucket add lmget https://github.com/fabriziosalmi/lmget
scoop install lmget
```

With pip or uv, from the releases after v0.3.2: each release carries Python wheels for macOS, Linux (glibc and musl) and Windows, amd64 and arm64, that hold the release binary unchanged and no Python code, with their build provenance attested. They are on PyPI from v0.4.0 (published when a release is, by `pypi.yml`):

```sh
uv tool install lmget     # or: pipx install lmget, pip install lmget
```

In a container, from the releases after v0.3.2: `ghcr.io/fabriziosalmi/lmget`, for linux/amd64 and linux/arm64, the release binary on a distroless base (CA certificates, a nonroot user, no shell), with its build provenance attested. The store is `/home/nonroot/.lmget`; mount a volume there to keep it.

```sh
docker run --rm -v lmget:/home/nonroot/.lmget ghcr.io/fabriziosalmi/lmget info Qwen/Qwen3-0.6B
```

In GitHub Actions, the [setup action](https://github.com/fabriziosalmi/lmget/blob/main/setup/action.yml) installs a release, checked against `checksums.txt` and its build provenance (it refuses to install when either fails), and keeps the store between runs, keyed by the hash of `lmget.lock`:

```yaml
- uses: fabriziosalmi/lmget/setup@<commit or tag>
  with:
    version: v0.3.2     # the lmget release to install, or latest
    sync: 'true'        # run lmget sync on ./lmget.lock (lockfile: changes the path)
```

The action is in the releases from v0.4.0; `@v0.3.2` and earlier do not have it. The `version` input is independent of that ref.

On Windows, lmget is tested by CI on Windows Server 2025 (the whole test suite, and `install.ps1`

[Cut here. The rest is in the README at the source.]
