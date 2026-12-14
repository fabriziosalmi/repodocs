# logos

Dynamic SVG asset generation service built in Go

- Source: https://github.com/fabriziosalmi/logos
- Site: https://fabriziosalmi.github.io/logos/
- Language: Go
- License: MIT
- Topics: api, golang, image-generation, self-hosted, svg

# Logos API

High-performance dynamic SVG asset generation service built in Go. Single binary, embedded dashboard, zero runtime external dependencies (airgapped ready).

## Quick Start

```bash
# Server
make run

# CLI
./logos render --color=neon --animation=vortex --texture=glitch --shape=lucide:rocket > logo.svg

# Docker
docker compose up -d
```

Dashboard at `http://localhost:3000`.

## Airgapped / Offline

- The dashboard is served from the Go binary (embedded files) and uses only local CSS/JS.
- No CDN, no Google Fonts, no remote assets required at runtime.
- Configuration: the server loads `config.yaml` if present, otherwise falls back to `config.sample.yaml`, then to the built-in defaults.

## API

### V4 Cinematic

```
GET /api/v4/render/{format}/{scene}/{color1}/{animation}.svg
GET /api/v4/render/{format}/{scene}/{color1}/{color2}/{animation}.svg
```

[Cut here. The rest is in the README at the source.]
