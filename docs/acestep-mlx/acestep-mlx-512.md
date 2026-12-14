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

[Cut here. The rest is in the README at the source.]
