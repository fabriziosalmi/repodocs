# open-bpm

High-accuracy BPM detection

- Source: https://github.com/fabriziosalmi/open-bpm
- Site: https://fabriziosalmi.github.io/open-bpm/
- Language: Rust
- License: MIT
- Topics: algorithms, audio, audio-processing, bpm, cli, dsp, music, rust, tempo

High-accuracy BPM detection. Pure Rust. MIT license.

## Why

Every existing open-source BPM detector picks **one** tempo estimation method and hopes it works. open-bpm runs **six independent estimators** in parallel, fuses their results with metrical-aware clustering, then applies a **learned judge router** that corrects octave errors using a logistic regression trained on 1951 annotated tracks across three datasets.

### Two-Stage Architecture

**Stage 1 -- Signal Processing (pure, no learned parameters):**

| Estimator | What it measures | Why it helps |
|-----------|-----------------|--------------|
| IOI Histogram | Direct inter-onset interval measurement | Sub-BPM resolution from timing pairs |
| Comb Filter Bank | Resonance at beat periods | Robust when onsets are missing/noisy |
| Autocorrelation | Periodicity of onset envelope | Strong on steady rhythms |
| Low-Band AC | Kick-only autocorrelation (< 200 Hz) | Immune to triplet hi-hat confusion |
| Spectral Energy | FFT of RMS envelope | Independent from onset detection |
| Hopf Oscillator | Nonlinear resonator bank | Robust to missing beats and syncopation |

**Stage 2 -- Judge Router (learned, 32 features, 4 classes):**

A multinomial logistic regression decides whether to keep, halve, double, or triple the Stage 1 BPM. Trained on GiantSteps (EDM), Ballroom (dance), and GTZAN (10 genres). Only fires when confident (P > 0.65), otherwise preserves Stage 1. All weights are compile-time Rust constants -- zero external files, zero runtime dependencies.

## Accuracy

Evaluated on 2361 tracks across three standard MIR benchmarks:

[Cut here. The rest is in the README at the source.]
