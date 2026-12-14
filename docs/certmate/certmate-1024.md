# certmate

Self-hosted control plane for TLS certificates, ready for 47-day certificates: issue, renew, discover, inventory and deploy them, and serve ACME for internal names and IPv4 addresses

- Source: https://github.com/fabriziosalmi/certmate
- Site: https://www.certmate.org/
- Language: Python
- License: MIT
- Topics: acme, acme-server, automation, certificate-discovery, certificate-inventory, certificate-lifecycle-management, certificate-management, certificate-renewal, certificate-revocation-lists, certification-authority, docker, ip-certificates, lets-encrypt, mtls, nis2, private-ca, short-lived-certificates, ssl-certificates, ssl-management, tls-certificates

**The self-hosted control plane for your TLS certificates, ready for 47-day certificates.**

CertMate issues and renews certificates, finds the ones you did not issue, keeps
one inventory of what is served where, who issued it and when it expires, and
deploys each renewed certificate to where it is served. It runs on your own
infrastructure, with a web interface, a REST API, a CLI and an MCP server for AI
agents.

Quick start • Documentation • [Live demo](https://demo.certmate.org) • [Video guide](https://www.youtube.com/playlist?list=PLM-wnWN4g5XA) • [API reference](https://github.com/fabriziosalmi/certmate/blob/main/docs/api.md)

## Ready for 47-day certificates

Publicly trusted certificates are getting shorter: 200 days at most since
15 March 2026, 100 days from 15 March 2027, and 47 days from 15 March 2029
(CA/Browser Forum ballot SC-081). At that pace a renewal nobody watches is an
outage waiting for a date. CertMate is built for it:

- **One renewal rule for every lifetime.** Each certificate says when it renews
  (`renews_at`), and the CA can move that date through ARI, its renewal
  information. See [when a certificate renews](https://github.com/fabriziosalmi/certmate/blob/main/docs/guide.md#when-a-certificate-renews).
- **Short certificates today.** Ask Let's Encrypt for its 45-day or 160-hour
  [ACME profiles](https://github.com/fabriziosalmi/certmate/blob/main/docs/api.md#acme-profiles) now, rather than in 2029, and for
  a certificate for a public IPv4 address, which it issues only in the
  160-hour one ([IP-address certificates](https://github.com/fabriziosalmi/certmate/blob/main/docs/api.md#ip-address-certificates)).
- **Short inside too.** The [ACME server](https://github.com/fabriziosalmi/certmate/blob/main/docs/acme-server.md) gives internal
  names 45-day certificates by default, and suggests through ARI when each one
  should renew.
- **Renewed is not done.** [Deploy hooks](https://github.com/fabriziosalmi/certmate/blob/main/docs/deploy-hooks.md) and
  [webhooks](https://github.com/fabriziosalmi/certmate/blob/main/docs/webhooks.md) put the new certificate where it is served, and
  [deployment probes](https://github.com/fabriziosalmi/certmate/blob/main/docs/probes.en.md) check that it is.
- **No certificate left behind.** [Discovery](https://github.com/fabriziosalmi/certmate/blob/main/docs/discovery-inventory.md) finds
  the certificates you did not issue, through probes and Certificate
  Transparency logs, and keeps them in one inventory.

## What it does

- **Issues** from Let's Encrypt, ZeroSSL, Google Trust Services, Actalis,
  DigiCert, Sectigo and SSL.com, or from a private CA of its own: wildcard and
  multi-name certificates, DNS-01 through 29 DNS providers, HTTP-01, DNS
  validation through an alias zone, or from a CSR whose key never leaves the
  device. One domain can hold two certificates, a public one and one from a
  private CA say, each under a name of its own
  ([create a certificate](https://github.com/fabriziosalmi/certmate/blob/main/docs/api.md#create-a-certificate)).

[Cut here. The rest is in the README at the source.]
