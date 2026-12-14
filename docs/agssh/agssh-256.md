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
enforces it against the *live* deployment, not a promise.

[Cut here. The rest is in the README at the source.]
