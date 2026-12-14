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

[Cut here. The rest is in the README at the source.]
