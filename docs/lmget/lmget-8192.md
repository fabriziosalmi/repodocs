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
- **No second download.** A file of a Hugging Face model that another tool (`hf download`, transformers) already put in the Hugging Face cache is taken from there (`from=hf-cache`): lmget looks in the same repository's directory only, makes its own copy, and checks that copy against the published hashes like a download. If it does not match, the file is downloaded. On APFS the copy is a clone and takes no extra space; elsewhere it takes the file's size, unless the filesystem shares blocks (Btrfs, XFS). The plan's `to_fetch` still counts these files: it says what the store does not hold. Files another tool put in the cache stay its own: lmget neither changes them nor removes them with `lmget rm` (on Windows without symlinks, where the snapshot holds the files themselves, `rm` does remove those with the same bytes).
- **Checked by content, not only by hash.** Before a file is stored or exported, its header is checked the way the reference loader reads it, and pickle content that runs code is refused under any other name (see Content checks). Refused files exit with code 5.
- **Enough disk first.** A download that would leave less than 512 MiB free on the store's disk does not start (exit code 7).
- **Safer defaults.** Pickle weights (`.bin`, `.pt`, `.pth`, `.ckpt`, `.ot`, `.joblib`, `.pkl`, `.pickle`) are skipped when the repository lists any `.safetensors` file, even one that `--include` or `--exclude` leaves out (`--allow-pickle` keeps them). A `.bin` next to a `.xml` of the same name is OpenVINO weights, not a pickle. File paths that would leave the model directory, that contain control characters, that contain invisible code points (which some filesystems drop, so two names could land on one file), or that pass through `.git` or a name a filesystem folds onto it, are refused, whatever the source. Two files whose names differ only in case or Unicode form are refused before downloading when the target's filesystem treats them as one (macOS and Windows by default). Sizes above 16 TiB are refused.

Flags and environment:

- `--to hf` links into the Hugging Face cache (the default for Hugging Face models); `--to ollama` into Ollama's models directory (the default for Ollama models, and for Ollama models only); `--to omlx`, `--to lmstudio`, `--to jan`, `--to localai`, `--to exo`, `--to colibri` and `--to comfyui` into those apps' models folders (see Apps); `--to dir:PATH` into a plain directory; `--to none` keeps the files in the store only.
- The Hugging Face cache is `$HF_HUB_CACHE`, else `$HF_HOME/hub`, else `$XDG_CACHE_HOME/huggingface/hub`, else `~/.cache/huggingface/hub`.
- `--dry-run` stops after the plan, as `lmget info` does. For a Hugging Face model with a transformers `config.json`, the plan also says whether the model fits this machine: the selected weights plus the KV cache (keys and values, 16-bit) for 8192 tokens (or the model's maximum, if lower), against the memory lmget lets a model use here, the same budget nicknames use (85% of an NVIDIA GPU's memory, 30% of Apple Silicon's unified memory, 50% of the RAM otherwise). Hybrid models count only their full-attention layers; a sliding window makes the figure an upper bound and says so; an architecture whose cache lmget cannot count (such as MLA) gets no figure. Activations, runtime overhead and speed are not estimated. It reads `config.json` only (a few kB, checked against the hash in the plan, never stored), from the store or the source, and not for a plan that a revoked file or the license policy refuses.
- `--conns N` sets the parallel connections per file (default 8).
- `--lockfile PATH` uses another lockfile than `./lmget.lock`.
- `--plain` writes plain log lines even on a terminal, and so does `TERM=dumb`; `--json` writes events (see below).
- `HTTPS_PROXY`, `HTTP_PROXY` and `NO_PROXY` are honored for every request.
- `-y` is short for `--yes`; `lmget completion` prints shell completion scripts.
- `lmget --version` prints the version.

## Content checks

A matching hash proves the bytes are what the source publishes, not that they are what the name says. Before a file is stored or exported under its name, its header is walked the way the reference loader reads it, and refused where that loader refuses it: for `.safetensors`, the JSON header must describe every tensor with a known size and the tensors must tile the data exactly, with no gap, overlap or trailing bytes (as the `safetensors` library checks); for `.gguf` versions 2 and 3, counts, strings and arrays must fit in the file, at most 65,536 tensors and 65,536 keys, keys and tensor names must not repeat or contain a NUL byte, and the tensors must follow one another from the aligned data section within the file (as llama.cpp checks), up to the first tensor type lmget cannot size: the tensors after it are not placed. A `.gguf` file of another version is only checked for the GGUF magic. Header fields that point past the file are how a crafted model attacks the program that opens it. A dtype or tensor type newer than lmget is not refused; it is only not sized. Python pickle content that runs code when loaded is refused unless the file has a pickle name (listed below). Pickles are detected by walking their opcodes (protocols 0 to 5) for one that imports or calls code (a stream still well-formed after a million opcodes counts as a pickle, so padding cannot push the call out of reach), and by the protocol 2 to 5 header; a zip with a `.pkl` entry, as `torch.save` writes, counts as one, and so does a zip lmget cannot read or whose directory is larger than 16 MiB, or such a zip appended after another format's header. Text files (`.json`, `.txt`, `.md`, `.yaml`, `.yml`, `.jinja`, `.html`, `.csv`, `.tsv`, `.cfg`, `.ini`, `.toml`, `.py`) are not inspected for pickles, so a zip appended to a text file is not detected; only a text file that starts as a zip is checked. Refused files exit with code 5.

## Nicknames

```sh
lmget qwen                  # proposes a Qwen3.5 variant for this machine and asks
lmget qwen --yes            # takes the proposal without asking
lmget info qwen             # shows the proposal and its plan, downloads no weights
lmget qwen --for 4GB        # a variant whose weights fit in 4 GB
lmget qwen --format gguf    # or safetensors, mlx, ollama
lmget qwen --to ollama      # for that app
```

A lowercase name of letters, digits, `.`, `_` and `-`, without `/` or `:`, is a nickname (the names of lmget's commands excepted). lmget reads this machine (memory, Apple Silicon, an NVIDIA GPU through `nvidia-smi`, a container's memory limit) and the apps installed (oMLX, LM Studio, Ollama), then proposes one variant:

- The target, for a chat model, is the first installed app, in the order oMLX (Apple Silicon only), LM Studio, Ollama, for which the family has a variant that fits; else the Hugging Face cache. Other kinds (transcription, embeddings, reranking, image embeddings) go to the Hugging Face cache, where transformers and sentence-transformers read them. `--to` sets it.
- The format is the best one the target loads that has a variant that fits, in this order: oMLX: MLX, then safetensors; LM Studio: MLX then GGUF on Apple Silicon, GGUF elsewhere; Ollama: the registry's models; the Hugging Face cache: safetensors, then MLX (Apple Silicon only), then GGUF. `--format` sets it.
- The size is the largest variant whose weights fit the memory budget, and the disk: 30% of the memory on Apple Silicon (on a 16 GB Mac, 5.15 GB: an 8B model at 4 bits, 4.35 GB, fits, and a 9B one at 5.98 GB, which does not run there with its context, does not), 85% of an NVIDIA GPU's memory for safetensors and GGUF, 50% of the memory otherwise. `--for` sets the budget.
- The choice depends on the machine, not on what is free at the moment, so it is the same every time. When the memory free now is below the model's weights, lmget says so. It also names the next size up.

Nothing is downloaded without a yes: on a terminal lmget asks, `--yes` answers in advance, and without a terminal (a script, CI, or `--json`) it stops with exit code 2 and prints the concrete command, because a script should name its model. Answering no also exits with code 2. `--for`, `--format` and `--yes` with a model that is not a nickname exit with code 2. `lmget.lock` records the concrete model and commit, never the nickname, so `lmget sync` reproduces the same files on any machine.

The project's nicknames are `aliases.json` next to the index, signed by the same keys; `lmget index` fetches it, and a nickname refreshes it once a day, using the cached copy when that fails. It is refused when the signature is not valid, when it is older than one already accepted, and when it has expired. Every Hugging Face variant in it was resolved at its source when the list was built: not gated, a license on the allowlist, no pickle selected, no code from the repository needed to load it (no `auto_map` in `config.json`), and files that match its format. An Ollama variant was resolved on the registry and carries the license the maintainer declares, since the registry gives none. Variants name a repository, not a commit: a nickname downloads what the repository holds today, verified as any download, and the lock pins the commit it got. The list is built from [`aliases.toml`](https://github.com/fabriziosalmi/lmget/blob/main/aliases.toml) in this repository.

Your own nicknames go in `aliases.toml` in the store (`~/.lmget/aliases.toml`, or `$LMGET_HOME/aliases.toml`), and win over the project's:

```toml
[aliases]
mine = "hf:mlx-community/Qwen3.5-4B-4bit"
asr  = "openai/whisper-small"
```

## lmget run

```sh
lmget run qwen "what model are you?"            # a nickname: proposal, yes, download, ask
lmget run ollama:smollm2:135m "hello"
lmget run mlx-community/Qwen3.5-0.8B-4bit "hi" --to omlx
lmget run Qwen/Qwen3-0.6B "hi" --endpoint http://127.0.0.1:8000   # vLLM, llama-server, ...
echo "summarize this" | lmget run qwen --yes
```

`run` does what `lmget get` does, links the model where an app loads it, and sends the prompt to that running app; lmget itself runs no model. The answer goes to stdout, the reasoning of a model that thinks aloud to stderr, and with `--json` both come as one `answer` event (`app`, `url`, `model`, `text`, `first_token_s`, `total_s`). `--max-tokens` caps the answer (default 512).

- The app: for a nickname, the one the proposal names; for an Ollama model, Ollama; for a Hugging Face model, the first installed app among oMLX and LM Studio that can load the files. `--to` names it. `--endpoint` asks an OpenAI-compatible server instead, and puts the model in the Hugging Face cache, where such servers read it.
- The address: oMLX's `server.host` and `server.port` in its settings (only those keys are read), else `127.0.0.1:8000`, or `LMGET_OMLX_URL`; LM Studio at `127.0.0.1:1234`, or `LMGET_LMSTUDIO_URL`; Ollama at `OLLAMA_HOST`, else `127.0.0.1:11434`. An app is recognised by how it answers, not by its port: a server on that port that is another app is refused. When the address is not this machine, lmget says that the prompt goes there.
- oMLX is recognised by its `/health` answer, without any key; the key you give for LM Studio goes only when LM Studio asks for one; the key for `--endpoint` goes to the address you gave. oMLX discovers models when it starts. After linking a model, lmget asks oMLX to look again (`/admin/api/reload`), which oMLX allows with its API key, given to lmget in `LMGET_OMLX_API_KEY`, or on loopback with its key verification turned off; otherwise lmget says to restart oMLX. lmget never reads another app's keys. `LMGET_LMSTUDIO_API_KEY` and `LMGET_RUN_API_KEY` (for `--endpoint`) are sent when set.
- When the app has not enough memory, lmget says so in the app's words and records it in the history; for 7 days a nickname then proposes a variant smaller than the one that did not fit, and says why. That cap only lowers the machine's budget, and it is not recorded as your choice.
- The prompt and the answer are never written to the history.

Checked live on 2026-11-17 with oMLX 0.8.0rc1 on an M4 Pro with 16 GB: the model was linked, oMLX reloaded and listed it, and its memory guard refused the prompt (it needed about 1.17 GB, the machine had 0.07 GB free); lmget reported it as a memory error. Ollama and LM Studio are covered by tests against simulated servers only.

## Apps

```sh
lmget mlx-community/Qwen3.5-0.8B-4bit --to omlx
lmget unsloth/Qwen3.5-4B-GGUF --include '*Q4_0*' --to lmstudio
lmget unsloth/Qwen3.5-4B-GGUF --include '*Q4_K_M*' --to jan
lmget unsloth/Qwen3.5-4B-GGUF --include '*Q4_K_M*' --to localai
lmget mlx-community/Qwen3-0.6B-4bit --to exo
lmget Justvugg/Qwen3-Coder-30B-A3B-colibri-int4 --to colibri
lmget Comfy-Org/Z-Image-Turbo --include z_image_turbo_bf16.safetensors --include qwen_3_4b.safetensors --include ae.safetensors --to comfyui
lmget Comfy-Org/Flux-1-Schnell --include flux1-schnell.safetensors --to comfyui:diffusion_models
```

lmget links the files into the app's models folder (hard links on the same disk, symlinks into the store otherwise), in the layout the app reads. Only Hugging Face models go there, and a target that cannot hold the selection is refused before anything is downloaded. Each folder can be set with a variable; a path must be absolute, `~/` is expanded.

| `--to` | Folder | Layout | Loads |
|---|---|---|---|
| `omlx` | `$LMGET_OMLX_DIR`, else `model.model_dir` in `~/.omlx/settings.json` (only that key is read), else `~/.omlx/models` | `<org>/<name>/` | `config.json` and `*.safetensors` |
| `lmstudio` | `$LMGET_LMSTUDIO_DIR`, else `~/.lmstudio/models` | `<org>/<name>/` | GGUF; MLX on Apple Silicon |
| `jan` | `$LMGET_JAN_DIR`, else Jan's data folder: `~/Library/Application Support/Jan/data` (macOS), `%APPDATA%\Jan\data` (Windows), `$XDG_DATA_HOME/Jan/data` or `~/.local/share/Jan/data` (Linux) | `llamacpp/models/<org>/<name>/` with a `model.yml` | one GGUF, and at most one `mmproj` file |
| `localai` | `$LMGET_LOCALAI_DIR`, else `$LOCALAI_MODELS_PATH`, else `$MODELS_PATH`, else `~/.localai/models` (the LocalAI launcher's folder) | flat: `<file>.gguf` | GGUF |
| `exo` | `$LMGET_EXO_DIR`, else `$EXO_DEFAULT_MODELS_DIR`, else `~/$EXO_HOME/models`, else `~/.exo/models` (macOS, Windows), `$XDG_DATA_HOME/exo/models` or `~/.local/share/exo/models` (Linux) | `<org>--<name>/` with `.exo-download.json` | `config.json` and `*.safetensors` |
| `colibri` | `$LMGET_COLIBRI_DIR`, else `~/colibri-models` (the folder colibri's setup downloads into without `--dir`) | `<org>--<name>/` with `.colibri-download.json` | `config.json` and `*.safetensors`: a colibri container |
| `comfyui` | `$LMGET_COMFYUI_DIR`, else `<basePath>/models` from ComfyUI Desktop's `config.json` (`~/Library/Application Support/ComfyUI`, `%APPDATA%\ComfyUI`; only that key is read), else comfy-cli's default workspace `~/Documents/comfy/ComfyUI/models` (macOS, Windows) or `~/comfy/ComfyUI/models` (Linux), whichever exists | flat, a folder per kind: `<folder>/<file>` | `*.safetensors` and ComfyUI's other weight files |

- oMLX: checked with oMLX 0.8.0rc1 on 2026-11-17: it found a model lmget exported and listed it by its directory name (`Qwen3.5-0.8B-4bit`); its log also showed it listing MLX models from the Hugging Face cache as `<org>--<name>`.
- LM Studio: a folder moved in the app is kept in no documented file, so set `LMGET_LMSTUDIO_DIR` then.
- Jan: lmget writes the `model.yml` Jan writes when it imports a GGUF (`model_path` relative to the data folder, `name`, `size_bytes`, `model_sha256`, and the `mmproj_` fields), plus the key `lmget_export: true`. Jan rewrites `model.yml` with keys of its own and keeps that one, so lmget still knows the file as its own. A `model.yml` without that key is Jan's, and lmget does not overwrite it.
- LocalAI: the file name is the model name. The `local-ai` command reads its models from `./models` in the folder where it starts, unless `--models-path` or one of the two variables says otherwise: point `LMGET_LOCALAI_DIR` at the same folder.
- exo: `.exo-download.json` is the manifest exo writes after it has verified a download (repository, commit, and each file's path, size and hash); exo takes a folder with a complete manifest as a downloaded model. exo runs the models it has a model card for (`mlx-community/Qwen3-0.6B-4bit` has one), so a repository outside its list is stored but not offered.
- colibri: `.colibri-download.json` is the manifest colibri's setup writes when a download is complete (repository, revision, and each file's path and size); colibri takes a folder with a complete manifest whose files are all there, at their sizes, as a downloaded model. lmget adds the key `lmget_export: true`, which colibri does not read, so it knows its own: a folder colibri downloaded itself is never overwritten nor removed. Start it with `./start-here.sh --model-dir ~/colibri-models/<org>--<name>`, or `COLI_MODEL=~/colibri-models/<org>--<name> ./coli chat`; its setup names the folders of its own catalog by id and does not look for this one. A GGUF goes to `--to dir:PATH`, then `./coli import`, which writes colibri's model folder beside it. A dry run to colibri gives no memory figure: colibri keeps only a model's dense part in memory and streams its experts from the disk, so the whole weights say nothing about whether it runs.
- ComfyUI: workflows name a model by its file name in a folder (`diffusion_models`, `text_encoders`, `vae`, `loras`, `checkpoints`, ...), so each selected weight file is linked flat into its folder, and the rest of the repository stays in the store. The folder comes from `--to comfyui:FOLDER` when given; else from the file's path, where a directory is named as a ComfyUI folder, as in the Comfy-Org repositories (`split_files/vae/ae.safetensors` goes to `vae/`); else from its tensors: a safetensors file with `model.diffusion_model.*` tensors is a full checkpoint (`checkpoints/`), as ComfyUI's checkpoint loader reads one. That is read from the stored file after its hash is verified. Any other file is not guessed: lmget asks for the folder, and the command it suggests downloads nothing again. Two files that would have one name in one folder are refused before the download, and so is a file inside a repository in the diffusers layout (`model_index.json`, a folder per component): ComfyUI loads single files, and that layout's `vae/` is not ComfyUI's. lmget does not find a ComfyUI installed somewhere else, nor the newer Desktop's installations: set `LMGET_COMFYUI_DIR` to its `models` folder.
- The layouts of LM Studio, Jan, LocalAI, exo, colibri and ComfyUI follow their documentation and source code; they have not been checked against the running apps yet. `lmget run` asks oMLX, LM Studio and Ollama; for Jan, LocalAI, exo, colibri and ComfyUI, start the app and ask it.

A model in an app folder has one revision at a time: updating it replaces the links lmget made and removes the ones the new revision no longer has, so the app never loads two revisions mixed. Files that lmget did not create are left alone, and one in the way stops the export. `lmget rm` removes only lmget's links and the `model.yml`, `.exo-download.json` or `.colibri-download.json` it wrote.

Text Generation WebUI keeps its models in `user_data/models` inside its install folder, where it finds a GGUF at any depth and a safetensors model as one folder per model; the plain-directory target fills it (here installed in `~/textgen`):

```sh
lmget unsloth/Qwen3.5-4B-GGUF --include '*Q4_K_M*' --to dir:$HOME/textgen/user_data/models/Qwen3.5-4B-GGUF
```

### Works with

What an app reads, and the lmget target that fills it. Read from each project's source or documentation on 2026-11-18.

- **The Hugging Face cache** (`--to hf`, the default): transformers, sentence-transformers, llama.cpp (`-hf` downloads into it and reads it), Goose's local inference, Lemonade.
- **Ollama** (`--to ollama`): Ollama, RamaLama's `ollama://` models, and the apps that ask Ollama for a model: Open WebUI, Page Assist, Hollama, Oterm, among others.
- **The apps above**: oMLX, LM Studio, Jan, LocalAI, exo, colibri, ComfyUI.
- **A plain directory** (`--to dir:PATH`): Text Generation WebUI (above), and apps given a file path: KoboldCpp (`--model`), llamafile (`-m`), llama-server (`-m`).
- **Through a server**: chat and agent apps that keep no model files of their own (LobeChat, LibreChat, Cherry Studio, Chatbox, SillyTavern, Dify, Langflow, and others) use whatever model the local server they are pointed at (Ollama, LM Studio, oMLX, LocalAI, Jan, a vLLM or llama-server) has, and lmget fills that server's folder.

## Ollama

```sh
lmget ollama:qwen3:0.6b                        # name[:tag], tag latest by default
lmget ollama:huihui_ai/qwen3-abliterated:0.6b  # namespace/name:tag
lmget https://ollama.com/library/qwen3:0.6b    # URLs work too
lmget ollama:qwen3:0.6b --to dir:./models/qwen3
lmget hf.co/unsloth/Qwen3-0.6B-GGUF:Q4_K_M     # a GGUF repository on Hugging Face, for Ollama
```

lmget reads the manifest of the tag from `registry.ollama.ai` and identifies the model by the sha256 of that manifest, which is the commit shown in the plan and pinned in `lmget.lock`. Every layer is a file of the plan, named after its type (`model.gguf`, `template`, `system`, `params.json`, `license`, ...), and verified against the sha256 digest the manifest gives for it; `manifest.json` itself is always part of the download. The model layer must be a GGUF file.

Ollama models are exported by default to Ollama's models directory (`$OLLAMA_MODELS`, else `~/.ollama/models`): the layers are linked as `blobs/sha256-<digest>` (hard links on the same disk) and the manifest is written as the tag file, as a copy: a tool that rewrites the tag file cannot change the store. The Ollama export needs every layer, so `--include` and `--exclude` work only with `--to dir:` or `--to none`; otherwise lmget stops with exit code 2 before downloading. `lmget rm ollama:<name>:<tag>` removes only what lmget wrote: blobs and tag files that Ollama downloaded itself are left in place, and so is a layer that another tag still names, whoever wrote that tag.

The registry serves manifests by tag only. `sync` therefore rebuilds a locked Ollama model from the manifest an earlier pull verified for that same name, and fetches missing layers by digest even after the tag has moved; without such a manifest in the store, the tag must still point at the locked one, or `sync` stops with exit code 5. Only public models are supported from the Ollama registry, and no token is sent to it.

### GGUF repositories on Hugging Face

Hugging Face serves its GGUF repositories to Ollama under the name `hf.co/<org>/<name>:<quantization>`, the one its "Use this model: Ollama" button gives (also accepted as `ollama:hf.co/...`). For that name lmget asks Hugging Face's registry (`huggingface.co/v2/...`) for the manifest Hugging Face builds: the GGUF file as the model layer, with the chat template and the parameters. The model layer's digest is the sha256 Hugging Face publishes for the GGUF file, so a GGUF already in the store is not downloaded again. The model lands in Ollama as `hf.co/<org>/<name>:<quantization>`, where Ollama's own pull of that name puts it, ready for `ollama run`. The Hugging Face token goes to Hugging Face, so gated repositories work once their terms are accepted.

`lmget <org>/<name> --to ollama` on a GGUF repository stops before downloading and gives the `hf.co/...` name to use instead.

Checked on 2026-11-18 with Ollama 0.40.16 on a Mac mini: lmget fetched `hf.co/unsloth/Qwen3-0.6B-GGUF:Q4_K_M` (397 MB, four layers, every digest verified); with its network cut, Ollama listed the model, read the chat template from the GGUF, and answered a chat.

## Signed index and nodes

The project keeps a signed index of models it mirrors: for each, the reference, the commit and every file with its size and sha256, and the nodes that serve those files by hash. `lmget index` fetches it, verifies its minisign signature against the index keys in force (the built-in project key until a key list is accepted, then the keys that list names, see below), refuses an index older than the highest one it ever accepted (even after that one expired), an index past its expiry date, and an index valid for more than 60 days, and keeps it in the store. A lock pinned on a tag or branch (`Org/Name@v1.0`) uses the index too when its commit is listed. The index lists Hugging Face models only, so the nodes stand in for Hugging Face, not for Ollama, OCI or URL sources. It is published at `https://lmget.org/index.json`; `LMGET_INDEX_URL` points lmget at another index (https only), and `LMGET_INDEX_KEY` adds one index key, trusted next to the others and never in place of them. A store keeps one record of the highest accepted sequence, whatever the URL the index came from.

Two kinds of keys sign it. The root key (key number `736BC89C91E98921`, built into lmget) stays offline and signs one file: `keys.json`, next to the index, which lists the keys allowed to sign the index and the keys that are revoked. While a valid key list is known, the index keys are exactly the ones it lists, plus a key given in `LMGET_INDEX_KEY`.

[Cut here. The rest is in the README at the source.]
