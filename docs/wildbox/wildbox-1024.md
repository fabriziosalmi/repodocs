# wildbox

An open-source security platform for the community. Unified SIEM, SOAR, WAF, and more in a single, self-hosted solution.

- Source: https://github.com/fabriziosalmi/wildbox
- Site: https://www.wildbox.io
- Language: Python
- License: MIT
- Topics: cspm, devsecops, docker, fastapi, incident-response, security, security-tools, self-hosted, siem, soar, threat-intelligence, vulnerability-management

Self-hosted, open-source security operations platform.

[Documentation](https://www.wildbox.io/docs.html) · Quick start · [Changelog](https://github.com/fabriziosalmi/wildbox/blob/main/CHANGELOG.md) · [Security policy](https://github.com/fabriziosalmi/wildbox/blob/main/SECURITY.md)

Wildbox runs threat intelligence, cloud posture checks, vulnerability tracking,
security tooling and automated response as a set of services behind one
authenticating gateway, on your own hardware, with your data staying there.

Wildbox is pre-1.0. Interfaces can change between minor releases; read
[UPGRADING.md](https://github.com/fabriziosalmi/wildbox/blob/main/UPGRADING.md) before moving to a new version.

## Capabilities

| Area | What it does | Service |
| :--- | :--- | :--- |
| Gateway | Single HTTPS entry point: authentication, per-IP and per-team rate limiting, routing | `open-security-gateway` |
| Identity | Users, teams, roles, API keys with scopes, JWT sessions with server-side revocation | `open-security-identity` |
| Security tools | 52 tools behind one API (DNS, TLS, email security, headers, ports, and more) | `open-security-tools` |
| Threat intelligence | Scheduled indicator collection and lookup. Collectors for seven public feeds; the default source is abuse.ch's Feodo Tracker, the one that needs no key | `open-security-data` |
| Cloud posture | 22 checks against live AWS accounts; GCP and Azure are not supported, and scans of them are refused | `open-security-cspm` |
| Vulnerabilities | Asset inventory, findings, risk-based prioritization, remediation tracking | `open-security-guardian` |
| Response | YAML playbooks executed as background jobs | `open-security-responder` |
| Endpoint telemetry | osquery-based telemetry from hosts running the sensor, sent through the gateway with a team member's API key and stored per team by the data service | `open-security-sensor` |
| Analysis | Threat-enrichment reports generated with Anthropic Claude | `open-security-agents` |
| Interface | Web dashboard | `open-security-dashboard` |

## Architecture

Every request from outside enters through the gateway. Backend services listen
on `127.0.0.1` only, PostgreSQL and Redis publish no port at all, and each
backend except identity rejects requests that do not carry the gateway's
proof-of-origin secret. Identity validates tokens itself, and the gateway
sends the secret only on requests it has authenticated.

```mermaid
flowchart LR
    client[Browser / API client / sensor] -->|HTTPS 443| gateway[Gateway<br/>OpenResty]
    gateway --> identity[Identity]
    gateway --> tools[Tools]
    gateway --> data[Data]
    gateway --> cspm[CSPM]
    gateway --> guardian[Guardian]
    gateway --> responder[Responder]
    gateway --> agents[Agents]
    gateway --> dashboard[Dashboard]
    identity --> pg[(PostgreSQL 15)]
    data --> pg
    guardian --> pg
    identity --> redis[(Redis 7)]
    tools --> redis
    cspm --> redis
    cspmWorker[CSPM worker] --> redis
    guardian --> redis
    responder --> redis
    agents --> redis
    agents --> claude[Anthropic API]
    cspmWorker --> clouds[AWS APIs]
    data --> feeds[Public threat feeds]
```

## Quick start

### Requirements

- Docker Engine 23.0 or later with the Compose plugin 2.24.4 or later
  (`docker compose`; see the [deployment guide](https://www.wildbox.io/guides/deployment/#1-server-requirements)
  for why)
- 8 GB of RAM (16 GB recommended), 20 GB of free disk
- Linux, macOS, or Windows with WSL 2

[Cut here. The rest is in the README at the source.]
