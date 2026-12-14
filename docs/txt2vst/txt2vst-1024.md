# txt2vst

Generate VST3/AU instruments from natural language

- Source: https://github.com/fabriziosalmi/txt2vst
- Site: https://www.txt2vst.com/
- Language: Python
- License: MIT
- Topics: ai, audio, audio-plugins, dsp, generator, music, vst, vst3

### Text to VST in One Command

*Generate VST3/AU instruments from natural language. 2.7B+ unique combinations.*

[**Website**](https://txt2vst.com) · [**HuggingFace Space**](https://huggingface.co/spaces/fabriziosalmi/txt2vst) · [**Dataset**](https://huggingface.co/datasets/fabriziosalmi/txt2vst)

## Quick Start

### Option A: Web (no install)

**[huggingface.co/spaces/fabriziosalmi/txt2vst](https://huggingface.co/spaces/fabriziosalmi/txt2vst)** — describe your plugin, download the project ZIP, build.

### Option B: CLI

```bash
# Natural language → spec → build
python3 prompt2spec.py "drum machine with kick snare hats and acid bass, neon theme, punchy mastering" my_plugin.spec.json
python3 forge.py my_plugin.spec.json output/MyPlugin
cd output/MyPlugin && cmake -B build && cmake --build build
# → MyPlugin.vst3 installed to ~/Library/Audio/Plug-Ins/VST3/
```

### Option C: One-click (from downloaded ZIP)

```bash
chmod +x build.sh && ./build.sh
# → Clones engine, generates source, builds, installs. Done.
```

## Architecture

```mermaid
flowchart LR
    A["'acid drum machine'"] --> B["prompt2spec<br/>NLP → JSON"]
    B --> C["forge.py<br/>JSON → C++"]
    C --> D["VST3 / AU<br/>plugin"]

    C --> R["Archetype Router"]

    R --> P["PERCUSSIVE (6)"]
    R --> T["PITCHED (10)"]

    P --> P1["kick — pitch sweep + sub"]
    P --> P2["snare — body + noise"]
    P --> P3["hats — ring mod metallic"]
    P --> P4["tom — pitched body"]
    P --> P5["perc — FM synthesis"]
    P --> P6["clap — multi-burst noise"]

    T --> T1["bass_acid — ladder filter"]
    T --> T2["lead — SVF + PWM"]
    T --> T3["pad — detuned saws"]
    T --> T4["pluck — Karplus-Strong"]
    T --> T5["organ — additive drawbar"]
    T --> T6["fm_synth — 2-op FM"]
    T --> T7["noise — filtered noise"]
    T --> T8["string — ensemble detune"]
    T --> T9["brass — resonant saw"]
    T --> T10["sub_bass — sine + harmonics"]
```

## 16 Voice Archetypes

| Archetype | Engine | Guardrails |
|-----------|--------|------------|
| **Kick** | Dual envelope + pitch sweep + sub + HP click + drive | Peak < 1.3, anti-click ramp |
| **Snare** | Body tone + bandpass noise + snap transient | BP filter clamp ±2.0 |
| **Hats** | 6-osc ring modulation + noise blend | HP filtered, no mud |
| **Tom** | Pitched sine + exponential pitch sweep | — |
| **Perc** | FM carrier/modulator + index envelope | Carrier freq clamped |
| **Clap** | 4 micro-bursts + diffuse tail + bandpass | Output clamp ±1.5 |
| **Bass Acid** | PolyBLEP + 4-pole diode ladder + DC blocker | Cutoff < sr×0.45, reso < 0.98 |
| **Lead** | PolyBLEP pulse/PWM + SVF + portamento | SVF f-coeff < 0.9, tanh output |
| **Pad** | Detuned saws + sub + LP filter + ADSR | Cutoff clamped, steep decay |
| **Pluck** | Karplus-Strong physical model + damping | Feedback < 0.990 |
| **Organ** | Additive drawbar + rotary | Harmonic clamp |
| **FM Synth** | 2-operator FM + feedback | Index clamped |
| **Noise** | Filtered noise + color | Resonance limit |
| **String** | Ensemble detune + LP | Detuned saw clamp |
| **Brass** | Resonant saw + transient | Attack clamp |
| **Sub Bass** | Sine + harmonics + drive | Sub level limit |

## 8 FX Processors

| FX | Engine |
|----|--------|
| **Delay** | Ping-pong, tempo-sync |
| **Reverb** | Schroeder reverb + damping |
| **Chorus** | Stereo LFO modulation |
| **Compressor** | RMS detector + gain reduction |
| **Distortion** | Waveshaper + tone control |
| **Phaser** | All-pass cascade + LFO |
| **EQ** | 3-band parametric |
| **Gate** | Noise gate + expander |

## 7 Mastering Presets

Selectable per-plugin mastering chain on the output bus:

[Cut here. The rest is in the README at the source.]
