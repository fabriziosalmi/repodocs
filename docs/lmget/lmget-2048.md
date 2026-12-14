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

On Windows, lmget is tested by CI on Windows Server 2025 (the whole test suite, and `install.ps1` against a good and a bad checksum), not yet on a Windows desktop. There: a model is hard-linked where it is exported when the store and the target are on one drive, and copied otherwise, since symlinks need Developer Mode; lmget checks the free space of that drive before copying, and knows its copies by their bytes: `rm` removes them, an update replaces them, and the Hugging Face snapshot is not copied again. Keeping the store (`LMGET_HOME`) on the drive of your caches avoids the copies. In the Hugging Face cache the snapshot holds the files themselves, as `huggingface_hub` does on Windows without symlinks. Read-only is an attribute shared by all hard links of a file there, and removing one clears it: lmget sets it again on a blob each time it checks it. File paths that Windows would not store as written are refused: device names (`NUL`, `COM1`, ...), `:`, `<>"|?*`, a trailing dot or space, and 8.3 short names such as `GIT~1`.

## Usage

```sh
lmget Qwen/Qwen3-0.6B                          # download, verify, link into the Hugging Face cache
lmget info Qwen/Qwen3-0.6B                     # the plan only: files, sizes, hashes, license, checks
lmget Qwen/Qwen3-0.6B@<branch|tag|commit>
lmget https://huggingface.co/Qwen/Qwen3-0.6B   # URLs work too
lmget Qwen/Qwen3-0.6B --to dir:./models/qwen3  # plain directory instead of the HF cache
lmget unsloth/Qwen3-8B-GGUF --include '*Q4_K_M*'
lmget https://huggingface.co/unsloth/Qwen3-8B-GGUF/resolve/main/Qwen3-8B-Q4_K_M.gguf   # one file
lmget https://example.org/models/tiny.gguf     # any https URL, saved in the current directory
lmget 'https://example.org/models/tiny.gguf#sha256=<64 hex>'   # with the hash you expect
lmget ollama:smollm2:135m                      # into Ollama: ollama run smollm2:135m
lmget qwen                                     # a nickname: the Qwen3.5 variant that fits this machine (see below)
```

`lmget get <model>` is the same as `lmget <model>`. When the current directory holds an `lmget.lock`, `lmget get` adds the model to it or updates its entry, even without `--lock` (see Lockfile).

What happens on every run:

- **Plan first.** The revision is resolved to a commit, and every file is listed with its size and published hash before a byte is downloaded. A Hugging Face repository typed in another case (`qwen/qwen3-0.6b`) is stored under its own spelling (`Qwen/Qwen3-0.6B`), where transformers looks for it.
- **Verified.** Large files (stored with Git LFS) are checked against their sha256; small files against their git blob id (the hash git gives a file), and their sha256 is recorded. A mismatch discards the partial file and exits with code 5.
- **Resumable.** Interrupt at any time; the same command resumes from the last completed chunk. A server that ignores range requests (some direct URLs and plain file servers used as origins) sends the whole file again.
- **Content-addressed.** Files are stored once by sha256 in `~/.lmget` (or `$LMGET_HOME`) and hardlinked into the target, so nothing is copied twice (across filesystems, where a hard link is impossible, the target gets a symlink to the store). An exported file is a hard link to its blob, so a tool that rewrites it in place rewrites the blob: the store keeps each blob's size and modification time, and when that time moves lmget hashes the blob again and moves it to `quarantine/` if its bytes changed, so the next pull fetches it again.
- **Checked by content, not only by hash.** Before a file is stored or exported, its header is checked the way the reference loader reads it, and pickle content that runs code is refused under any other name (see Content checks). Refused files exit with code 5.
- **Enough disk first.** A download that would leave less than 512 MiB free on the store's disk does not start (exit code 7).
- **Safer defaults.** Pickle weights (`.bin`, `.pt`, `.pth`, `.ckpt`, `.ot`, `.joblib`, `.pkl`, `.pickle`) are skipped when the repository lists any `.safetensors` file, even one that `--include` or `--exclude` leaves out (`--allow-pickle` keeps them).

[Cut here. The rest is in the README at the source.]
