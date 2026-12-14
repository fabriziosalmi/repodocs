# web-kick

Automatic Bass Drum Kick Generator

- Source: https://github.com/fabriziosalmi/web-kick
- Site: https://fabriziosalmi.github.io/web-kick/
- Language: JavaScript
- License: MIT
- Topics: audio, audiovisual, creative-coding, fragment-shader, generative-art, music-visualization, shaders, vj, webaudio, webgl2

A 170 BPM tekno kick, synthesized live in your browser and drawn as a vibrating plate. No samples, no build step, no dependencies: a static page.

**[Kick it now](https://fabriziosalmi.github.io/web-kick/)**

## What it does

- **A synthesized kick.** Dual-stage pitch envelope, tonal knock, noise click and beater, split-band drive at 2x oversampling (clean sub under 85 Hz, two saturation stages above it), a phase-locked sub-octave and a kick-ducked rumble comb network. It runs in an AudioWorklet, on the audio thread, so a busy page or a slow phone cannot starve it.

[Cut here. The rest is in the README at the source.]
