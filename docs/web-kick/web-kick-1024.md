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
- **RADIO.** One journey for everyone, locked to the clock: step n starts at 1 January 2026 UTC plus n sixteenths of 170 BPM. Every listener whose device clock is right hears the same bar. The audio thread follows the clock by stretching or shortening steps by at most 0.3%, and jumps only when it is more than 30 ms off. A link with `#radio` tunes straight in.
- **Links to a moment.** Outside RADIO the address follows the journey (`#c=37` is cycle 37); a reload or a shared link starts from the start of that cycle.
- **The plate is a pad.** A touch or click on the plate fires a kick whose pressure wave starts under the finger. Dragging plays FILTER (left to right) and DRIVE (bottom to top). A second finger throws the spiral.
- **A plate that listens.** Chladni nodal lines and sand on a plate, bent by a pressure wave from every kick, around a speaker cone and a polar oscilloscope of the real output. The cone, plate and scope change skin (paper, weave, ribs, chrome) and the morph moves on the kicks.

## Controls

| Control | Action |
|---|---|
| `Space` | Play / pause |
| `A` | Toggle AUTO (the journey drives the macros; touching a slider takes over) |
| `R` | Toggle RADIO (AUTO at 170 BPM on the shared journey; a slider, the pad drag or the tempo turns it off) |
| `S` | Throw the spiral |
| `K` | Play a kick by hand |
| Plate | Tap: a kick from that point. Drag: FILTER and DRIVE. Second finger: the spiral |
| `C` | Toggle CALM: no inverted frames, no shake, softer kick flashes (remembered per browser) |
| `Up` / `Down` | Tempo +1 / -1 BPM (with `Shift`: 5), from 120 to 200 |

## Photosensitivity

The page shows flashing light, high-contrast patterns and fast motion, which may trigger seizures in people with photosensitive epilepsy. The start screen says so before anything plays and offers **Start without flashes**, which turns on CALM: no inverted frames, no shake, no red-zone room flash, and the kick's light rises over about 60 ms instead of at once, so 16th-note rolls swell rather than flicker. CALM is on by default when the system asks for reduced motion. It reduces the risk; it has not been tested against the WCAG 2.3.1 three-flashes threshold.

## Getting started

The page uses ES modules and an AudioWorklet, so it must be served over HTTP from `localhost` or over HTTPS.

[Cut here. The rest is in the README at the source.]
