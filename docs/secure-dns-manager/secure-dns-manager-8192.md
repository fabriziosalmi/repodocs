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

```sh
git clone https://github.com/fabriziosalmi/secure-dns-manager.git
cd secure-dns-manager

cp .env.example .env
openssl rand -hex 32  # set as POSTGRES_PASSWORD (bootstrap superuser, db-init only)
openssl rand -hex 32  # set as RDNS_MIGRATE_PASSWORD (schema owner rdns_migrate)
openssl rand -hex 32  # set as RDNS_APP_PASSWORD (serving role rdns_app)
openssl rand -hex 32  # set as RDNS_API_TOKEN

docker compose up --build -d
dig @127.0.0.1 example.com
```

Open [http://127.0.0.1:8081](http://127.0.0.1:8081) and sign in with `RDNS_API_TOKEN`.

The Compose file binds DNS to `127.0.0.1:53` and the UI to `127.0.0.1:8081`, and does not publish the API port. Docker forwards host traffic through the Compose gateway address, which [`deploy/rdns.toml`](https://github.com/fabriziosalmi/secure-dns-manager/blob/main/deploy/rdns.toml) allows to recurse. Publishing port 53 on other interfaces without narrowing that ACL, or without `server.mode = "authoritative"`, makes an open resolver.

Helm, release archives, systemd, FreeBSD and source builds are in the [installation guide](https://fabriziosalmi.github.io/secure-dns-manager/install).

## Limits

- Transfers, NOTIFY and RFC 2136 updates answer `NOTIMP` until `[authoritative.transfer]` is enabled.
- Online DNSSEC signing is opt-in per zone, with Ed25519 (algorithm 15), ECDSA P-256 (algorithm 13) or RSA/SHA-256 (algorithm 8). There is no HSM or PKCS#11 support.
- Automatic rollover of DNSSEC trust anchors (RFC 5011) is off until `dnssec_trust_anchor_state_file` is set. See [RFC conformance](https://fabriziosalmi.github.io/secure-dns-manager/RFC_COMPLIANCE).
- Class IN only. RPZ matches QNAME triggers only. One encrypted forwarder transport at a time.
- Two roles, `admin` and `readonly`, with optional per-zone token scope. Import accepts the JSON export format and BIND zone files without `$INCLUDE` or `$GENERATE`.
- Linux confinement is Landlock (kernel 5.13 and later) with no seccomp filter; FreeBSD uses Capsicum; macOS has no sandbox.

## Documentation

| Topic | Page |
| --- | --- |
| Install and configure | [Installation](https://fabriziosalmi.github.io/secure-dns-manager/install) · [Configuration examples](https://fabriziosalmi.github.io/secure-dns-manager/use-cases) · [Features and limits](https://fabriziosalmi.github.io/secure-dns-manager/features) |
| Operate | [Operations](https://fabriziosalmi.github.io/secure-dns-manager/operations) · [Backup and restore](https://fabriziosalmi.github.io/secure-dns-manager/backup-restore) · [TLS certificates](https://fabriziosalmi.github.io/secure-dns-manager/certmate-integration) |
| Reference | [Management API](https://fabriziosalmi.github.io/secure-dns-manager/api) · [Record types](https://fabriziosalmi.github.io/secure-dns-manager/RECORD_TYPE_SUPPORT) · [RFC conformance](https://fabriziosalmi.github.io/secure-dns-manager/RFC_COMPLIANCE) · [OpenAPI contract](https://github.com/fabriziosalmi/secure-dns-manager/blob/main/spec/openapi/api-v1.openapi.json) · [MCP adapter](https://github.com/fabriziosalmi/secure-dns-manager/blob/main/mcp/README.md) |
| Project | [Benchmarks](https://fabriziosalmi.github.io/secure-dns-manager/benchmarks) · [Changelog](https://github.com/fabriziosalmi/secure-dns-manager/blob/main/CHANGELOG.md) · [Security policy](https://github.com/fabriziosalmi/secure-dns-manager/blob/main/SECURITY.md) · [Specifications](https://github.com/fabriziosalmi/secure-dns-manager/blob/main/SPECS.md) and [requirement ledger](https://github.com/fabriziosalmi/secure-dns-manager/blob/main/spec/requirements.toml) |
| Evidence records | [Release evidence](https://github.com/fabriziosalmi/secure-dns-manager/blob/main/spec/evidence/RELEASE_EVIDENCE.md) · [DNSSEC requirement reconciliation](https://github.com/fabriziosalmi/secure-dns-manager/blob/main/spec/evidence/DNSSEC_REQUIREMENT_RECONCILIATION.md) · [VAL-001 walkthrough](https://github.com/fabriziosalmi/secure-dns-manager/blob/main/spec/evidence/val-001-walkthrough.md) · [Conformance waves](https://github.com/fabriziosalmi/secure-dns-manager/blob/main/spec/evidence/conformance-waves.md) |

## Lineage and license

Secure DNS Manager is derived from the MIT-licensed [rDNS](https://github.com/ZerosAndOnesLLC/rDNS) project and keeps its binary names, `rdns`, `rdns-control` and `rdns-admin`, for operational compatibility.

Licensed under the [MIT License](https://github.com/fabriziosalmi/secure-dns-manager/blob/main/LICENSE).
