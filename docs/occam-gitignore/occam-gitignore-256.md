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

[Cut here. The rest is in the README at the source.]
