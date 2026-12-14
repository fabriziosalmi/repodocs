# midicam

Low-latency macOS webcam-to-CoreMIDI air-hand and ArUco paper controller, native for OldSchoolBox MKII and any MIDI synth or DAW.

- Source: https://github.com/fabriziosalmi/midicam
- Site: https://fabriziosalmi.github.io/midicam/
- Language: Python
- License: MIT

Standalone macOS webcam-to-CoreMIDI controller designed natively for **OldSchoolBox MKII** and compatible with any CoreMIDI-capable synthesizer or DAW (Ableton Live, Logic Pro, Reaper, VCV Rack). MidiCam translates both **air-hand gestures** (via MediaPipe HandLandmarker) and **printed A4 paper drum/FX pads** (via OpenCV ArUco perspective warping) into low-latency virtual CoreMIDI messages without adding computer-vision dependencies to your audio engine.

## Highlights

- **Native macOS CoreMIDI & AVFoundation:** Creates a virtual CoreMIDI port (`OldSchoolBox Webcam` by default) with zero IAC Driver setup, uses `AVFoundation` with `CAP_PROP_BUFFERSIZE=1`, and auto-prefers an external webcam (`index 1`) before falling back to the built-in FaceTime camera (`index 0`).
- **Native OldSchoolBox MKII Integration:** Matches OldSchoolBox's `MidiControllerPresets::MidiCamDj` CC map, Channel 16 arrangement notes, and Gridlock quantized 8-channel mute bitmask (`Ch 16 CC 110/111/112`) out of the box.
- **Zero-Cost Lazy MediaPipe Loading:** Starting in `paper1` mode never initializes MediaPipe/LiteRT/XNNPACK until you switch to a hand-tracking preset (`1`-`6`, `L`).
- **Low-Contrast ArUco Paper Pad:** Tracks a printable A4 sheet (`210 x 297 mm`, 4 `DICT_4X4_50` corner markers) using CLAHE contrast enhancement with raw-grayscale fallback, sub-pixel corner refinement, Gaussian 3x3 denoising, and 6-frame marker re-detection cadence once locked.
- **Hexagonal Architecture:** Pure Python domain engines under `src/midicam/domain/` have zero OpenCV, MediaPipe, or CoreMIDI imports and are verified by headless unit and contract tests.

## Architecture

### Signal Flow & Hexagonal Boundaries

```mermaid
flowchart LR
    CAM["AVFoundation Webcam (macOS)"] --> APP["app.py (Event Loop & ControlDock)"]
    APP -->|Preset 7: paper1| ARUCO["ArucoPaperAdapter (CLAHE + Homography)"]
    APP -->|Presets 1-6, L| MP["MediaPipeHandAdapter (Lazy Loaded)"]

    subgraph DOMAIN["Pure Domain (zero OpenCV / MediaPipe / CoreMIDI)"]
        ARUCO --> PR["PaperMidiRouter"]
        MP --> DJ["DjControllerEngine"]
        PR --> PORT["MidiOutputPort Protocol"]
        DJ --> PORT
    end

    PORT --> MIDI["CoreMidiAdapter (EMA + Deadband)"]
    MIDI --> VPORT["Virtual CoreMIDI: OldSchoolBox Webcam"]
    VPORT --> OSB["OldSchoolBox MKII (Auto-Connect)"]
    VPORT --> DAW["Any macOS DAW / Synth"]
```

### MIDI Routing Map

```mermaid
flowchart LR
    MC["MidiCam Virtual CoreMIDI Port"] --> CH1["Ch 1: CC 14-49 (Kick, Dual 303, Master FX) + Bass 1 Note 36"]
    MC --> CH2["Ch 2: Acid / Bass 2 Note 48"]
    MC --> CH10["Ch 10: Drum Triggers (36, 38, 42, 45, 48, 50)"]
    MC --> CH16A["Ch 16 Notes: Mute 36-43, Solo 44-51, Scenes 52-55, Fill 56, Play 57"]
    MC --> CH16B["Ch 16 CC: Gridlock Mask 110/111 + Quantize Division 112"]
```

[Cut here. The rest is in the README at the source.]
