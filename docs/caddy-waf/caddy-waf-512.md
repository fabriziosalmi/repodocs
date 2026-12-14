# caddy-waf

Caddy WAF (Regex Rules, IP and DNS filtering, Rate Limiting, GeoIP, Tor, Anomaly Detection)

- Source: https://github.com/fabriziosalmi/caddy-waf
- Site: https://www.caddy-waf.com/
- Language: Go
- License: AGPL-3.0
- Topics: caddy, caddy-module, caddy-plugin, caddy-security, caddyserver, dns-blacklist, dns-filtering, geo-blocking, geoip2, ip-blacklist, ip-filtering, owasp, rate-limiter, rate-limiting, security-tools, waf, web-application-firewall, web-security

A Web Application Firewall middleware for the [Caddy](https://caddyserver.com/) web server, written in Go.

- **Module ID**: `http.handlers.waf` — [registered in Caddy's package registry](https://caddyserver.com/docs/modules/http.handlers.waf), so the module is selectable on the [download page](https://caddyserver.com/download?package=github.com%2Ffabriziosalmi%2Fcaddy-waf)
- **Go module path**: `github.com/fabriziosalmi/caddy-waf`
- **Current version**: `v0.4.19` (see [`caddywaf.go`](https://github.com/fabriziosalmi/caddy-waf/blob/main/caddywaf.go) — `const wafVersionDefault`)
- **License**: AGPL-3.0 — note this is a copyleft licence; check it suits your deployment before integrating

## Overview

`caddy-waf` is an HTTP handler middleware that inspects requests and responses across four well-defined phases, applies a regular-expression rule set with anomaly scoring, enforces IP/DNS/ASN/country blacklists and whitelists, performs token-bucket-style rate limiting, and exposes a JSON metrics endpoint.

The middleware is implemented as a single Caddy module registered under the ID `http.handlers.waf`. It can be configured through the Caddyfile or directly via JSON.

[Cut here. The rest is in the README at the source.]
