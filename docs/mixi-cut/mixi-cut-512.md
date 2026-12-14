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

[Cut here. The rest is in the README at the source.]
