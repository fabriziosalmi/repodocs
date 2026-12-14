# occam-gitignore

Generate the canonical .gitignore for any repo — deterministic, fast, hash-verifiable.

- Source: https://github.com/fabriziosalmi/occam-gitignore
- Site: https://fabriziosalmi.github.io/occam-gitignore/
- Language: Python
- License: MIT
- Topics: cli, deterministic, gitignore, pypi, python

> Generate the canonical `.gitignore` for any repo: **deterministic**, **fast**, **hash-verifiable**.

Same files in your repo → same `.gitignore`, byte-for-byte, every time. No randomness, no LLM, no
network. The output carries a `sha256` hash so you can verify it in CI.

## Why?

Every project ends up with a hand-rolled `.gitignore` that is:

- **Drifting**: someone adds `node_modules/`, someone else adds `.venv/`, nobody removes the dead lines.
- **Inconsistent across repos**: 50 repos in your org, 50 different flavors.
- **Unreviewable**: you can't tell whether a change is "the right one" or just noise.

`occam-gitignore` fixes all three: one tool, one deterministic output, one hash to verify.

## Install (30 seconds)

You need Python 3.11 or newer.

### Option A: pip (works everywhere)

```bash
pip install occam-gitignore
```

### Option B: pipx / uv (recommended, isolated)

```bash
pipx install occam-gitignore
# or
uv tool install occam-gitignore
```

Verify the install:

```bash
occam-gitignore version
# core=0.4.0 rules_table=sha256:4f53cda18c2b
```

## Quick start: generate a `.gitignore` for your project

From inside any repo:

```bash
cd /path/to/your/repo
occam-gitignore apply .
```

That's it. The tool asked git which files make up the project, decided which ecosystems you use
(Python? Node? Docker? Rust? …), and put the canonical rules in a managed block at the top of your
`.gitignore`. Every line you already had is kept, below the block, so your own rules always win.

> **Don't** run `occam-gitignore generate . > .gitignore` on an existing repository: it replaces
> the whole file and silently drops every project-specific rule

[Cut here. The rest is in the README at the source.]
