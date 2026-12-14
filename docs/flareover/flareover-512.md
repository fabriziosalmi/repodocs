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

📖 **Full documentation lives at [flareover.com/docs](https://www.flareover.com/docs/)**: [Quick Start](https://www.flareover.com/docs/quick-start/)

[Cut here. The rest is in the README at the source.]
