# tanstack-compromise-checker

Shell script to detect TanStack npm supply chain attack indicators (CVE-2026-45321 / GHSA-g7cv-rxg3-hmpx)

- Source: https://github.com/fabriziosalmi/tanstack-compromise-checker
- Language: Shell
- License: MIT
- Topics: bash-script, compromise-detection, cve-2026-45321, dependency-scanner, devsecops, docker, ghsa, github-actions, incident-response, ioc-detection, malware-detection, npm-security, security-audit, security-scanner, security-tools, shai-hulud, supply-chain-attack, supply-chain-security, tanstack, zero-day

Detect indicators of the TanStack npm supply-chain attack on a developer
machine, a repository, or a CI runner. Bash script, Docker image, and GitHub
Action — same engine, three entry points.

**CVE-2026-45321 / [GHSA-g7cv-rxg3-hmpx](https://github.com/advisories/GHSA-g7cv-rxg3-hmpx)**

On May 11 2026, attackers published 84 malicious versions across 42
`@tanstack/*` packages via GitHub Actions cache poisoning. The payload steals
GitHub tokens, npm tokens, AWS/GCP/Azure credentials, and installs a
**dead-man's switch** daemon that wipes `~/` the moment the stolen token is
revoked.

## Quick start

Pick the entry point that matches where you are.

### macOS / Linux / WSL2 / Git Bash

```sh
TAG=v1.0.0
curl -fsSLO https://github.com/fabriziosalmi/tanstack-compromise-checker/releases/download/$TAG/check.sh
curl -fsSLO https://github.com/fabriziosalmi/tanstack-compromise-checker/releases/download/$TAG/check.sh.sha256
sha256sum -c check.sh.sha256
bash check.sh --online
```

### Docker — works on every OS that runs Docker (incl. Windows)

```sh
docker run --rm --user "$(id -u):$(id -g)" -v "$PWD":/scan \
  ghcr.io/fabriziosalmi/tanstack-compromise-checker:1 \
  /scan true fail tanstack-findings.json '' GHSA-g7cv-rxg3-hmpx
```

Exit code `0` means clean, `2` means indicators of compromise were found. The
findings JSON is written to `tanstack-findings.json` in the current directory.
`--user` lets the container write that file into a directory owned by your
user; on Linux without it the scan still runs, but the JSON cannot be written.
In PowerShell, where `id` does not exist, drop the `--user` flag.

Image tags carry no `v` prefix: `1.2.1` for an exact release, `1` for the
latest 1.x release (it moves with the `v1` Action tag), and `latest`.

The image is multi-arch (`linux/amd64`, `linux/arm64`) and ships with build
provenance signed via GitHub OIDC. Verify before running:

```sh
gh attestation verify \
  oci://ghcr.io/fabriziosalmi/tanstack-compromise-checker:1 \
  --repo fabriziosalmi/tanstack-compromise-checker
```

### GitHub Action — block compromised dependencies in CI

```yaml
permissions: {}

jobs:
  check:
    runs-on: ubuntu-latest
    permissions:
      contents: read
    steps:
      - uses: actions/checkout@v6
        with:
          persist-credentials: false
      - uses: fabriziosalmi/tanstack-compromise-checker@v1
        with:
          scan-dir: .
          online: 'true'
          fail-on: fail
```

A complete hardened workflow lives at
[`.github/workflows/tanstack-check.yml`](https://github.com/fabriziosalmi/tanstack-compromise-checker/blob/main/.github/workflows/tanstack-check.yml)
and is the same workflow this repository runs against itself.

[Cut here. The rest is in the README at the source.]
