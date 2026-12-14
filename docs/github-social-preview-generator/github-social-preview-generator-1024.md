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
library can read it everywhere, and `schema/previews.schema.json` gives

[Cut here. The rest is in the README at the source.]
