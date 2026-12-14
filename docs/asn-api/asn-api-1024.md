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

[Cut here. The rest is in the README at the source.]
