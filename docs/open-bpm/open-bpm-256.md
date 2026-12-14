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

[Cut here. The rest is in the README at the source.]
