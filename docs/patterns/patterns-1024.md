# patterns

Automated OWASP CRS and Bad Bot Detection for Nginx, Apache, Traefik and HaProxy

- Source: https://github.com/fabriziosalmi/patterns
- Site: https://fabriziosalmi.github.io/patterns/
- Language: Python
- License: MIT
- Topics: apache, bad-requests, bot-detection, caddy, caddyserver, crs, firewall-configuration, firewall-rules, malicious-url-detection, mod-security, nginx, owasp, waf, web-application-firewall

**Production-grade WAF rules, on autopilot.**

Automated [OWASP Core Rule Set](https://github.com/coreruleset/coreruleset) and
bad-bot patterns, converted into native configurations for
**Nginx**, **Apache**, **Traefik**, **HAProxy**, and **Envoy**
— refreshed every day.

[Documentation](https://fabriziosalmi.github.io/patterns/)
·
[Get started](https://fabriziosalmi.github.io/patterns/getting-started)
·
[Latest release](https://github.com/fabriziosalmi/patterns/releases/latest)

## Why Patterns

The OWASP Core Rule Set (CRS) is the de-facto open-source rule base behind ModSecurity, but plugging it into anything other than Apache is non-trivial. Patterns automates the whole pipeline:

1. Pull the latest CRS rules straight from upstream.
2. Convert them into the **native** syntax of each web server — not a generic shim.
3. Package the output as ready-to-deploy archives, refreshed every day by GitHub Actions.

The output covers SQL injection, XSS, RCE, LFI, RFI and protocol violations. What it stops is measured, not claimed: see What this catches.

## What this catches

A ModSecurity rule is not only a regular expression. It also carries a
transformation chain (`t:urlDecodeUni`, `t:htmlEntityDecode`, ...) that the
pattern is written to run *after*, and an anomaly score that lets several weak
signals accumulate before anything is refused. An `nginx` `map` has neither. It
matches one regex against one raw request component, and that is all it can do.

So the converted rule set is measured against ordinary traffic and against
attacks, with `nginx` itself, by [`tests/test_nginx_blocking.py`](https://github.com/fabriziosalmi/patterns/blob/main/tests/test_nginx_blocking.py).
Against the rules in this repository (the nginx row of the table below), 164
ordinary requests in twelve categories of what a false positive looks like, and 21
attacks ([`patterns/corpus.py`](https://github.com/fabriziosalmi/patterns/blob/main/patterns/corpus.py)):

| | |
|---|---|
| Ordinary requests refused | **0 of 164** |
| Attacks refused, sent in clear | **17 of 21** |
| Attacks refused, percent-encoded | **6 of 21** |

The gap between the last two rows is the transformation chain. `nginx` cannot
url-decode inside a `map`, so a pattern written to run after `t:urlDecodeUni`
sees `%3Cscript%3E` where CRS would have seen `<script>`. Everything that
depends on decoding is caught in clear and missed encoded, with one exception that
is the point of `$uri`: the request path. nginx has already decoded and normalised
it by the time a map reads it, which is the `t:urlDecodeUni`, `t:normalizePath` chain
the rules on the path declare, so `/%2egit/config` is `/.git/config` to them.

Three further limits, all visible in the header of the generated
`waf_maps.conf`:

- **Rules that would refuse ordinary traffic are not emitted.** Converted
  without its transformations, CRS 920230 (`%[0-9a-fA-F]{2}`, `t:urlDecodeUni`)
  means "still percent-encoded after one decode", that is, double encoding.
  Against a raw URI it means "contains a percent-encoded character", which is
  most URLs. Such rules are excluded, each named in the generated file with the
  request that matched it, and again in the test output. Adding a request to the
  corpus can exclude more: that is what it is for, and what a reported false
  positive should do first (see CONTRIBUTING).
- **Rules that are part of a chain are not emitted.** A chain matches when every
  record does, and a record on its own is another rule.

[Cut here. The rest is in the README at the source.]
