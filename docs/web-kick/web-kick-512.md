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
- **A journey that does not get boring.** A 56-bar arc (intro, groove, build, drop, break) whose build, drop and break variants, key, phrase fills and peaks rotate from cycle to cycle. The arrangement repeats every 120 cycles, about 2 h 38 min at 170 BPM. Nothing is random: a session is reproducible from the first hit.
- **The spiral.** One cycle in seven, the end of the build is thrown into a freetekno spiral: two beats through a jet flanger into a dotted-16th dub delay chopped on the 16ths, in stereo. The SPIRAL button throws one by hand.
- **Four macros, with a red zone.** THUMP, DRIVE, RUMBLE and FILTER. Past 85% (below 12% for FILTER) each runs beyond its normal range, in sound and picture. The automatic journey enters the red zone only for a short peak, one cycle in five.
- **RADIO.** One journey for everyone, locked to the clock: step n starts at 1 January 2026 UTC plus n sixteenths of 170 BPM. Every listener whose device clock is right hears the same bar.

[Cut here. The rest is in the README at the source.]
