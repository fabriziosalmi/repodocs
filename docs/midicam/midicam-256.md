# midicam

Low-latency macOS webcam-to-CoreMIDI air-hand and ArUco paper controller, native for OldSchoolBox MKII and any MIDI synth or DAW.

- Source: https://github.com/fabriziosalmi/midicam
- Site: https://fabriziosalmi.github.io/midicam/
- Language: Python
- License: MIT

Standalone macOS webcam-to-CoreMIDI controller designed natively for **OldSchoolBox MKII** and compatible with any CoreMIDI-capable synthesizer or DAW (Ableton Live, Logic Pro, Reaper, VCV Rack). MidiCam translates both **air-hand gestures** (via MediaPipe HandLandmarker) and **printed A4 paper drum/FX pads** (via OpenCV ArUco perspective warping) into low-latency virtual CoreMIDI messages without adding computer-vision dependencies to your audio engine.

## Highlights

- **Native macOS CoreMIDI & AVFoundation:** Creates a virtual CoreMIDI port (`OldSchoolBox Webcam` by default) with zero IAC Driver setup, uses `AVFoundation` with `CAP_PROP_BUFFERSIZE=1`, and auto-prefers an

[Cut here. The rest is in the README at the source.]
