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

[Cut here. The rest is in the README at the source.]
