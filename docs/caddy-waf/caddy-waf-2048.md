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
- **Bounded response buffering**: the response body is only held in memory when a Phase 4 rule exists to inspect it, and never past `max_response_body_size` (default 10 MiB). Beyond that — or as soon as the upstream flushes — the WAF releases what it holds and streams the rest, so memory never scales with the response size.
- **Zero-copy body string**: the body is exposed to rule matching via `unsafe.String` to avoid an allocation per request.
- **Circuit breaker for GeoIP**: `geoip_fail_open` controls whether a GeoIP lookup failure blocks the request or allows it through.
- **Panic recovery**: `ServeHTTP` installs a deferred recovery that returns `500 Internal Server Error` on panic.

## Quick start

The fastest path to a working build:

```bash
curl -fsSL -H "Pragma: no-cache" \
  https://raw.githubusercontent.com/fabriziosalmi/caddy-waf/refs/heads/main/install.sh | bash
```

The script ensures Go and `xcaddy` are installed, clones the repository, downloads the GeoLite2 database, builds Caddy with the `caddy-waf` module, and starts the server.

A representative provisioning log:

```
INFO  Provisioning WAF middleware     {"log_level":"info","log_path":"debug.json","log_json":true,"anomaly_threshold":5}
INFO  http.handlers.waf  Tor exit nodes updated  {"count":1093}
INFO  WAF middleware version  {"version":"v0.4.19"}
INFO  Rate limit configuration  {"requests":100,"window":10,"cleanup_interval":300,"paths":["/api/v1/.*"],"match_all_paths":false}
WARN  GeoIP database not found. Country blacklisting/whitelisting will be disabled  {"path":"GeoLite2-Country.mmdb"}
INFO  IP blacklist loaded     {"path":"ip_blacklist.txt","valid_entries":223770,"invalid_entries":0,"total_lines":223770}
INFO  DNS blacklist loaded    {"path":"dns_blacklist.txt","valid_entries":854479,"total_lines":854479}
INFO  WAF rules loaded successfully   {"total_rules":33,"rule_counts":"Phase 1: 17 rules, Phase 2: 16 rules, Phase 3: 0 rules, Phase 4: 0 rules, "}
INFO  WAF middleware provisioned successfully
```

## Installation

### Requirements

- Go **1.26.0** or newer ([`go.mod`](https://github.com/fabriziosalmi/caddy-waf/blob/main/go.mod) declares `go 1.26.0`, propagated from `caddy/v2` which requires it)
- Caddy **v2.11.x** or newer (current build uses `github.com/caddyserver/caddy/v2 v2.11.4`)
- [`xcaddy`](https://github.com/caddyserver/xcaddy) for building Caddy with plugins

### Method 1 — Build with xcaddy (recommended)

```bash
go install github.com/caddyserver/xcaddy/cmd/xcaddy@latest
xcaddy build --with github.com/fabriziosalmi/caddy-waf
./caddy list-modules | grep waf   # expect: http.handlers.waf
```

### Method 2 — Quick script

```bash
curl -fsSL -H "Pragma: no-cache" \
  https://raw.githubusercontent.com/fabriziosalmi/caddy-waf/refs/heads/main/install.sh | bash
```

### Method 3 — Build from source

```bash
git clone https://github.com/fabriziosalmi/caddy-waf.git
cd caddy-waf
go mod tidy
wget https://git.io/GeoLite2-Country.mmdb           # optional, only for GeoIP
xcaddy build --with github.com/fabriziosalmi/caddy-waf=./
./caddy fmt --overwrite
./caddy run
```

### Method 4 — `caddy add-package`

The module is registered in Caddy's package registry, so an existing Caddy v2.7+ binary can pull it in without a Go toolchain:

```bash
caddy add-package github.com/fabriziosalmi/caddy-waf
caddy list-modules | grep waf   # expect: http.handlers.waf
```

It is also selectable on [caddyserver.com/download](https://caddyserver.com/download). See [`docs/add-package-guide.md`](https://github.com/fabriziosalmi/caddy-waf/blob/main/docs/add-package-guide.md) for version pinning, removal, and when to prefer `xcaddy` instead.

Caddy's maintainers are discussing whether to move `add-package`, `remove-package` and `upgrade` out of Caddy's core ([caddyserver/caddy#7010](https://github.com/caddyserver/caddy/issues/7010), open since May 2025). The commands still ship in Caddy 2.11 and rely on Caddy's shared build server, so use `xcaddy` or Docker for anything you deploy or automate.

### Method 5 — Docker

Images are published to GitHub Container Registry on every release tag, for `linux/amd64` and `linux/arm64`:

```bash
docker pull ghcr.io/fabriziosalmi/caddy-waf:0.4.19
docker run --rm -p 8080:8080 ghcr.io/fabriziosalmi/caddy-waf:0.4.19
```

Tags are `0.4.19`, `0.4` and `latest` — note there is **no `v`

[Cut here. The rest is in the README at the source.]
