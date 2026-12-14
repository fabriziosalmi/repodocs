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
generates the equivalent configuration for an

[Cut here. The rest is in the README at the source.]
