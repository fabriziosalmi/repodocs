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
- **Background processing**: A

[Cut here. The rest is in the README at the source.]
