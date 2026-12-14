# agssh

Air-gapped static-surface hardening (egress/CSP/headers/DNS)

- Source: https://github.com/fabriziosalmi/agssh
- Site: https://agssh.dev/
- Language: Go
- License: Apache-2.0
- Topics: air-gap, audit, compliance, cybersecurity, devops, golang, hardening, security

# Air-Gapped Static Surface Hardening (agssh)

**Prove your static site makes zero unexpected network calls deterministically, on every push.**

A *surface*, a client-side tool, a docs site, a marketing page should talk only
to its own origin. But nothing stops a CDN font, a stray analytics beacon, or a
wide-open CSP from quietly turning the browser into a data-exfiltration path.
**AGSSH-STD-001** (the Air-Gapped Static Surface Hardening standard) pins that
property down, and **`agssh`** is the deterministic, fail-closed runner that
enforces it against the *live* deployment, not a promise. Built for teams
shipping static or client-side surfaces where privacy and supply-chain integrity
*are* the product.

## Quick start

Point it at a live URL and read the verdict; no config file, no build step:

```bash
go install github.com/fabriziosalmi/agssh/cmd/agssh@latest   # or a release archive, see below
agssh scan https://your-surface.example/
agssh scan -profile Silver -level L1 -allow-connect https://api.example.com https://your-surface.example/
agssh scan -json https://your-surface.example/ | jq '.score.pct'   # machine-readable; summary on stderr
```

`agssh scan` takes any number of URLs (flags and URLs may be interleaved) and exits
`0` conformant · `1` non-conformant · `2` usage error · `3` unscannable, so it drops
straight into a shell script or CI step. Source-plane rules (secrets, vulnerable
deps, SBOM, CI) stay `INCONCLUSIVE` unless you add `-repo`, `-dist`, `-workflows`.
For a declared, versioned manifest use `agssh -config .airgap.yml` instead (below).
No Go?

[Cut here. The rest is in the README at the source.]
