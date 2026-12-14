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
No Go? Every [release](https://github.com/fabriziosalmi/agssh/releases) ships prebuilt
`agssh` and `agssh-mcp` binaries, or use the Action or the `ghcr.io/fabriziosalmi/agssh` image:
`docker run --rm ghcr.io/fabriziosalmi/agssh scan https://your-surface.example/`.

You get a verdict, then a severity-ranked queue of what to fix and, kept separate,
what could not be checked (fail-closed, never a silent pass). A real run, trimmed:

```text
AGSSH-STD-001 v1.8.1 — https://example.com/ @ Bronze/L0
Verdict: NON-CONFORMANT   Score: 38/86 (44%)   Deviation debt: 0
Rules: 6 PASS · 8 FAIL · 2 INCONCLUSIVE · 0 waived · 0 N/A
Score scope: 16 rules scored at L0 — level-relative, not comparable across levels

Fix queue (FAIL only, highest severity first):
  [CRITICAL] AG-NET-01 Self-host every runtime dependency
         observed: no CSP; fetch-directives fall back to the browser's wildcard-open defaults
         expected: a CSP locking every fetch-directive to 'self'/'none'
  [CRITICAL] AG-NET-04 Constrain connect-src
         observed: connect-src admits: connect-src unset and no default-src
         expected: connect-src 'none' or declared allow-list only
  ...
Could not assess (2 — unverified, fail-closed; supply what's missing):
  AG-SUP-04 No secrets in shipped output
         reason: no dist/repo directory to scan for secrets
  AG-SUP-06 No known-vulnerable dependencies
         reason: no repository directory to scan for known vulnerabilities
```

Or commit a manifest (`.airgap.yml`) to your repo and gate every push:

```yaml
# .github/workflows/conformance.yml
- uses: fabriziosalmi/agssh@v1          # pin to a SHA in production
  with: { config: .airgap.yml }
```

Or let an agent scan a surface over MCP, in-process:

```bash
go install github.com/fabriziosalmi/agssh/cmd/agssh-mcp@latest
claude mcp add agssh -- agssh-mcp        # then: "scan https://example.com with agssh"
```

Four ways in (CLI, Action, container, MCP), one idea: **nothing is green unless proven.**

## The standard

[`standard/AGSSH-STD-001-v1.8.1.pdf`](https://github.com/fabriziosalmi/agssh/blob/main/standard/AGSSH-STD-001-v1.8.1.pdf): 57 rules across 9

[Cut here. The rest is in the README at the source.]
