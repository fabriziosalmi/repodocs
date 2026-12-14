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

[Cut here. The rest is in the README at the source.]
