# github-social-preview-generator

Deterministic, offline social preview images for GitHub repositories. Zero dependencies, no secrets, no network at render time.

- Source: https://github.com/fabriziosalmi/github-social-preview-generator
- Site: https://fabriziosalmi.github.io/github-social-preview-generator/
- Language: Python
- License: MIT
- Topics: automation, branding, developer-tools, github, image-generation, opengraph, social-preview, svg

**Enterprise-looking social previews for every repository you own — generated
offline, byte-for-byte reproducible, and tracked without handing any CI job a
credential.**

GitHub renders a generic card for a repository with no social preview: your
avatar, the name, the description, on grey. This generates a real one instead —
procedurally, from a manifest — and keeps a public, addressable copy of every
image so a README, an issue or a slide deck can point straight at it.

One layout, one background, one typeface. The only thing that changes between
repositories is the hue — derived from the repository's own name — so the set
reads as one house style rather than as a generator showing off.

The design answers how the image is actually seen. It is read in a feed at
roughly a third of its size, so nothing on it is smaller than 30px on the
1280px canvas: no chips, no handle, no URL, no badge. It sits on a white page,
so the coloured spine gives it an edge that survives any thumbnail. And the
description is never cut — the layout solves for both type sizes so the whole
sentence fits.

## What makes it different

**It never touches the network.** Not for fonts, not for colours, not for
images. Text is drawn as vector outlines from glyph packs that ship inside the
package, so no font has to be installed and no font service is called. The test
suite proves it: it monkeypatches `socket` to raise on any connection attempt
and renders a card anyway.

**It is reproducible.** The same manifest entry produces the same SVG, byte for
byte, on any machine and any supported Python. Randomness comes from a
SHA-256 counter stream seeded by the repository name, never from `random`.
`previews.lock.json` records the digest of every input and output, and
`gspg build --check` fails if anything drifted.

**It leaks nothing.** No analytics, no telemetry, no third-party asset, no
script — in the images, in the generator, or in the published gallery. The
gallery is a static page under a `default-src 'none'` policy that loads only
same-origin files.

**It needs no secrets.** The coverage tracker reads each repository's public
`og:image` tag, exactly as a link unfurler would. No token, no
`GITHUB_TOKEN`, nothing in Actions secrets, nothing that could leak from a
public workflow log.

**Zero dependencies.** Standard library only. The single external requirement
is an SVG rasteriser on `PATH`, and `gspg doctor` tells you which ones it found.

## Quick start

```bash
git clone https://github.com/fabriziosalmi/github-social-preview-generator
cd github-social-preview-generator

# One prerequisite: something that turns SVG into PNG.
#   macOS   brew install librsvg
#   Debian  sudo apt install librsvg2-bin
#   Rust    cargo install resvg
make doctor

# Build a manifest from your public repositories, then render every one.
PYTHONPATH=src python3 -m gspg import YOUR-GITHUB-NAME
make build

# See which repositories still show GitHub's default card.
make audit
```

Rendered images land in `previews/png/`; the intermediate SVG goes to
`previews/svg/`, which is not committed because `previews.lock.json` already
records the digest of every one.

Installing the package puts a `gspg` command on your path:

```bash
pip install .
gspg --help
```

### One-off, without a manifest

```bash
gspg preview owner/name \
  --description "What it does, in one sentence." \
  --accent teal
```

## The manifest

`previews.json` is the source of truth. It is plain JSON so the standard
library can read it everywhere, and `schema/previews.schema.json` gives editors
completion and validation.

```json
{
  "$schema": "./schema/previews.schema.json",
  "version": 1,
  "defaults": {},
  "repositories": [
    {
      "repo": "fabriziosalmi/certmate",
      "description": "Automated certificate management with ACME and DNS challenges.",
      "language": "Python",
      "license": "MIT",
      "topics": ["tls", "acme", "pki"],
      "accent": "emerald"
    }
  ]
}
```

| Field | Meaning |
| --- | --- |
| `repo` | `owner/name`. The only required field. |
| `title` | Headline. Defaults to the repository name. |
| `description` | Sub-headline. Never truncated. Written by hand once, never overwritten by `gspg import`. |
| `accent` | A hue name, a hue in degrees, or a hex colour. Drives the spine and the paper tint. |
| `saturation` | `0`–`2`. Scales chroma across the palette; `0` is monochrome. |
| `pattern` | Background field. Defaults to `strata` for every repository. |
| `seed` | Overrides the seed — change it to reroll the colour without renaming anything. |
| `skip` | Exclude from builds and audits. |
| `language`, `license`, `topics` | Shown in the gallery, **not** on the image: at feed size they would be unreadable. |

The hue is a pure function of the seed, so it is stable: a repository does not
change colour because you rebuilt it.

`gspg import` refreshes only what GitHub knows — description, language, licence,
topics — and leaves every design choice alone. Re-running it is safe.

## The card

| | |
| --- | --- |
| Canvas | 1280×640, which is what GitHub renders. Not 16:9 — a 16:9 image gets letterboxed. |
| Title | `InterDisplay-SemiBold`, black, 84–184px, solved per repository, at most two lines. |
| Description | `Inter-Regular`, 30–64px, solved per repository, **never truncated**. |
| Ground | Near-white stock, tinted a trace of the repository's hue. |
| Texture | The `strata` field, seeded from a constant so the form is identical everywhere. |
| Edge | A 22px spine in the repository's accent, plus a hairline. |

The two type blocks compete for one fixed height, so neither size is a
constant. The title claims space first and the description takes the largest
size at which its whole text still fits. Solving in the other order produces a
headline within a few points of its own subtitle, at which point the card reads
as two paragraphs rather than as a name with an explanation under it.

Eight other background fields ship — `topography`, `orbits`, `constellation`,
`flowlines`, `lattice`, `ridgeline`, `halftone`, `precision-grid` — and a
repository can name one. It will then stop matching its neighbours, which is
the point of having a default. `gspg list` prints them with the accent names.

## How it works

### Text is geometry, not text

`tools/fontlib.py` is a small TrueType reader: `glyf` outlines including
composite glyphs, `cmap` formats 4 and 12, `hmtx` advances, and real pair
kerning out of `GPOS` (lookup type 2, formats 1 and 2, including through type 9
extensions). `tools/build_glyphpack.py` runs it over the pinned upstream fonts
and emits a compact JSON pack — outlines as relative SVG paths in font units,
advances, and roughly 8,000 kerning pairs per face.

At render time `gspg/typography.py` reads only those packs. It measures,
kerns, tracks, wraps and emits one `<path>` per line. Nothing asks the operating
system for a font, which is why the same input produces the same pixels on a
machine with no fonts installed at all.

Line breaking is not naive. Titles are wrapped by a small dynamic program that
minimises squared slack, so a two-line headline does not end in an orphan; and
because repository names like `cloudflare-backup-actions` are single words wider
than any sensible column, breaks are allowed after hyphens, slashes and
underscores. Width is then checked line by line, not just the line count, so
nothing can overflow the frame.

### Colour is perceptual

Palettes are built in OKLCH, not HSL. A repository name hashes to a hue on a
curated wheel, and the whole palette is derived around it at fixed lightness and
chroma — so rotating the hue produces a

[Cut here. The rest is in the README at the source.]
