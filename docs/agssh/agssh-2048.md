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

[`standard/AGSSH-STD-001-v1.8.1.pdf`](https://github.com/fabriziosalmi/agssh/blob/main/standard/AGSSH-STD-001-v1.8.1.pdf): 57 rules across 9 families,
browsable as [**`RULES.md`**](https://github.com/fabriziosalmi/agssh/blob/main/RULES.md). The rules live as structured data in
[`standard/build_pdf.py`](https://github.com/fabriziosalmi/agssh/blob/main/standard/build_pdf.py), which emits the PDF, `RULES.md`,
**and** the runner's rule manifest from one source, and CI fails if any generated
file drifts from it.

|  | |
|---|---|
| **9 families** | egress (`AG-NET`), CSP (`AG-CSP`), headers (`AG-HDR`), DNS (`AG-DNS`), supply-chain (`AG-SUP`), CI (`AG-CI`), privacy (`AG-PRV`), output (`AG-OUT`), governance (`AG-GOV`) |
| **3 cumulative profiles** | **Bronze ⊂ Silver ⊂ Gold**: raise the target as the surface's value grows |
| **3 strictness levels** | **L0** strict air-gap · **L1** scoped egress · **L2** marketing |
| **Assurance tiers** | A header, B meta, C runtime, D structural: how strong the evidence is, not just whether a box is ticked |

Full normative text (*why · check · fix · tool* per rule) is in the PDF; the
one-line-per-rule index is [`RULES.md`](https://github.com/fabriziosalmi/agssh/blob/main/RULES.md).

## The runner

A single static Go binary. Native DNS (`miekg/dns`) and TLS probing (`crypto/tls`
plus a raw TLS-1.0 `ClientHello` for legacy-refusal), no `dig`/`testssl`; headless
verification via `chromedp` (no Node); signing via `cosign`.

### Posture: fail-closed

A rule the runner cannot conclusively verify returns `INCONCLUSIVE`, and the gate
treats that exactly like `FAIL`. Nothing is green unless proven: a missing scanner
or a check not implemented in this build both block. The gate fails on **any**
failing MUST, **any** unwaived failing SHOULD, or **any** governance violation. A
surface whose live deployment **cannot be fetched at all** is reported as
`UNSCANNABLE` (with the transport cause) and emits no verdict, score, or badge, so an
unreachable host can never masquerade as a low score.

**Exit codes:** `0` conformant · `1` non-conformant · `2` usage/internal error ·
`3` a surface was unscannable.

### Verification planes

| Plane | How | Needs |
|---|---|---|
| static | live headers + HTML + CSP parse | nothing |
| dns | `miekg/dns` against a validating resolver | nothing |
| tls | raw-socket TLS-1.0 `ClientHello` (legacy refusal) + `crypto/tls` modern handshake | nothing |
| dynamic | headless Chromium: offline proof, pre-consent egress, egress canary | Chrome or Chromium (found automatically, or `AGSSH_CHROME`) |
| supply | `gitleaks`, `osv-scanner`; source-map / SBOM scans | scanners on `PATH` |
| ci | workflow static analysis (pinning, permissions, untrusted code) | nothing |
| engine | waiver governance, signing, hermetic-build hints | `cosign` (Gold) |

All 57 rules are registered with full metadata; implemented checkers span
every plane, including branch protection via the GitHub API (AG-CI-05) and runtime
service-worker / client-storage inspection (AG-NET-07 / AG-PRV-04). A handful of
rules whose verification is process-specific or not yet automated in this build
(reproducible-build comparison, deterministic-output diffing, report-only rollout
history) are registered `INCONCLUSIVE` with the exact approach to wire in: they
block until proven, and each is a single `Checker` in `internal/rules`.

### Build & run

```bash
go build -o agssh ./cmd/agssh
./agssh -config .airgap.yml                       # evaluate the live surface(s)
./agssh -profile Gold -sign -artifact dist/bundle.tar.gz \
        -approvers approvers.txt -author "$GIT_AUTHOR"
```

Flags: `-config -repo -dist -workflows -out -profile -level -sign -artifact -author -approvers -timeout -resolver -badge -version`.

The output splits what you must fix from what could not be checked: a **Fix queue**
(FAIL only, severity-ranked) and a **Could not assess** list (INCONCLUSIVE, with the
reason). A degraded environment (no headless browser, a missing scanner) is called
out at the top, so a partial scan never looks as confident as a complete one.

## Conformance badge

`-badge out.svg` emits a **self-hosted** SVG badge (no web font, no external image,
no third-party endpoint), so a

[Cut here. The rest is in the README at the source.]
