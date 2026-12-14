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
> the whole file and silently drops every project-specific rule, un-ignoring whatever they
> covered. `generate` is for previewing the canonical output; `apply` is for updating a repository.

### See what it detected

```bash
occam-gitignore fingerprint .
# python (evidence: pyproject.toml)
# docker (evidence: Dockerfile)
# common (evidence: implicit)
```

### See the diff against your current `.gitignore`

```bash
occam-gitignore diff .
```

If the output is empty, your `.gitignore` is up to date. If not, you can review the proposed
changes and apply them.

### Guard against drift (`check`)

`check` is a **coverage guard**: it succeeds when every canonical pattern is present and fails
(exit code 1), listing the missing lines, when one is not. Extra project-specific lines are
allowed, which makes it a good fit for CI and pre-commit hooks.

```bash
occam-gitignore check .
# exit 0: nothing missing
# exit 1: prints the canonical patterns your .gitignore is missing (e.g. .env)
```

### Merge without clobbering (`apply`)

`apply` writes the canonical rules into a single delimited **managed block** at the top of the file
and leaves every line outside it untouched. Because git applies the *last* matching pattern, your own
lines (below the block) always override it: a canonical re-include such as `!.env.example` can never
undo a file you chose to ignore. It is idempotent and deterministic, so it is safe to re-run and to
commit:

```bash
occam-gitignore apply .
```

```gitignore
# >>> occam-gitignore >>>
# managed by occam-gitignore — do not edit inside this block
# ...canonical, deterministic output...
# <<< occam-gitignore <<<

# your hand-written rules stay here, untouched, and take precedence
/local-secrets/
```

### Find tracked files the rules disagree with (`audit`)

A `.gitignore` never untracks a file. If a rule matches something already committed, the file
stays in the repo and new files like it are silently skipped. `audit` lists them, credentials
first, without opening any file:

[Cut here. The rest is in the README at the source.]
