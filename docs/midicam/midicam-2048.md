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

### Module Layout

```text
midicam (console script) / midicam.py (dev shim)
  -> src/midicam/app.py (composition root, CLI, signal & window lifecycle)
       |-- domain/ (pure Python, zero OpenCV / MediaPipe / CoreMIDI imports)
       |     |-- models.py       MIDI constants, HandFeatures, PaperPad, PaperConfig, A4 v3 geometry
       |     |-- ports.py        MidiOutputPort Protocol
       |     |-- dj_engine.py    Air-hand preset state machine (Spring-Back, Freeze, Deadzone, Gridlock)
       |     `-- paper_engine.py Paper pad hit / momentary / Chaos X-Y MIDI router
       |-- adapters/ (macOS hardware & I/O boundaries)
       |     |-- midi_coremidi.py    Virtual CoreMIDI output with EMA smoothing & change-only deadband
       |     |-- camera_avf.py       AVFoundation capture & macOS system_profiler camera discovery
       |     |-- vision_mediapipe.py Lazy-loaded MediaPipe HandLandmarker & atomic model cache
       |     |-- vision_aruco.py     ArUco 4x4 tracker with CLAHE boost, subpix refine, 6-frame cadence
       |     `-- ui_opencv.py        HUD & interactive ControlDock (mouse faders + clickable pills)
       `-- assets/
             `-- oldschoolbox-paper-pad-a4.svg (bundled printable A4 controller sheet)
```

## Requirements & Setup

- macOS (Apple Silicon or Intel), Python 3.12+, [`uv`](https://docs.astral.sh/uv/)
- Runtime dependencies: `mediapipe`, `opencv-python`, `python-rtmidi`

```bash
git clone https://github.com/fabriziosalmi/midicam.git
cd midicam
uv sync
```

Verify your macOS environment, CoreMIDI virtual port, cameras, and bundled assets:

```bash
uv run midicam --doctor
```

On first camera open, macOS will request Camera permission for your terminal app (`System Settings -> Privacy & Security -> Camera`).

## Quick Start

### With OldSchoolBox MKII (Native, Zero-Config)

1. Start MidiCam (defaults to `--preset paper1`, `--camera auto`, and `--port "OldSchoolBox Webcam"`):

   ```bash
   uv run midicam
   ```

2. Open OldSchoolBox Standalone.
3. OldSchoolBox automatically connects to `OldSchoolBox Webcam` when `Auto-Connect New MIDI Inputs` is enabled and loads the **`MidiCam DJ (Webcam Air Controller)`** CC preset if no CC mappings are active. You can verify active inputs and mapped CCs under `Settings Gear -> MIDI & HARDWARE`.

### With Any macOS DAW or Synth

1. Launch MidiCam in MIDI Learn mode (or any hand/paper preset) with a custom virtual port name if desired:

   ```bash
   uv run midicam --preset learn --port "MidiCam Virtual"
   ```

2. Enable `MidiCam Virtual` (or `OldSchoolBox Webcam`) as a MIDI Track/Remote input in Ableton Live, Logic Pro, Reaper, or VCV Rack.
3. Use keys `1`-`7` or `L` to switch presets live.

### Printable A4 Paper Pad

Export the bundled A4 ArUco sheet to your current directory (or any destination path) and print at **100% scale (A4 Portrait)**:

```bash
uv run midicam --export-pad
# or directly open paper/oldschoolbox-paper-pad-a4.svg from the repository
```

Keep all 4 corner ArUco markers (`IDs 0..3`) visible to the camera.

## CLI Reference

```bash
uv run midicam [OPTIONS]
```

| Flag | Default | Description |
|---|---|---|
| `--preset` | `paper1` | Starting preset: `paper1`, `buildup`, `acid303`, `tekno`, `arrange`, `gridlock`, `kick303`, `learn` |
| `--camera` | `auto` | Camera index (`0`, `1`, ...) or `auto` (tries external camera `1` first, then `0`) |
| `--port` | `OldSchoolBox Webcam` | Virtual CoreMIDI output port name |
| `--smooth` | `0.25` | EMA smoothing factor (`0.05`..`1.0`) |
| `--width` / `--height` | `960` / `540` | Capture resolution in pixels |
| `--flip-hands` | `False` | Swap Left/Right hand assignments in hand-tracking modes |
| `--model` | `~/Library/Caches/midicam/hand_landmarker.task` (or repo `models/`) | Path to MediaPipe HandLandmarker model (auto-downloaded atomically on first hand preset) |
| `--export-pad [DEST]` | `./oldschoolbox-paper-pad-a4.svg` | Copy the bundled A4 ArUco Paper Pad SVG to `DEST` and exit |
| `--list-cameras` | `False` | List detected macOS cameras via `system_profiler` and exit |
| `--list-midi` | `False` | List available CoreMIDI input/output ports and exit |
| `--list-presets` | `False` | List all presets and exit |
| `--doctor` | `False` | Run macOS environment, CoreMIDI, camera, and asset diagnostics and exit |
| `--self-test` | `False` | Run headless verification (MediaPipe, CoreMIDI, all 8 presets, low-contrast ArUco) and exit |
| `--version` | `False` | Print version and exit |

## Presets (Switch Live with Keys `1`-`7`, `L`)

### `1` - `buildup` (BUILD-UP & DROP)
- **Right Hand (Spring-Back):** Y controls a combined Wash-Out macro (`CC 42` DJ Filter 64..127 HP + `CC 45` Reverb Mix + `CC 43` Delay Mix), X controls `CC 44` Delay Feedback, tight pinch triggers momentary `CC 48` Dub Throw. Closing the fist or leaving the frame triggers instant Snap-Back (`DJ Filter -> 64`, `Reverb/Delay/Dub Throw -> 0`).

[Cut here. The rest is in the README at the source.]
