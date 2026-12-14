# mixi-cut

Open-source timecode vinyl signal generator for DVS lathe cutting (MIXI-CUT protocol)

- Source: https://github.com/fabriziosalmi/mixi-cut
- Site: https://fabriziosalmi.github.io/mixi-cut/
- Language: Python
- License: MIT
- Topics: audio, dj, dvs, timecode, vinyl

**Open-source DVS timecode protocol --- generate, decode, cut.**

MIXI-CUT generates stereo timecode WAV files designed to be **cut onto vinyl with a lathe**. The signal uses **3 kHz stereo quadrature** (L = sin, R = cos) with absolute position encoding (Barker-13 sync + CRC-16 + Reed-Solomon). Reference decoders in **Python, C, Rust, and JavaScript**.

> *"The best timecode is the one you can cut yourself."* --- ~8 EUR per vinyl vs ~40 EUR commercial.

**[Documentation](https://fabriziosalmi.github.io/mixi-cut/)** | **[Protocol Spec](https://github.com/fabriziosalmi/mixi-cut/blob/main/PROTOCOL.md)** | **[Changelog](https://github.com/fabriziosalmi/mixi-cut/blob/main/CHANGELOG.md)**

## Quick Start

```bash
# Install
pip install mixi-cut

# Generate a 15-minute DJ timecode
mixi-cut generate --preset dj-12inch --output side_a.wav

# Verify before cutting
mixi-cut verify side_a.wav --strict

# Decode (reference decoder)
mixi-cut decode side_a.wav
```

## Comparison

| Feature | Serato CV02.5 | Traktor MK2 | **MIXI-CUT v0.3** |
|---------|---------------|-------------|---------------------|
| Carrier | 1.0 kHz | 2.5 kHz | **3.0 kHz** |
| Encoding | Mono | Mono | **Stereo quadrature** |
| Scratch resolution | ~1.0 ms | ~0.4 ms | **~0.33 ms** |
| Error correction | Unknown | Unknown | **CRC-16 + RS(4)** |
| Sync word | Unknown | Unknown | **Barker-13** |
| Velocity channel | No | No | **500 Hz AM** |
| Speed range | Unknown | Unknown | **0.02x -- 3.0x** |
| Brake settle | Unknown | Unknown | **<100 ms** |
| Noise tolerance | Unknown | Unknown | **SNR = -24 dB** |
| Min ADC bits | 16-bit | 16-bit | **4-bit** |
| Decoder languages | 1 (proprietary) | 1 (proprietary) | **4 (open source)** |
| Vinyl cost | ~40 EUR | ~35 EUR | **~8 EUR** |
| License | Proprietary | Proprietary | **MIT** |

## Features

- **Generate** timecode WAVs with presets for 7", 10", 12" vinyl at 33-1/3 or 45 RPM
- **Verify** WAV files before cutting (carrier, quadrature, position encoding)
- **Decode** with reference decoders in Python, C, Rust, JavaScript
- **Benchmark** with 14-category stress test suite (1000 Monte Carlo simulations)
- **Barker-13 sync** word at the head of every position frame. The decoders here do not acquire frames from audio yet: the position they give is a running counter ([details](https://github.com/fabriziosalmi/mixi-cut/blob/main/docs/DECODER_GUIDE.md#position-decoding))
- **CRC-16 fast-reject** for O(1) corrupted frame detection
- **Dual-PLL decoder** with adaptive bandwidth handoff (narrow 8% + wide 20%)
- **3-regime brake** with exponential traction for <100 ms vinyl brake settle
- **Multi-rate encoding** with 2x density on inner groove
- **Velocity subcarrier** at 500 Hz for instant speed readout
- **RIAA pre-emphasis** for PHONO input compatibility
- **Loop mode** for phase-continuous locked-groove cutting

## Installation

```bash
git clone https://github.com/fabriziosalmi/mixi-cut.git
cd mixi-cut
pip install -e ".[all]"
```

## CLI

```bash
# Generate
mixi-cut generate --preset dj-12inch        # 15-min DJ vinyl
mixi-cut generate --preset test-cut          # 60s test for iteration
mixi-cut generate --preset dj-7inch          # 4-min 7" single
mixi-cut generate --preset phono             # with RIAA pre-emphasis
mixi-cut generate --preset locked-groove     # single revolution
mixi-cut generate --duration 480 --output custom.wav

# Verify
mixi-cut verify side_a.wav --strict

# Benchmark
mixi-cut bench                               # full 14-category suite
mixi-cut bench --category tonearm            # specific category

# Decode
mixi-cut decode side_a.wav

# Protocol info
mixi-cut info
```

Legacy generate.py is still supported

[Cut here. The rest is in the README at the source.]
