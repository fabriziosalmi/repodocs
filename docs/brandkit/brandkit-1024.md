# brandkit

Yet another brand assets generator

- Source: https://github.com/fabriziosalmi/brandkit
- Site: https://fabriziosalmi.github.io/brandkit/
- Language: Python
- License: MIT
- Topics: assets-mobile, brand-assets, branding, brandkit, brandkit-manager, favicon, favicon-generator, generate-images, image-analysis, image-manipulation, image-processing

Generate a complete set of brand assets (logos, banners, icons) in multiple formats and sizes from a single master image.

BrandKit is a self-hosted web utility designed to streamline the production of brand assets. Upload a master image, configure formats and preprocessing parameters, and BrandKit resizes, pads, and exports target assets for web, social, mobile, and print applications. It runs on Flask, Pillow, OpenCV, and Alpine.js, and is containerized for local or production deployments.

> **Documentation:** <https://fabriziosalmi.github.io/brandkit/>
>
> [Getting started](https://fabriziosalmi.github.io/brandkit/guide/getting-started) ·
> [Configuration](https://fabriziosalmi.github.io/brandkit/reference/configuration) ·
> [HTTP endpoints](https://fabriziosalmi.github.io/brandkit/reference/http-api) ·
> [Deployment](https://fabriziosalmi.github.io/brandkit/guide/deployment) ·
> [Security](https://fabriziosalmi.github.io/brandkit/security) ·
> [Privacy](https://fabriziosalmi.github.io/brandkit/privacy)

## Table of Contents

- [Documentation](https://fabriziosalmi.github.io/brandkit/)
- Interface
- Key Features
- Technology Stack
- Quick Start
- Usage Guide
- Keyboard Shortcuts
- Performance Features
- Configuration
- File Structure
- Development
- Docker Details
- Security Features
- Deployment & Security
- Troubleshooting
- Contributing
- Changelog
- License

## Key Features

### Background Removal
* **Neural Network Segmentation:** Powered by the `rembg` library with specialized ONNX models for distinct input categories.
* **Method Selection:** Choose from Auto, Person/Portrait (`u2net_human_seg`), Object/Product (`u2net`), or Anime/Illustration modes.
* **Background Matte Controls:** Replace transparent regions with solid palette fills or preserve the alpha channel.
* **Alpha Edge Smoothing:** Morphological boundary smoothing to eliminate edge artifacts.

### Image Preprocessing Pipeline
* **Single Master Asset:** Supply one high-resolution source image (PNG, JPG, GIF, WEBP) to generate all required targets.
* **Tonal and Color Adjustments:** Grayscale, high-contrast B&W, inversion, hue shift (-180° to +180°), temperature (-100 to +100), saturation, and brightness controls.
* **Geometry and Denoising:** Automatic transparent padding cropping, bilateral noise reduction, and unsharp masking.
* **Branding Finishes:** Drop shadow synthesis with opacity/blur controls and configurable text watermarking.

### Format and Output Management
* **Catalog Coverage:** 45+ target format specifications covering web, mobile applications, social platforms, business stationery, and publishing.
* **Dominant Color Extraction:** K-means palette analysis to dynamically suggest background fills when expanding canvas aspect ratios.
* **Curated Presets:** Rapid batch selection for Social Media, Website Essentials, Mobile App, and Full Branding suites.
* **Multi-Format Export:** Simultaneous encoding to PNG, JPEG, WebP, and multi-resolution ICO favicons.
* **Archive Packaging:** Single-archive ZIP delivery with consistent naming patterns.

### Telemetry and User Experience
* **Linear / Vercel Minimalist UI:** Monochromatic high-contrast dark and light theme with automatic system preference detection and zero-FOUC persistence.
* **Live Ingestion Inspector:** Instant resolution detection, aspect ratio calculation (`16:9`, `1:1`, etc.), file weight metrics, and extracted HEX/RGB palette chip.
* **Clipboard Ingestion:** Paste screenshots or copied images directly from the clipboard via `⌘+V` / `Ctrl+V`.
* **Keyboard Navigation:** Native shortcuts (`⌘+Enter`, `Space`, `Esc`, `T`) for accelerated workflows.

[Cut here. The rest is in the README at the source.]
