# flareover

Deterministic, 0% false-positive engine to migrate your proxied CDN/WAF edge to EU-sovereign self-hosted infrastructure (Caddy · caddy-waf · PowerDNS · CertMate · MinIO). AGPL.

- Source: https://github.com/fabriziosalmi/flareover
- Site: https://www.flareover.com
- Language: Go
- License: AGPL-3.0
- Topics: agpl, caddy, certmate, cloudflare, cloudflare-alternative, dns, eu-sovereignty, golang, migration-tool, powerdns, reverse-proxy, self-hosted, waf, wireguard

**Move your site off the orange cloud onto your own EU servers, without changing how it behaves.**

Leaving the big managed edge means rebuilding, by hand, everything the dashboard quietly does for
you: DNS, TLS certificates, redirects, firewall/WAF rules, caching, and hoping you didn't miss
something that silently breaks the site.

`flareover` does that rebuild for you. Point it at a Cloudflare zone; it reads every setting and
generates the equivalent configuration for an open-source, self-hosted stack (Caddy, PowerDNS,
CertMate, …) on EU infrastructure. Its one rule: **never emit config that silently changes behavior.**

- Where it can prove an exact equivalent, it applies it.
- Where a choice is genuinely ambiguous, it asks you one yes/no.
- Where nothing maps faithfully, it flags the item for you, and **never guesses**.

That last part is the whole point: a migration you can trust, because the tool is honest about exactly
what it can and can't carry over.

**Contents:** The contract · How it works · Target stack · Install · Usage · Status · [Architecture](https://github.com/fabriziosalmi/flareover/blob/main/docs/architecture.md) · [Changelog](https://github.com/fabriziosalmi/flareover/blob/main/CHANGELOG.md) · [Contributing](https://github.com/fabriziosalmi/flareover/blob/main/CONTRIBUTING.md)

📖 **Full documentation lives at [flareover.com/docs](https://www.flareover.com/docs/)**: [Quick Start](https://www.flareover.com/docs/quick-start/), [Coverage Matrix](https://www.flareover.com/docs/coverage-matrix/), [DNS Targets](https://www.flareover.com/docs/dns-targets/), and the [FAQ](https://www.flareover.com/docs/faq/).

## The contract: no silent surprises

Every setting on the source gets exactly one verdict:

| Verdict | Meaning |
|---------|---------|
| **AUTO** | There's a proven exact equivalent on the target → config is generated automatically. |
| **ASK** | A faithful mapping exists, but one detail is genuinely ambiguous → you answer one yes/no (saved in `decisions.lock`), then it's treated as AUTO. |
| **MANUAL** | Nothing maps faithfully (Workers code, ML bot-scoring, proprietary DDoS) → documented and left for you, never guessed. |

Behavior-changing configuration is emitted **only** for AUTO and answered-ASK items; everything else
is surfaced, never silently applied. Classification and artifact generation are a **pure function** of
`snapshot + decisions.lock`: run it twice, get byte-identical config (this is golden-tested), so the
result is reviewable in git before anything goes live. (Runtime state a *target* assigns later, e.g.
a lifecycle-rule id an object store assigns, is outside that function and noted where it differs.)

## How it works: five phases

```
assess → prepare → present → execute → guard
```

1. **Assessment** (`assess`): read-only extract of the source zone → provider-agnostic intent model
   (CF-IR) → classify every element AUTO/ASK/MANUAL. Output: an honest coverage report (+ cost).
2. **Preparation** (`prepare`): resolve ASK items; generate artifacts; auto-provision a **staged** target.
3. **Presentation** (`present`): parity gate: probe the live edge vs the staged edge and diff
   status/redirects/headers/body. HARD divergences block; SOFT ones are surfaced.
4. **Execution** (`execute`): gated cutover, orchestrated live up to the DNS flip. Requires explicit confirmation.
5. **Failguards** (`guard`): health monitoring, automatic rollback/failover, fail-closed egress,
   idempotent re-runs.

## Target stack (EU-sovereign)

| Concern | Tool |
|---------|------|
| Authoritative DNS | PowerDNS self-hosted, or managed via `--dns`: EU-owned **bunny.net** · **Scaleway** · **OVHcloud** · **Gandi** · **Leaseweb** · **Hetzner**, or **Route 53** · **Cloud DNS** · **Azure DNS** (AWS/Google/Microsoft: honestly tiered US-operator, *not* sovereign) |
| Reverse proxy / CDN / TLS | Caddy (native ACME, HTTP/3) |
| Edge cache | souin (Caddy module) |
| WAF | caddy-waf (OWASP/rate-limit/IP·ASN·country/blocklists) |
| Certificates | CertMate: DNS-01, wildcard, Let's Encrypt or **Actalis** (EU CA) |
| Object storage (R2/S3 →) | Garage self-hosted (default; `--dest minio` for an existing MinIO, archived upstream), or managed EU S3: **Scaleway** (`storage --dest scaleway`) / **OVHcloud** (`--dest ovh`) / **Contabo** (`--dest contabo`, EU region `eu2`) / **Aruba** (`--dest aruba`, IT, endpoint from your account): buckets + versioning (not on Garage) + lifecycle + CORS via the AWS CLI; rclone data copy |
| Egress shield (optional) | secure-proxy-manager (default-deny + allowlist, fail-closed) |
| Sovereign origin link | WireGuard mesh (replaces the Cloudflare Tunnel; origin stays inbound-free) |
| Blocklists | blacklists feeds |
| Landing zone | one-command `deploy/` docker-compose, bare-metal / Proxmox, or any EU provider: `flareover providers` |

Every target is tagged with its jurisdiction so the migration provably stays EU-scoped. Edge providers
carry an honest **sovereignty tier**: EU-owned operators (Hetzner, OVH, Contabo, Aruba, Scaleway, Leaseweb)
are labelled sovereign; a hyperscaler's EU region (AWS/GCP/Azure in Milan) is offered too, but labelled for
what it is: EU *residency* under a US operator (CLOUD Act reach), **never** "sovereign". The engine
never touches your source provider or your registrar: the DS publish and the final NS move stay
explicit human steps.

> **Already behind a Cloudflare Tunnel?** The lowest-risk path is to keep your origin exactly where
> it is and just re-tunnel it: flareover stands up your own edge node(s) and a WireGuard tunnel, and
> the origin only swaps `cloudflared` for `wg-quick`. Add `--mesh-edge` (repeat it for an HA edge
> front). See [Keep your origin](https://www.flareover.com/docs/keep-your-origin/), and
> [`terraform/hetzner/`](https://github.com/fabriziosalmi/flareover/blob/main/terraform/hetzner/) for a Terraform module that boots the
> edge on Hetzner (EU-owned) straight from the generated cloud-init.

## Install

```bash
# macOS (Homebrew)
brew install fabriziosalmi/flareover/flareover

# Linux/macOS: verified installer (verifies the Sigstore signature when cosign is present,
# then the sha256, before installing)
curl -fsSL https://raw.githubusercontent.com/fabriziosalmi/flareover/main/install.sh | sh

# …or from source (single static binary, pure Go, zero external deps)
go install github.com/fabriziosalmi/flareover/cmd/flareover@latest
```

Building from source requires **Go 1.26+**. Release binaries (linux/macOS/windows · amd64/arm64) ship
with an SBOM and a `checksums.txt` **signed keyless via Sigstore/cosign** — the certificate identity is
the release workflow itself, so a signature proves the artifact came from this repository's CI. The
installer checks it automatically when `cosign` is on your PATH, and says so when it is not.
`flareover version` prints the tag, the commit it was built from, and whether that tree was clean.

## Usage

```bash
flareover <phase> [args]
```

[Cut here. The rest is in the README at the source.]
