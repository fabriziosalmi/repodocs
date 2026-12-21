# secure-dns-manager

Secure DNS Manager (rDNS): authoritative and recursive DNS server in Rust with REST, CLI, MCP, and React UI

- Source: https://github.com/fabriziosalmi/secure-dns-manager
- Site: https://fabriziosalmi.github.io/secure-dns-manager/
- Language: Rust
- License: MIT

**Authoritative and recursive DNS server in Rust, managed through one REST API**

Zones in files or PostgreSQL. REST API, CLI, MCP adapter and web UI. Hash-chained audit log. Releases with SLSA build provenance. MIT licensed.

[Documentation](https://fabriziosalmi.github.io/secure-dns-manager/) ·
Quick start ·
Limits ·
[Security policy](https://github.com/fabriziosalmi/secure-dns-manager/blob/main/SECURITY.md)

## What it is

`rdns` serves zones from RFC 1035 files or PostgreSQL and resolves iteratively or through forwarders over UDP, TCP, DoT, DoH and DoQ, with DNSSEC validation and opt-in online signing. The `rdns-admin` CLI, the MCP adapter and the React web UI all use the same authenticated REST API, and every committed change writes a row to a SHA-256 hash-chained audit log in the same PostgreSQL transaction.

The documentation site is the reference: [fabriziosalmi.github.io/secure-dns-manager](https://fabriziosalmi.github.io/secure-dns-manager/).

## Quick start

Docker Compose runs PostgreSQL, `rdns` and the web UI. Create `.env` with four separate random secrets and never commit it. The stack runs `deploy/db-init.sql` and `rdns --migrate-only` as one-shot services before the server, which connects as the least-privilege role `rdns_app` (see [database roles](https://github.com/fabriziosalmi/secure-dns-manager/blob/main/docs/operations.md#database-roles-and-migrations)).

[Cut here. The rest is in the README at the source.]
