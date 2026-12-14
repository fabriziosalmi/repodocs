# secure-proxy-manager

Secure proxy solution with filtering, real-time monitoring and a modern web UI.

- Source: https://github.com/fabriziosalmi/secure-proxy-manager
- Site: https://fabriziosalmi.github.io/secure-proxy-manager/
- Language: Go
- License: MIT
- Topics: content-filtering, dns-filtering, egress-filtering, homelab, icap, proxy, proxy-configuration, proxy-tool, secure-web-gateway, self-hosted, squid, squid-proxy, squid-proxy-security, ui, waf

Documentation: <https://fabriziosalmi.github.io/secure-proxy-manager/>

Secure Proxy Manager (SPM) is a self-hosted forward proxy for a home, lab or
small-office network. It runs as one Docker Compose stack: a Squid forward
proxy, a Go WAF that Squid calls over ICAP, a dnsmasq resolver that sinkholes
blocked domains, a Go backend with a REST API, and a React web UI.

It is for an operator who wants every client's outbound HTTP and HTTPS to pass
through one point they control: block domains and IP ranges, optionally allow
only an explicit list of destinations, inspect requests against WAF rules, and
see which client reached what. The proxy, the WAF and the data run on your
host. By default dnsmasq forwards lookups to public resolvers
(`DNS_UPSTREAM_1..3`), and the backend asks GitHub for the latest release
every 6 hours.

Malicious requests get **403**'d at the proxy by the WAF; benign traffic passes. Every category is verified with an adversarial test suite. See Tested like an attacker.

Click the screenshot for a 30-second tour of the dashboard.

## Services

| Service | Built from | Role |
|---|---|---|
| `web` | `ui/` (nginx serving the React build) | HTTPS entry point: serves the UI, proxies `/api/` and the WebSocket to the backend |
| `backend` | `backend-go/` (Go, chi, SQLite) | REST API, authentication, settings, log ingestion, background workers |
| `waf` | `waf-go/` (Go) | ICAP service on port 1344 that inspects what Squid hands it |
| `proxy` | `proxy/` (Ubuntu 26.04, `squid-openssl`) | The forward proxy on port 3128 |
| `dns` | `dns/` (Alpine, dnsmasq) | Resolver used only by Squid; answers `0.0.0.0` and `::` for blocked domains |
| `tailscale` | `overlay/tailscale/` | Optional, started only with `--profile tailscale` |

The backend changes what the proxy enforces by writing files to the shared
`./config` directory: the exported lists, toggle marker files and trigger files
(`.reload-squid`, `.reload-dns`, `.clear-cache`). A watchdog in the proxy and
one in the dns container notice the change and apply it. No container mounts
the Docker socket. See [Architecture](https://github.com/fabriziosalmi/secure-proxy-manager/blob/main/docs/guide/architecture.md).

## Quick start

You need Docker with the Compose v2 plugin (`docker compose`). The published
release images are built for `linux/amd64` and `linux/arm64`.

**Installer (Linux server, run as root):**

```bash
curl -fsSL https://raw.githubusercontent.com/fabriziosalmi/secure-proxy-manager/main/deploy/install.sh | sudo bash
```

`deploy/install.sh` installs Docker if it is missing, clones the newest
release (`SPM_VERSION=vX.Y.Z` picks another) to `/opt/secure-proxy-manager`,
writes a `.env` with a random admin password,
`SECRET_KEY` and `INTERNAL_ALERT_TOKEN`, checks that the host ports are free,
pulls the release images from GHCR (and verifies their signatures when cosign
3 or later is installed), and starts the stack. It prints the credentials at
the end; they are also in `/opt/secure-proxy-manager/.env`.

**From a clone, with the signed release images (nothing to build):**

```bash
git clone https://github.com/fabriziosalmi/secure-proxy-manager.git
cd secure-proxy-manager
cp .env.example .env              # edit it as below
cp deploy/docker-compose.prod.yml compose.prod.yml
docker compose -f compose.prod.yml up -d
```

**From a clone (builds the images locally):**

```bash
git clone https://github.com/fabriziosalmi/secure-proxy-manager.git
cd secure-proxy-manager
cp .env.example .env
# Edit .env:
#   BASIC_AUTH_PASSWORD   required: 8 or more characters, not a common default
#   INTERNAL_ALERT_TOKEN  recommended: openssl rand -hex 32 (WAF alerts and WAF controls need it)
docker compose up -d --build
```

Then open <https://localhost:8443> (or `https://<host>`), accept the
self-signed certificate and sign in with the credentials from `.env`. On the
first sign-in a short setup wizard offers a starting configuration.

Check that it works:

```bash
docker compose ps                                # all services healthy
curl -sk https://localhost:8443/api/health       # {"status":"healthy",...}
curl -x http://localhost:3128 -I http://example.com
```

To send a device through the proxy, set its HTTP and HTTPS proxy to
`<host>:3128`, or open `http://<host>/setup` on the device: that page needs no
sign-in and has per-platform instructions, the PAC file and, with SSL
inspection on, the CA certificate with its fingerprint. The dashboard shows
the same under Settings > Overview > Connect a device. The proxy accepts clients from private IPv4
ranges, IPv6 unique-local and link-local addresses and localhost; add other
sources with `GUI_IP_WHITELIST`.

## Ports

| Host port | Service | Notes |
|---|---|---|
| 443, 8443 | `web` (HTTPS) | The UI and the API under `/api/` |
| 80, 8011 | `web` (HTTP) | Redirects to `https://<host>:8443`, except `/health`, `/wpad.dat`, `/ca.crt` and `/.well-known/acme-challenge/` |
| 3128 | `proxy` | Bound to `PROXY_BIND_IP` (default `0.0.0.0`) |
| 127.0.0.1:5001 | `backend` | Reachable from the host only |

All of them must be free before the stack starts. A web server already on port
80 is the common clash: the `web` container cannot bind and the stack looks
slow to come up. `install.sh` checks the published ports first and names the
process holding one; free it, change the host side of the mapping, or set
`SKIP_PORT_CHECK=1` to continue anyway.

## What it does

- **Lists.** Blocked IPs, Blocked domains, IP exceptions and Domain exceptions,
  managed on the Blacklists page or through the API. All four take pasted
  lists; the blocked lists also import from a URL, a curated list or (IPs) a
  country's address blocks. Every entry records the source that added it, so
  an import or a paste can be removed as a whole. A domain exception takes the
  same name off Blocked domains however it is written there (`name`,
  `*.name`, `.name`, any case). With Refresh imported lists on, every list
  imported from a URL is downloaded again on a schedule and synced: what is
  new is added, what the feed dropped is removed, unless another list still
  names it; a feed that cannot be downloaded, or comes back with fewer than
  half of its entries, keeps them. [Lists guide](https://github.com/fabriziosalmi/secure-proxy-manager/blob/main/docs/guide/blacklists.md).
- **DNS sinkhole.** dnsmasq answers `0.0.0.0` and `::` for every blocked
  domain, and Squid also denies those names itself while the list has at most
  `SPM_SQUID_DOMAIN_ACL_MAX` (250,000) entries.
- **Direct-IP and destination rules.** Squid always denies the IP blacklist and
  URLs that address a public IP directly; IP exceptions and LAN destinations
  (`10.0.0.0/8`, `192.168.0.0/16`) are exempt from the direct-IP rule.
- **Default-deny egress (off by default).** With Settings > Filtering > Only
  allowlisted destinations on, clients reach only the entries on the
  Default-deny allowlist page, LAN destinations and IP exceptions.
- **WAF.** 179 request rules in 22 categories and 5 response rules in 2
  categories (counted in `waf-go/internal/engine/rules.go`), six behavioural
  heuristics, anomaly scoring with a block threshold of 10, and runtime toggles
  per category, followed by the OWASP Core Rule Set at paranoia level 1 on
  every request it can read (`WAF_ENGINE=legacy` turns the Core Rule Set off).
  Data leak, financial data and cloud secret rules alert without blocking by
  default. It blocks responses with executable content types and fails
  closed by default (`WAF_FAIL_OPEN=0`).

[Cut here. The rest is in the README at the source.]
