# caddy-feeds

IP blacklist, DNS blacklist and OWASP rules daily updated for caddy-waf

- Source: https://github.com/fabriziosalmi/caddy-feeds
- Site: https://github.com/fabriziosalmi/caddy-waf
- Language: Python
- License: MIT
- Topics: blacklists, caddy, caddy-waf, caddyserver, dns-blacklist, ip-blacklist, owasp, waf, xcaddy

# caddy-waf feeds

This repository contains a workflow to daily update and release an IP blacklist, a DNS blacklist and OWASP/Naxsi-derived rules for the [caddy-waf](https://github.com/fabriziosalmi/caddy-waf) project. This is useful to avoid the hassle of maintaining updated lists for caddy-waf features like IP, DNS and regex rules blacklisting.

## Lists

### IP blacklist

```
https://github.com/fabriziosalmi/caddy-feeds/releases/download/latest/ip_blacklist.txt
```

### DNS blacklist

```
https://github.com/fabriziosalmi/caddy-feeds/releases/download/latest/dns_blacklist.txt
```

### OWASP rules
> [!WARNING]
> You can use IP and DNS blacklists but DON'T rely on the generated DNS and OWASP rules files at the moment since it will need additional fixes and improvements. I suggest to start with the [base ruleset](https://github.com/fabriziosalmi/caddy-waf/blob/main/rules.go) provided by the caddy-waf repository.

```
https://github.com/fabriziosalmi/caddy-feeds/releases/download/latest/rules.json
```

## Sources

The published artifacts are aggregated **only** from feeds whose terms permit
redistribution. Current sources:

- **IP blacklist** (`ip_blacklist.txt`):
  - IPsum (`stamparm/ipsum`) — Unlicense
  - CI Army List (CINS Score) — community free-to-use
  - Emerging Threats compromised IPs — GPL-2.0
- **DNS blacklist** (`dns_blacklist.txt`):
  - uBlockOrigin / uAssets Badware risks — GPL-3.0
- **Rules** (`rules.json`):
  - OWASP Coreruleset (CRS) — Apache-2.0
  - Naxsi core rules — GPL-3.0
  - caddy-waf base rules — AGPL-3.0

Several feeds that were previously aggregated have been removed because their
terms do not

[Cut here. The rest is in the README at the source.]
