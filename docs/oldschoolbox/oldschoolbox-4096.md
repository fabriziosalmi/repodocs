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
- **Unified Export (`EXPORT>`)**: left-drag `EXPORT>` directly into Ableton, FL Studio, or Bitwig for a seamless 4-bar 24-bit WAV loop, or click `EXPORT>` for WAV Loop, multi-channel Drums + 303 Acid MIDI clip, or all individual 24-bit stereo bus stems.
- **160 BPM Default + Kick Solo**: starts at 160 BPM with Kick soloed for instant live soundcheck.
- **Snap-Back / Panic Reload (`REVERT` / `V` / `Alt+Scene`)**: `Shift+Click` on `A/B/C/D` saves both sequencer state and all synth/FX knob values; `REVERT` snaps everything back on the next quantized boundary.
- **Quantized Scene & Mute (`QNT: 1B / 1/4 / OFF`)**: queued Mute and Scene buttons flash and snap sample-accurately on the next beat or bar (`Shift+Click` on `M` for instant mute).
- **Spring-Back Tweaking (`Alt+Drag`)**: drag any knob while holding `Alt` and it snaps back to its starting value on release.
- **Surgical Knob Ergonomics**: `Shift+Drag` for fine precision, double-click for musical sweet-spot reset, mouse wheel for instant micro-adjust, and **1-Click MIDI Learn** (`Right-Click` any knob to bind a hardware CC; `Shift+Right-Click` to clear).
- **Swipe-to-Paint Sequencer & True Polyrhythms (`1..64` steps)**: left-click toggles steps and dragging across the `SEQ` velocity lane paints velocity (1-127); right-click or `Alt+Click` on a `SEQ` velocity column toggles per-step `1S FX` Step-Lock; wheel or `Shift`/`Alt+Click` on `LEN` sets exact odd step lengths (e.g. `11S`, `13S`, `15S`).
- **Acid Scale Lock (`PHR23` / `DMIN` / `HYP2` / `DIM`)**: constrains `RND` and `ACID` bass randomizers to underground scales.
- **Full-QWERTY Live Control**: `1`-`8` quantized Mute, `Space` Play/Stop, `F` Fill, `Q`/`W`/`E`/`R` Scenes A-D, `C` Chaos ON/OFF, `K` Kill Sub, `V` Revert, `Cmd+Z` / `Shift+Cmd+Z` Undo/Redo.

### MKII Hardware UI Craft (60 FPS)
- **Studio Minimal Top Bar**: uncluttered 7-control header (`OLDSCHOOLBOX` + version, `PRESET`, `[↺ ↻]`, centered `48.0 kHz` / hover Hint Bar, unified `EXPORT>`, auto-collapsing `AUTO`, Settings Gear `[⚙]`, `?`).
- **18 Hardware Themes + Custom JSON Skins (`.osbtheme`)**: `OBSIDIAN`, `TR-909`, `ACID 303`, `CRT-98`, `SPIRAL`, `PIANO LED`, `PORCELAIN`, `GAMEBOY`, `MIAMI 84`, `AMBER 82`, `TOXIC BIO`, `SAKURA`, `GOLD MK2`, `TEKNIVAL 23`, `ELECTRIBE EMX`, `MACKIE 1202`, `ACID PHOSPHOR`, and `RUST BUNKER`, plus import/export of custom `.osbtheme` JSON themes (`~/Documents/OldSchoolBox/Themes/`) and per-instance DAW/preset XML theme persistence.
- **3 Independent Knob Styles (via Settings Gear `[⚙]`)**: switchable independently of the active theme: `CLASSIC (NOTCH)` (studio knurled), `METALLIC (DOT)` (CNC brushed aluminum with recessed glowing dot), and `VINTAGE (FLUTED)` (6-lobed scalloped skirted knob with brushed silver cap).
- **5 Beat-Synced Visual FX Modes (OFF by default, Photosensitivity Gate)**: 100% UI-thread reactive lighting with zero audio-thread overhead (`0. OFF`, `1. SUBTLE`, `2. RAVE`, `3. STROBE`, `4. NEGATIVE KICK [CTRL]`). Enabling any mode above `OFF` for the first time presents a mandatory photosensitivity & visual comfort confirmation dialog with an explicit consent checkbox.
- **4-Slot Quick Jam Presets (`1 | 2 | 3 | 4` per channel)**: 1-click groove switching per instrument directly on each strip (`Shift+Click` saves custom groove, `Alt+Click` generates a variation).
- **Master Output Fader (`OUT`) + 1176/SSL GR Meter**: dedicated vertical Master fader next to the L/R peak-hold meters, plus Ghost Dots, Live Modulation Rings, and Engineering Units HUD (`55.0 Hz (A1)`, `185 ms`, `+9.0 dB [MACKIE SAT]`).

## Voices

### Kick (KickVoice)

- Dual-stage pitch envelope (fast 5 ms snap + slow 60 ms body)
- Sub-oscillator at half frequency, mixed at 30%
- 2x oversampled body oscillator via `fastSin` (parabolic approximation)
- HP-filtered click transient at 3 kHz
- Asymmetric tanh drive with even-harmonic bias
- Level-dependent pitch (808 "sigh"): the body starts 8% sharp at full level and relaxes to the set tune as it decays
- Output LP filter at 12 kHz (bandwidth limiting)

### Snare (SnareVoice)

- Pitched body oscillator with attack-time pitch sweep
- Band-passed noise: HP at 2 kHz, LP at 10 kHz
- Body and noise mixed, then passed through `fastTanh` saturation
- Output LP filter at 14 kHz

### Hats (HatsVoice)

- Six square-wave oscillators at inharmonic frequency ratios derived from the TR-808:
  `1.0, 1.4471, 1.6818, 1.9265, 2.5028, 3.7594`
- Dual envelopes: fast ring (2 ms) for transient, slow body for sustain
- Band-passed noise layer: HP at 6 kHz, LP at 16 kHz
- Resonant HP filter at 4 kHz on the mixed signal

### Tom (TomVoice)

- Dual-stage pitch sweep: fast component (15 ms) + slow component (60 ms), blended 60/40
- LP-filtered body at 8 kHz for warm analog tone
- HP-filtered click transient at 1.5 kHz
- Exponential body envelope with precomputed coefficient
- `fastTanh` output saturation at 1.2x drive

### Perc1 (Perc1Voice) -- Metallic Percussion

- Two inharmonic sine oscillators with configurable detune ratio
- Ring modulation between the two oscillators (metallic sideband generation)
- Pitch sweep at attack (8 ms decay constant)
- Band-pass filter: HP at 800 Hz, LP at 12 kHz
- Configurable `fastTanh` drive with makeup gain

### Perc2 (Perc2Voice) -- Noise Percussion

- Dual-stage pitch sweep: fast 8 ms + slow 40 ms
- Band-passed noise: HP at 1 kHz, LP at 8 kHz
- Separate noise envelope (decays faster than the tonal component)
- LP-filtered tonal body at 10 kHz
- `fastTanh` output saturation

### BASS -- Round Offbeat 303

- Saw oscillator with sub-oscillator at 25% mix
- 4x oversampled ZDF 18 dB/oct diode ladder filter with 96-tap FIR decimator
- 4x oversampled Devil Fish Filter-FM and sample-rate-invariant 18 Hz DC blocker
- Filter envelope modulation with configurable depth and decay
- Sidechain ducking from kick below about 120 Hz only (dynamic low shelf at 150 Hz; configurable amount and release), so the upper harmonics keep their level

### ACID -- Acid 303 Clone

Hardware-modeled 303 emulation with the following techniques:

- **HP resonance feedback**: 150 Hz high-pass in the filter feedback loop (nasal resonance character)
- **Oversampling to 176-192 kHz** (4x up to 48 kHz, 2x at 88.2 / 96 kHz, 1x from 176.4 kHz) with windowed-sinc FIR decimation on the oscillator and nonlinear ladder stage
- **Component tolerance**: per-stage gain mismatch of 0.5%, seeded per instance
- **Thermal drift**: slow LFO at 0.15 Hz modulating pitch by 2 cents
- **Self-oscillation tuning**: feedback gain calibrated for clean sine at high resonance
- **Accent side-effect**: an accented step shortens the filter decay, not just lifts the level
- **Accent sweep follows resonance**: the accent filter sweep decays with a time constant of 15 ms x (1 + 2 x reso), and stacked legato accents accumulate charge
- **Legato filter envelope**: a slid note keeps the running filter sweep instead of reopening it
- **Asymmetric slide**: only slid notes glide, faster ascending than descending; a plain note starts at its own pitch
- **Gate click transient**: 0.5 ms DC bump at note onset
- **VCA bleed**: 0.03% signal leakage when gate is closed
- **Pre-filter drive**: accent-modulated input saturation

## Sequencer

Each channel has an independent step sequencer with the following capabilities:

- **Pattern length**: 1 to 64 steps per channel (independent polyrhythms via `LEN` or `PAT LEN`)
- **Per-step velocity**: stored as uint8 (1-127), editable via drag in the `SEQ` / `SEQ PRO` velocity lane
- **Swing**: global parameter, implemented as PPQ-based delay on odd 16th notes
- **Page navigation**: patterns longer than 16 steps are viewed in pages of 16, with auto-follow during playback
- **Transport sync**: driven by `AudioPlayHead` PPQ position, fires voices on step boundaries

### 303 Per-Step Attributes (Bass Channels Only)

Each step on Bass1 and Bass2 carries four independent boolean flags, stored as uint64 bitmasks:

[Cut here. The rest is in the README at the source.]
