# oldschoolbox

8-channel procedural groovebox VST3/AU plugin + standalone (Win, Mac, Linux)

- Source: https://github.com/fabriziosalmi/oldschoolbox
- Site: https://fabriziosalmi.github.io/oldschoolbox/
- Language: C++
- License: MIT
- Topics: 303, 909, acid, audio, audio-plugin, groovebox, midi, midi-device, midi-sequencer, sampler, sampler-instrument, teknival, tekno, vst, vst-plugin, vst3

# OldSchoolBox MKII

A 16-channel procedural Acid / Free Tekno groovebox (8 synthesized synth/drum channels + dual 4-pad sequenced Sampler A & B decks), built with JUCE 8 as a **cross-platform VST3 / AU plugin and Standalone app (macOS Universal, Windows x64 & ARM64, Linux x86_64 & arm64)**.
All 8 synth and drum voices (`KICK`, `SNARE`, `HATS`, `TOM`, `PERC 1`, `PERC 2`, `BASS`, `ACID`) are synthesized from scratch with 8x2 per-channel Insert FX (pre-fader mono saturation/HPF + post-fader stereo time FX) and 10-channel assignable / one-shot FX (`1S`), paired with a dual 4x16 pad-sequenced Chaos Sample Bus (Clean/Duck/Choke/Trim/Antialias), SpiralFx dub unit, DAW-automatable Chaosillator X-Y pad, shaped Sidechain Pro engine, 2x ADAA pre-limiter clipper + true-peak limiter, 12 Factory Presets led by 7 Free Tekno / Teknival kits, 18 hardware skins + custom `.osbtheme` JSON themes, 3 independent knob styles, 5 Visual FX modes (OFF by default with photosensitivity confirmation), and 11 hardware MIDI controller CC presets.

**User Manuals:** [English (Markdown)](https://github.com/fabriziosalmi/oldschoolbox/blob/main/docs/manual/OldSchoolBox-Manual-EN.md) | [Italiano (Markdown)](https://github.com/fabriziosalmi/oldschoolbox/blob/main/docs/manual/OldSchoolBox-Manual-IT.md) | PDFs attached to every [GitHub Release](https://github.com/fabriziosalmi/oldschoolbox/releases/latest)

## Architecture

OldSchoolBox supports **multi-output routing**: 1 stereo Main bus plus 10 optional latency-aligned stereo aux buses (`KICK`, `SNARE`, `HATS`, `TOM`, `PERC 1`, `PERC 2`, `BASS`, `ACID`, `SAMPLER A`, `SAMPLER B`) for individual mixing in your DAW, alongside a free-running internal clock (`PLAY`) for Standalone or stopped-DAW jamming.

The audio engine processes in fixed chunks (max 2048 samples) with 1-sample-accurate sub-block splitting, per-sample parameter smoothing (~10 ms), 120 automatable APVTS parameters, and zero heap allocations in `processBlock`.

Signal chain:

[Cut here. The rest is in the README at the source.]
