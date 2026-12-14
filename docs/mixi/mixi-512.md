# mixi

Deterministic audio workstation. Browser-native. Zero install. Dual decks, Rust/Wasm DSP, WebGPU visuals, 19 instruments, automixer, beatmatching, 17 skins, MIDI, headphone cue.

- Source: https://github.com/fabriziosalmi/mixi
- Site: https://www.mixidaw.com/
- Language: TypeScript
- Topics: audio, audio-workstation, beatmatching, daw, dj, dsp, electron, midi, mixer, music, rust, synth, vitepress, wasm, web-audio, webgpu

# [MIXI](https://www.mixidaw.com/app/)

  Deterministic audio workstation. Browser-native. Zero install.

  Dual decks, Rust/Wasm DSP, WebGPU visuals, 19 instruments, automixer, beatmatching, 17 skins, MIDI, headphone cue.

[**Launch in Browser**](https://www.mixidaw.com/app/)  ·
[Download Desktop](https://github.com/fabriziosalmi/mixi/releases/latest)  ·
[Website](https://www.mixidaw.com/)  ·
[Discussions](https://github.com/fabriziosalmi/mixi/discussions)

    [**macOS (ARM64)**
.dmg](https://github.com/fabriziosalmi/mixi/releases/latest)
    [**macOS (Intel)**
.dmg](https://github.com/fabriziosalmi/mixi/releases/latest)
    [**Windows**
.exe](https://github.com/fabriziosalmi/mixi/releases/latest)
    [**Linux**
.AppImage](https://github.com/fabriziosalmi/mixi/releases/latest)
    [**Browser**
Zero install](https://www.mixidaw.com/app/)

## What This Is

MIXI is a dual-deck DJ engine and step sequencer that runs entirely inside a web browser. The DSP pipeline runs in Rust/Wasm (AudioWorklet) or falls back to hand-wired Web Audio API nodes. No Tone.js. No third-party audio wrappers. No server required.

Load two tracks. Mix them. The groovebox runs in parallel on its own bus. The automixer watches phase, spectrum, and headroom on a 50ms tick and applies corrections as visible, non-destructive mutations. Plug in a MIDI controller and it maps to anything. Pick one of 17 skins or write your own in pure CSS.

It ships as a static site. It also packages as an Electron desktop app for macOS, Windows, and Linux.

[Cut here. The rest is in the README at the source.]
