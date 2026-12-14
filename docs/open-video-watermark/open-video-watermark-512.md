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

[Cut here. The rest is in the README at the source.]
