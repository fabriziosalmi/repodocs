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

#### Query Parameters

| Param | Type | Description |
|---|---|---|
| `shape` | string | Built-in (`shield`, `hexagon`...) or icon pack (`lucide:rocket`, `hero:fire`) |
| `theme` | string | 51 themes: `dark`, `dracula`, `catppuccin`, `tokyo-night`, `vercel`, `stripe`... |
| `texture` | string | 20 filters: `grain`, `glass`, `glitch`, `watercolor`, `halftone`, `vhs`... |
| `variant` | string | 50 variants: `outline`, `badge`, `glow`, `neon-outline`, `disco`, `wireframe-3d`... |
| `title` | string | Title text overlay |
| `subtitle` | string | Subtitle text overlay |
| `stroke` | float | Stroke width (0-10) |
| `padding` | float | ViewBox padding (0-20) |
| `alpha` | float | Opacity (0.0-1.0) |
| `badge` | int | Notification dot (1-999) |
| `speed` | float | Animation speed multiplier (0.1-10) |
| `direction` | string | `reverse`, `alternate`, `alternate-reverse` |
| `hover` | bool | Inject `:hover` brightness |
| `decorative` | bool | `aria-hidden="true"` |

#### Examples

```
/api/v4/render/favicon/pure/blue/vortex.svg
/api/v4/render/og-card/spotlight/amber/cyan/pulse.svg?theme=dracula&title=MyApp
/api/v4/render/hero/stars/neon/laser/spin.svg?texture=glitch&variant=neon-outline
/api/v4/render/twitter-card/aurora-bg/rose-400/breathe.svg?shape=lucide:heart&variant=glow
/api/v4/render/instagram-post/isometric/emerald-500/zen.svg?shape=hero:shield-check&theme=supabase
```

### Generative Endpoint

```
GET /api/v4/gen/render?prompt=cyberpunk+hacker+glowing&format=avatar
GET /api/v4/gen/resolve?prompt=...  (JSON debug)
```

Text prompt resolves to parameters via semantic keyword matching + generates a unique procedural geometry (hash-seeded math on 256x256 grid, infinite upscale via viewBox).

### Icon Packs

```
GET /api/v4/icons?pack=lucide&q=rocket  (search/list)
```

2018 embedded icons: **Lucide** (1694, ISC license) + **Heroicons** (324, MIT license). Use via `?shape=lucide:rocket` or `?shape=hero:fire`.

### App Shortcuts

```
GET /app/{name}/{format}.svg
```

Register in `config.yaml` (or copy `config.sample.yaml` to `config.yaml` and edit):

```yaml
apps:
  my-app:
    color: cyan
    animation: zen
    shape: atom
    title: My App
    texture: glass
```

### Other Endpoints

| Endpoint | Description |
|---|---|
| `GET /healthz` | Health check |
| `GET /cache/stats` | Cache tier stats (admin-only) |
| `POST /cache/purge` | Clear all cache tiers (admin-only) |

Admin endpoints require `X-Admin-Key` and are disabled when `server.admin_key` is empty.

## Shapes (2047)

**29 built-in**: atom, shield, hexagon, diamond, bolt, cube, wave, gear, eye, leaf, star, circle, triangle, square, pentagon, octagon, cross, heart, cloud, flame, droplet, moon, sun, arrow, lock, infinity, crown, pill, target

Note: I use the built-in `atom` icon as the default mark across my projects.

**2018 icon packs**: `lucide:{name}` (1694 icons) + `hero:{name}` (324 icons) — browse in dashboard

[Cut here. The rest is in the README at the source.]
