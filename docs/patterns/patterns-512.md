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
attacks, with

[Cut here. The rest is in the README at the source.]
