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

[Cut here. The rest is in the README at the source.]
