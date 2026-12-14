# acestep-mlx

Native macOS, MLX-first app that turns a sentence into a song, built on ACE-Step 1.5

- Source: https://github.com/fabriziosalmi/acestep-mlx
- Language: Python
- License: MIT
- Topics: ace-step, apple-silicon, macos, mlx, music-generation, swiftui, text-to-music

Type a sentence, get a song. A native macOS app for Apple Silicon Macs with 16 GB of memory that
runs [ACE-Step 1.5](https://github.com/ace-step/ACE-Step-1.5) on your Mac, with every model on
MLX. An independent project, not affiliated with the ACE-Step authors.

Version 0.4.0, a research prototype.

## Scope

| | In scope | Not in scope |
|---|---|---|
| Input | A description of the song, in English or Italian; optionally your own lyrics | Audio input: covers, remixes, extending a track |
| Output | A 30 s song with or without vocals, as WAV, kept with its lyrics and seed | Longer songs from the window, stems, MIDI |
| Controls | None besides your lyrics: voice, tempo and key come from the words of the description | Model choice, steps, guidance, LoRA |
| Machine | Apple Silicon, 16 GB, macOS 14 or later (tested on 26.4); no network after a one-time 7.7 GB download | Intel Macs, Windows, Linux; 8 GB Macs (not tested) |
| Status | Research prototype, measured on a Mac mini M4 16 GB; a download signed with a Developer ID and notarized by Apple | The laptop preset is not measured yet |

## How it works

```mermaid
flowchart LR
  you(["Your description, optional lyrics"]) --> ui
  subgraph app ["ACE-Step MLX.app"]
    ui["SwiftUI window"] --> rules
    subgraph engine ["Engine process, MLX"]
      rules["Prompt rules: voice, BPM, key, language"] --> lm["5 Hz LM: caption, lyrics, tempo, key"]
      lm --> dit["DiT turbo, 8 steps"] --> vae["VAE decoder, 48 kHz"]
    end
  end
  hf[("Hugging Face")] -. "first start only, 7.7 GB" .-> weights[("Model weights, Application Support")]
  weights --> engine
  vae --> songs[("Your songs, ~/Music/ACE-Step")]
  songs --> ui
```

The window sends your description to an engine that runs inside the app. The engine reads what
it can from your words (a voice or none, a BPM, a key), lets the language model write the
caption, lyrics and metadata, and renders the song with the diffusion model and the VAE. The
window always says what is happening, and the engine gives its memory back when the app has been
idle for a while.

## Get it

Download `ACE-Step-MLX-<version>-mac.zip` from the
[latest release](https://github.com/fabriziosalmi/acestep-mlx/releases/latest), unzip it and move
ACE-Step MLX to Applications. The app is signed with a Developer ID and notarized by Apple; the
release notes give the zip's SHA-256. It needs Apple Silicon, 16 GB of memory, macOS 14 or later
and about 10 GB of free disk; the first start downloads the models, 7.7 GB, once.

Or build it from source (Xcode or the Command Line Tools and [uv](https://github.com/astral-sh/uv)
as well):

```sh
git clone https://github.com/ace-step/ACE-Step-1.5 ~/acestep-f0/ACE-Step-1.5
git clone https://github.com/fabriziosalmi/acestep-mlx ~/acestep-mlx
cd ~/acestep-mlx/app
./scripts/bundle.sh            # builds "build/ACE-Step MLX.app", signed ad hoc
open "build/ACE-Step MLX.app"  # the first start downloads the models
```

Then type a description (or click one of the examples), optionally open "Add your own lyrics",
and press Make song (Cmd-Return). Songs play in the list (Space plays the selected one), drag out
to Finder or a DAW, and stay in `~/Music/ACE-Step`.

## What to expect

Measured on a Mac mini M4 16 GB:

| | |
|---|---|
| App size | 0.95 GB |
| First start | 7.7 GB of models downloaded once (16 min on our line), every weight file checked |
| Ready to make songs | about 33 s after the app opens |
| A 30 s song | about 20 s |
| Memory while making a song | peak 11.8 GB, about 1.2 GB more with vocals |
| Memory when idle | the engine stops after 20 min on a desktop Mac, 2 min on a laptop; the next song loads it again in about 33 s |

Known limits:

- Freetekno at 180 BPM often comes out broken (5 of 8 clips in the listening tests).
- Without a BPM in the description the language model can pick odd tempos; write one ("85 bpm")
  if it matters.
- With your own lyrics, songs are still 30 s, so only the first lines of a long text are sung.

## For developers

### How a song is made

The app runs `python -m acestep_mlx.engine_service` with the Python in
`ACE-Step MLX.app/Contents/Resources/runtime`. On the first start the engine downloads the weights it
needs from Hugging Face at pinned revisions, checks the sha256 of every weight file and marks
them done, so later starts need no network (`engine/acestep_mlx/models.py`); upstream's own
download, which would also fetch the 1.7B LM, is never used. The engine then loads the models
once and serves one request per line on stdin; stdout carries protocol events only (`download`,
`ready`, `phase`, `done`, `error`). DiT, VAE, text encoder, condition encoder, audio tokenizer
and detokenizer run on MLX with the stored bf16 weights and fp32 compute; torch is left as
upstream's orchestration code. The 5 Hz LM runs on upstream's MLX backend.

Defaults (`engine/acestep_mlx/recipe.py`, `prompt_rules.py`):

- The LM turns the prompt into a caption, lyrics and metadata.
- A prompt that names no voice (Italian or English word list; "senza voce", "no vocals" and the
  like win) makes an instrumental.
- A BPM (30-300) or a key written in the prompt constrains the LM; otherwise the LM chooses.
- Songs are 30 s; duration is never read from the prompt.
- DiT `acestep-v15-turbo`, 8 steps, shift 1.0; LM `acestep-5Hz-lm-0.6B`.
- The seed is drawn by the engine and used by both the LM and the DiT, so the seed in
  `song.json` reproduces the song.

These defaults were kept by blind A/B listening tests, with each decision rule written before
any clip was made (`bench/n5`, `bench/n6`): shift 3.0, LM 1.7B and the literal prompt did not
win clearly; the forced BPM won 3 of 3.

Request options, not shown in the window: `literal` (the prompt goes to the DiT as written),
`vocals` (true or false, instead of the word list), `duration` (10 s up to the preset's maximum),
`format` (`wav`: 32-bit float, raw; `mp3`: 320 kbps, peak at -1 dBFS, encoded by libsndfile),
`like` (a song folder: same text and metadata, new seed; the window's "Another like this"), and
`lyrics` (the window's own lyrics: sung as written, always with a voice, and the prompt is the
caption as written; the language comes from the lyrics' own words for Italian, English, Spanish,
French, German and Portuguese, else from the LM, and the LM, through upstream's `format_sample`,
picks BPM and key; `bench/n9`, `bench/n10`).

Each song is a folder `~/Music/ACE-Step/YYYYmmdd-HHMMSS-<id>/` with the audio and `song.json`
(prompt, caption, lyrics, metadata, seed, models, render time).

### Measurements

| | Result |
|---|---|
| App size | 0.95 GB (1.31 GB before leaving out the 51 distributions no engine path imports, `bench/n11`) |
| First start: model download | 7.71 GB in 958 s on this line, every weight file's sha256 checked |
| Engine start (DiT, LM 0.6B, text encoder) | 33 s (38 s the very first time, compiling bytecode) |
| 30 s song | 21.8 s, peak 11.78 GB |
| 240 s song | 130 s, peak 12.21 GB (13.40 GB with vocals) |
| Engine at rest with models loaded | 8.9 GB |
| After the idle stop | the engine process is gone within 1 s |
| Next song after the idle stop | 33 s to load, 53-54 s to a 30 s song |
| Audio vs upstream's fp32 path, same inputs | SNR 77.7 dB |
| Audio from the app vs the development install, same seed | identical samples |

Peaks are the `/usr/bin/time -l` peak memory footprint of the engine process. Song time grows
linearly, about 0.5 s per second of music; memory barely grows with duration. Upstream with its
defaults does not fit in 16 GB on this machine (MPS out of memory). More limits:

- Without a BPM in the prompt the 0.6B LM picked 40-50 BPM for an Italian folk ballad in 3 of
  6 runs, and it does not always follow the voice asked for.
- The extra memory of a song with vocals is not attributed yet.

[Cut here. The rest is in the README at the source.]
