# open-video-watermark

A video watermarking web application

- Source: https://github.com/fabriziosalmi/open-video-watermark
- Site: https://fabriziosalmi.github.io/open-video-watermark/
- Language: Python
- License: MIT
- Topics: media, python, video, video-processing, video-watermark, watermark, watermarking

A Flask web application that embeds invisible watermarks into video files using frequency-domain DCT (Discrete Cosine Transform) techniques. Includes a web UI, a REST API, and real-time processing progress via WebSocket.

## Features

- **Invisible watermarking**: DCT-based frequency-domain embedding; watermarks are not visually apparent
- **Watermark extraction**: Extract previously embedded watermarks via the `/extract` API endpoint
- **Web interface**: Single-page application with drag-and-drop upload and a file manager
- **Real-time progress**: Frame-by-frame processing updates pushed over WebSocket (Socket.IO)
- **Background processing**: A queue-backed worker thread handles encoding without blocking the UI
- **File management**: List, download, and delete processed files from the web UI or API
- **Input validation**: Magic-number MIME checks, extension allow-listing, and OpenCV validation
- **Rate limiting**: Per-endpoint request limits enforced in `security.py`
- **Security headers**: CSP, HSTS, X-Frame-Options, and Referrer-Policy applied via middleware
- **Audio kept**: every audio track of the input is copied to the processed video
- **Docker support**: `Dockerfile` and `docker-compose.yml` provided; Nginx reverse-proxy config included

## Quick Start

### Docker (recommended)

```bash
git clone https://github.com/fabriziosalmi/open-video-watermark.git
cd open-video-watermark
make setup   # copies .env.example to .env and creates required directories
```

Edit `.env` to set at least `SECRET_KEY`, then start the application:

```bash
make run         # development mode (port 8000)
make production  # production mode with Nginx (port 80)
```

Access the UI at `http://localhost:8000` (development) or `http://localhost` (production).

### Manual installation

**System dependencies (Ubuntu/Debian):**

```bash
sudo apt update
sudo apt install python3-dev python3-pip libgl1 libglib2.0-0 libmagic1
```

**Application setup:**

```bash
git clone https://github.com/fabriziosalmi/open-video-watermark.git
cd open-video-watermark
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env       # then edit .env
python app.py
```

The server starts on `http://localhost:8000`.

## Usage

### Web interface

1. Open `http://localhost:8000` in a browser.
2. On the **Embed Watermark** tab, drag and drop or select one or more video files.
3. Enter watermark text (up to 50 characters) and choose a strength value (0.05–0.3).
4. Click **Process Videos** and watch the per-file progress bars update in real time.
5. Switch to the **Manage Files** tab to download or delete processed files.

### Watermark strength

| Range | Effect |
|-------|--------|
| 0.05–0.1 | Low — minimal perceptual impact, often lost when the video is re-encoded |
| 0.15–0.2 | Medium — balanced (default: 0.15) |
| 0.25–0.3 | High — more detectable visually, more robust to re-encoding |

No strength guarantees that the text can be read back: it depends on the video and on how it is re-encoded. Extract the watermark from the processed file to check it.

### Supported formats

MP4, AVI, MOV, MKV, WMV, FLV, WebM

## Configuration

Copy `.env.example` to `.env` and adjust as needed. All values are optional except `SECRET_KEY` in production.

[Cut here. The rest is in the README at the source.]
