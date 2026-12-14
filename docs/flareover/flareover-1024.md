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

[Cut here. The rest is in the README at the source.]
