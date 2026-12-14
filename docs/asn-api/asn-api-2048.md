# asn-api

ASN intelligence system

- Source: https://github.com/fabriziosalmi/asn-api
- Site: https://fabriziosalmi.github.io/asn-api/
- Language: Python
- License: MIT
- Topics: api, asn, bgp, fastapi, ip-lookup, network-security, python, threat-intelligence

# ASN Risk Intelligence Platform

> **Real-time trust scoring for Internet Autonomous Systems using BGP telemetry, threat intelligence, and network topology analysis**

## Overview

The ASN Risk Intelligence Platform assesses the security and stability risk of Autonomous Systems (ASNs) on the Internet. By combining real-time BGP routing data, threat intelligence feeds, and network topology analysis, it generates risk scores (0-100) that help organizations make informed decisions about network trust.

**Key Capabilities:**
- **Real-time BGP Analysis** - Ingest live BGP updates from RIPE RIS streams
- **Multi-source Threat Intelligence** - Correlate the Spamhaus DROP and CINS Army feeds
- **Scoring Engine** - 16 signal fields across four categories, evaluated by 18 scoring rules (not every field is populated yet)
- **Historical Tracking** - Score history with trend analysis and pagination (query window up to 365 days)
- **Topology Analysis** - Upstream/downstream risk assessment and peer pressure analysis
- **Operational Tooling** - Async API with two-tier caching, per-IP rate limiting, structured logging, and monitoring

## Quick Start

### Prerequisites
- Docker 20.10+ and Docker Compose v2+
- 8GB RAM minimum (16GB recommended)
- 50GB disk space for time-series data

### Launch the Platform

```bash
git clone https://github.com/fabriziosalmi/asn-api.git
cd asn-api

# Configure environment: writes .env with generated passwords and keys
./scripts/generate-secrets.sh

# Start all services
docker-compose up --build
```

Wait 2-3 minutes for initial data ingestion and database initialization. Then access:

| Service | URL | Credentials |
|---------|-----|-------------|
| API Documentation | http://localhost/api/docs | API Key from `.env` |
| Grafana Dashboards | http://localhost/dashboard/ | admin / `$GRAFANA_ADMIN_PASSWORD` |
| VitePress Docs | http://localhost:5173 | (from docs/ dir) |

## Architecture

### System Design

```
Internet ─────────────────────────────────────────────────────────────
  │                                                                  │
  ▼ HTTP                                                             ▼ WebSocket
Nginx (80) ──► api (8000) ──► PostgreSQL (State)         ws://host/api/v1/stream
  │                │                                                  │
  └──► Grafana    └──► Redis L2 Cache ◄────── engine (Worker)        │
        (3000)         Redis Pub/Sub ─────────────────────────────────┘
                             │
BGP Stream ──► ingestor ──► ClickHouse (History) ◄── engine
               + Threat feeds
```

### Technology Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **API Gateway** | FastAPI + async Redis | REST API with validated config (Pydantic Settings) |
| **Task Queue** | Celery + Redis | Asynchronous scoring with correlation ID tracing |
| **State Database** | PostgreSQL 15 | Current scores, metadata, signals (with Alembic migrations) |
| **Time-Series DB** | ClickHouse | High-volume BGP events with TTL retention policies |
| **Caching Layer** | Redis 7 | API response caching, atomic rate limiting (Lua) |
| **Visualization** | Grafana | Real-time dashboards and monitoring |
| **Documentation** | VitePress | Interactive API documentation |

## API Reference

### Authentication

All API endpoints require an API key passed via the `X-API-Key` header.

### Endpoints (v1)

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/v1/asn/{asn}` | Detailed risk score card |
| `GET` | `/v1/asn/{asn}/history?days=30&offset=0&limit=200` | Paginated score history |
| `GET` | `/v1/asn/{asn}/upstreams` | Upstream risk analysis |
| `GET` | `/v1/asn/{asn}/peeringdb` | PeeringDB metadata (cached 24h) |
| `GET` | `/v1/tools/compare?asn_a=X&asn_b=Y` | Side-by-side ASN comparison |
| `GET` | `/v1/tools/domain-risk?domain=X` | Resolve domain → ASN → risk score |
| `POST` | `/v1/tools/bulk-risk-check` | Bulk analysis (max 1000 ASNs) |
| `POST` | `/v1/whitelist` | Add ASN to whitelist |
| `GET` | `/feeds/edl` | Firewall EDL feed (plain text, requires `X-API-Key`) |
| `WebSocket` | `/v1/stream` | Real-time score update firehose (auth via `X-API-Key` header, or the `x-api-key` subprotocol from browsers) |
| `GET` | `/health` | Health check (no auth) |
| `GET` | `/api/docs` | Swagger UI |
| `GET` | `/api/redoc` | ReDoc |

Legacy routes without `/v1/` prefix are supported for backward compatibility but hidden from docs.

### Example

```bash
# Get ASN risk score
curl -H "X-API-Key: $API_KEY" http://localhost/api/v1/asn/15169

# Paginated history (last 7 days, 50 records)
curl -H "X-API-Key: $API_KEY" "http://localhost/api/v1/asn/15169/history?days=7&limit=50"

# Bulk analysis
curl -X POST -H "X-API-Key: $API_KEY" -H "Content-Type: application/json" \
  -d '{"asns": [15169, 13335, 3356]}' http://localhost/api/v1/tools/bulk-risk-check

# Compare two ASNs side-by-side
curl -H "X-API-Key: $API_KEY" "http://localhost/api/v1/tools/compare?asn_a=15169&asn_b=3356"

# Resolve domain → ASN → infrastructure risk
curl -H "X-API-Key: $API_KEY" "http://localhost/api/v1/tools/domain-risk?domain=suspicious.example.com"

# PeeringDB metadata for an ASN
curl -H "X-API-Key: $API_KEY" http://localhost/api/v1/asn/15169/peeringdb

# Firewall EDL feed (requires X-API-Key, plain-text ASN list)
curl -H "X-API-Key: $API_KEY" http://localhost/api/feeds/edl
curl -H "X-API-Key: $API_KEY" "http://localhost/api/feeds/edl?max_score=49"  # CRITICAL only

# Real-time score stream (WebSocket) — key sent as a handshake header
wscat -H "X-API-Key: $API_KEY" -c "ws://localhost/api/v1/stream"
```

### Response Headers

Every response includes:

| Header | Description |
|--------|-------------|
| `X-Trace-ID` | Distributed tracing correlation ID |
| `X-RateLimit-Limit` | Rate limit ceiling |
| `X-RateLimit-Remaining` | Remaining requests in window |
| `X-RateLimit-Reset` | Window reset timestamp |
| `X-Response-Time` | Server processing time |
| `ETag` | Stable SHA256-based cache validation |

### Error Responses

All errors use a structured envelope:

```json
{
  "error": "ASN not found or not yet scored",
  "code": "HTTP_404",
  "request_id": "1711700400-a1b2c3d4"
}
```

### Input Validation

- ASN range: 1 - 4,294,967,295 (32-bit)
- History days: 1 - 365
- Bulk check: max 1000 ASNs per request
- Whitelist reason: 1 - 500 characters

## Scoring Methodology

Every ASN starts at 100. The engine applies 18 additive rules (17 penalties, 1 bonus) and clamps the result to 0-100 — there is no weighted average across categories. Each rule is attributed to a `hygiene`, `threat`, or `stability` sub-score (`breakdown`), and each sub-score is `100 + its net penalty`, clamped to 0-100.

### Signal Breakdown

**Routing Hygiene**
- RPKI Invalid ROA status >1% of routes (-20 points)
- Valley-free violation / route leaks (-20 points)
- Bogon/reserved prefix advertisements (-10 points)
- Prefix de-aggregation / fragmentation >50 (-10 points)
- Stub ASN acting as transit (-10 points)
- Zombie ASN: active registration, zero routes (-15 points)

**Threat Intelligence**
- Spamhaus DROP/EDROP listing (-30 points)
- High spam emission rate (-15 points)
- Prefixes containing hosts on the CINS Army list (-10 each, cap -30)
- Threat recidivism over 30 days (-10 points)
- WHOIS entropy (generated names) (-10 points)

**Network Stability** (includes topology/forensic penalties)
- Upstream churn >2 providers/90d (-25 points)
- Predictive instability (statistical analysis) (-15 points)
- Bad neighborhood (low-scoring

[Cut here. The rest is in the README at the source.]
