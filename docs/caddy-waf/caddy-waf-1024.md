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

## Capabilities

| Capability | Implementation |
|---|---|
| Regex rule engine | Go [`regexp`](https://pkg.go.dev/regexp) package (RE2, linear-time guarantee). Compiled patterns are cached per rule ID. |
| Multi-phase inspection | Phase 1 (request headers and pre-request checks), Phase 2 (request body), Phase 3 (response headers), Phase 4 (response body). |
| Anomaly scoring | Each rule contributes its `score` to a per-request total; requests are blocked when the total reaches `anomaly_threshold`. |
| Explicit actions | Rule `mode` of `block` or `log`. `block` short-circuits the request; `log` records the match and continues. |
| IP blacklist | Plain IPs and CIDR ranges (IPv4 and IPv6) stored in a prefix trie ([`go-iptrie`](https://github.com/phemmer/go-iptrie)). |
| DNS blacklist | Exact-match (case-insensitive) host lookup. |
| GeoIP country block / whitelist | MaxMind GeoLite2 Country MMDB. |
| ASN block | MaxMind GeoLite2 ASN MMDB. |
| Tor exit-node block | Periodic fetch from `https://check.torproject.org/torbulkexitlist`. |
| Rate limiting | Per-IP, fixed-window, optional per-path matching with regex patterns. |
| Custom block responses | Per-status-code response with custom Content-Type, headers, and body (inline or from file). |
| Sensitive data redaction | Redaction of sensitive values in logs (by key name and by value content), **on by default**; disable with `redact_sensitive_data off`. |
| Hot reload | `fsnotify` watchers on rule files, IP blacklist, and DNS blacklist. |
| Metrics endpoint | JSON document exposed at the configured `metrics_endpoint` path. |
| Asynchronous logging | Buffered log channel with synchronous fallback when the buffer is full. |

## Engineering notes

- **Linear-time regex**: rules are compiled by Go's `regexp` (RE2). No catastrophic backtracking.
- **Wait-free counters**: per-rule hit counts use `atomic.Int64` stored in a `sync.Map`.
- **Bounded body reads**: request bodies are read through `io.LimitReader` (`max_request_body_size`, default 10 MiB) and restored with `io.MultiReader` so downstream handlers still see the full body.
- **Bounded response buffering**: the response body is only held in memory when a Phase 4 rule exists to inspect it, and never past `max_response_body_size` (default 10 MiB).

[Cut here. The rest is in the README at the source.]
