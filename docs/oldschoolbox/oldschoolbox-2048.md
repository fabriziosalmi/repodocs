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

```
8x Voice DSP (KICK, SNARE, HATS, TOM, PERC 1, PERC 2, BASS 303, ACID 303)
  --> Pre-Fader Mono Insert FX (KICK Over-Clip/HPF180, SNARE Crunch, TOM Tape, BASS/ACID RAT/HPF135)
  --> Smoothed VOL + Equal-power PAN + Mono crossover (< 300 Hz / 150 Hz in TIGHT mode)
  --> Post-Fader Stereo Insert FX (SNARE Room, HATS Pan/Phaser, TOM/PERC Delays & Flangers)
  --> 10-Channel Assignable / One-Shot Per-Slot FX (Step-Lock / Momentary / Latch, 8 algorithms)
  --> Latency-aligned Aux stereo buses (1..10, including Sampler A/B) + Sum to Main stereo bus
  --> Dual 4x16 Pad-Sequenced Sampler A & B (8 Tekno DNA banks + 13-tap sinc antialias WAV/AIFF, Clean/Duck/Choke/Trim)
  --> Master Drive ("Mackie 1202 Redline" 2x OS ADAA, switchable PRE-FX or POST-FX)
  --> SpiralFx (4-pt Hermite Jet Flanger + 3/16 gated dub delay + 2x ADAA drive from Perc1/Perc2/Samplers)
  --> Master Delay (4-pt Hermite stereo, BPM-synced or free, wet HPF @ 300 Hz, kick-ducked, DUB THROW)
  --> Master Reverb (parallel send Dattorro 1997 plate tank, 18 ms pre-delay, 160 Hz input HPF, 250 Hz wet HPF, kick-ducked)
  --> Master Glue Compressor (70 Hz 2-pole SC HPF, RMS+Peak, NY parallel mix)
  --> Phase-Coherent M/S Mono-Maker (LR4 Side HPF + AP2 Mid @ 120 Hz) + Momentary KILL SUB (LR4 @ 120 Hz) + TIGHT 40 Hz low-cut
  --> Chaosillator X-Y Pad (DAW-automatable, split SMPL A/B targets, 2x OS Gate, 5 ms mode/target fades)
  --> Zero-Notch 3-Band LR4 DJ Isolator (LOW/MID/HIGH) + Bipolar WASH (LP/HP)
  --> Master FX A/B Bypass + Master VOL + 2x OS ADAA Pre-Limiter Clipper (`CLP`)
  --> C1 Soft-Knee Dual-Release True-Peak Limiter (latency-preserving bypass, -3.0..-0.3 dBTP ceiling, -6..+6 dB trim)
  --> Post-Limiter Mono Check + -18 dB Monitor Dim + Output Analyzer (log dB meter, Limiter GR, LUFS-S/M/I, dBTP, PSR, <120 Hz phase, kick-synced 32 ms scope)
```

Mute/Solo logic is evaluated per voice before rendering.
Muted or non-soloed channels still tick their sidechain envelopes to avoid state drift.

## What's New in MKII

### Sound System DSP, 8x2 Channel Insert FX & Dual 4x16 Sampler A/B
- **303 Diode Ladder (18 dB/oct, 4x Oversampled)**: ZDF diode ladder with 96-tap FIR decimator, 4x OS Devil Fish Filter-FM, asymmetric square shaper, sub-bass resonance compensation, phase-reset on non-slid attacks, sample-rate-invariant 18 Hz DC blocker, and `BASS` (sub/offbeat) vs `ACID` (2-pole 135 Hz HPF screaming 303).
- **Calibrated Analog Drum Voices**: polyphase half-band 2x oversampling across all 6 drum voices (`KICK`, `SNARE`, `HATS`, `TOM`, `PERC 1`, and `PERC 2`); 808 XOR metallic shimmer on `HATS`; 3rd modal partial on `SNARE`; `1.58x` modal partial on `TOM`; `1.482x` 808 cowbell pair on `PERC 2`; live per-buffer `KICK` parameter refresh (`DRIVE`, `SUB`, `RUMBLE`).
- **8x2 Per-Channel Insert FX + 10-Channel Assignable One-Shot FX (`1S`)**: pre-fader mono saturation/HPF inserts (`KICK` Over-Clip / HPF 180, `SNARE` Crunch, `TOM` Tape, `BASS`/`ACID` RAT / HPF 135) plus post-fader stereo time FX (`SNARE` Room, `HATS` Pan/Phaser, `TOM`/`PERC` Delays & Flangers), joined by 10 assignable/one-shot FX slots (`BeatRepeat`, `TapeStop`, `DubThrow`, `TransientPunch`, `CombResonator`, `AcidChorus`, `FormantCarve`) with 64-step Step-Lock, Momentary, and Latch modes.
- **Dual 4x16 Pad-Sequenced Sampler A & B (`SAMPLER A` / `SAMPLER B`)**: two independent 4-pad decks (`P1..P4`) in `SMPL` and `PRO HUD` with swipe-to-paint 16-step sequencer lanes, `CLN` full-range bypass, `DCK` kick ducking, `STP` panic stop, `M`/`S` deck controls, Choke Groups (`OFF`/`A`/`B`), End Trim, 13-tap Blackman-sinc pitch-up antialiasing, `Clear Custom WAV`, Aux Buses 9 and 10, and full Scene `A..D` capture/recall.
- **Master Sound System & Sidechain Pro Chain**: 2x OS ADAA Mackie 1202 Drive (`PRE`/`PST` FX), parallel Dattorro Plate Reverb with 18 ms pre-delay, 4-pt Hermite Master Delay & SpiralFx, Glue Compressor with 70 Hz 2-pole SC HPF and `NY` parallel mix, Sidechain Pro engine (`SC`: 0.3 ms attack, Hold, 4 curves, BPM Sync, Ghost Kick, configurable low-band shelf, FX/Sampler/Tom depth), phase-coherent LR4+AP2 `MONO <120`, zero-notch 3-band DJ Isolator + `WASH` + `KILL SUB`, 2x ADAA pre-limiter clipper (`CLP`), latency-preserving `LIM` bypass with adjustable Ceiling & Input Trim, `BYP | LIM | MONO | DIM | PNC` header controls, and log dB / Limiter GR / `LUFS-S/M/I/dBTP` metering.

### DJ, MIDI & Live Performance Controls
- **11 Built-In Hardware MIDI Controller CC Presets**: open the Settings Gear (`[⚙]`) in the top bar for 1-click controller mappings (`Standard / Generic 16-Knob`, `Novation LaunchControl XL`, `Akai MidiMix`, `Live 303 + Master`, `Korg nanoKONTROL2`, `Akai APC40 MKII`, `Behringer BCR2000`, `Allen & Heath Xone:K2`, `Arturia BeatStep`, `Faderfox EC4 / PC12`, `MidiCam DJ`). Mappings persist in DAW state and update at 60 Hz even with the plugin window closed. Right-click any knob or vertical volume fader for 1-click MIDI Learn. See [`daw-templates/`](https://github.com/fabriziosalmi/oldschoolbox/blob/main/daw-templates/README.md) for Ableton Live (`UserConfiguration.txt`) and generic DAW CC maps.
- **MIDI Channel 16 Performance Control**: Notes `36..43` toggle Mute (ch `1..8`), `44..51` toggle Solo (ch `1..8`), `52..55` queue Scene `A..D`, `56` toggles Fill, `57` toggles Play/Stop.
- **12 Factory Presets & User Presets (`.osb`)**: open **`PRESET`** in the top bar for 7 Free Tekno / Teknival presets (`SP23 Tribe 170`, `Mental Tekno 175`, `Acidcore 180`, `Hardtek 185`, `Tribecore 190`, `Jungletek / Raggatek`, `Teknival Dub Wall`) plus 5 classic electronic presets (`Detroit Techno`, `Acid House`, `UK Garage`, `Industrial`, `Minimal`), and save/load full `.osb` snapshots.

[Cut here. The rest is in the README at the source.]
