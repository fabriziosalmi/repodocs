# rainlogs

Cloudflare log archiving for NIS2-compliant European businesses

- Source: https://github.com/fabriziosalmi/rainlogs
- Site: https://fabriziosalmi.github.io/rainlogs/
- Language: Go
- License: Apache-2.0
- Topics: archive, cloudflare, compliance, logpull-api, logs, nis2, nis2-compliance

    **Cloudflare log archiving for NIS2-compliant European businesses.**

RainLogs provides automated log collection, cryptographic verification, and long-term retention for Cloudflare zones. It is designed for EU-sovereign environments, storing data in S3-compatible object storage (Garage, Hetzner, Contabo) with WORM (Write Once, Read Many) integrity guarantees to meet NIS2 and GDPR requirements.

## Core Capabilities

### Compliance & Security
- **Data Integrity**: SHA-256 hash chaining ensures logs are tamper-evident. A CLI tool `rainlogs-verify` allows for independent auditing of the cryptographic chain.
- **Data Sovereignty**: Fully compatible with EU-based S3-compliant storage providers, ensuring no data exits the legal jurisdiction.
- **Retention Management**: Automated policies strictly enforce data retention periods (e.g., 395 days) to comply with GDPR storage limitation principles.
- **Access Control**: Role-Based Access Control (RBAC) separates administrative privileges from read-only access.

### Infrastructure & Reliability
- **Adaptive Collection**: Automatically selects the optimal retrieval method based on the Cloudflare plan level (Logpull, Instant Logs, or GraphQL).
- **Scalable Export**: Replaces Logpush for bulk export of large datasets to private S3 buckets.
- **Resilience**: Implements circuit breakers, exponential backoff, and automatic retries for robust operation against API failures.
- **High Availability**: Supports primary and secondary S3 storage providers with automatic failover.
- **Resource Management**: Configurable quotas per tenant to ensure fair resource allocation.
- **Observability**: Prometheus metrics and structured logging for system health monitoring.

## Integration

RainLogs aligns collection strategies with available Cloudflare plan features:

| Plan | Method | Data Type | Retention |
|---|---|---|---|
| **Enterprise** | Logpull API | Full Access Logs | Historical backfill (7 days) + Real-time |
| **Business** | Instant Logs | Full Access Logs | Real-time stream (WebSocket) |
| **Pro / Free** | Security Events | Security Events (WAF) | Blocked requests only |

## Rationale

| Challenge | RainLogs Implementation |
|-----------|-------------------------|
| **Limited Retention**: Cloudflare retains Logpull data for 7 days. | Archives logs for configurable periods (e.g., 13+ months) to meet legal mandates. |
| **Plan Restrictions**: Real-time export (Logpush) is Enterprise-only. | Unifies Logpull, Instant Logs, and WAF polling into a single archive workflow for all plans. |
| **Data Integrity**: Raw logs lack forensic verifiability. | Implements a continuous SHA-256 hash chain to detect unauthorized modification. |
| **Data Residency**: US-based storage poses compliance risks. | Enforces storage strictly on user-defined EU providers. |
| **Incident Reporting**: Compliance requires rapid data access. | Generates structured NDJSON archives indexable by time window. |

## Architecture

```mermaid
flowchart TD
    CF[Cloudflare<br/>Logpull / Instant / WAF] -->|HTTPS / WSS| Worker[rainlogs-worker<br/>Zone Scheduler + Task Processor]
    Redis[(Redis<br/>Asynq)] -.-> Worker
    Worker -->|Compress + SHA-256 + WORM chain| S3[S3-compatible EU Object Store<br/>Garage dev / Hetzner prod]
    
    subgraph Storage [Data Persistence]
        direction TB
        S3 -->|Metadata + Hash Chain| DB[(PostgreSQL<br/>Customers, Zones, Logs)]
    end

    DB -->|REST API| API[rainlogs-api<br/>Echo HTTP Server]
    
    User[User / Dashboard] -->|Bearer API Key / JWT| API
    
    style CF fill:#f9f,stroke:#333,stroke-width:2px
    style Worker fill:#bbf,stroke:#333,stroke-width:2px
    style S3 fill:#dfd,stroke:#333,stroke-width:2px
    style DB fill:#ff9,stroke:#333,stroke-width:2px
    style API fill:#bbf,stroke:#333,stroke-width:2px
```

### Key Components

| Component | Tech | Notes |
|-----------|------|-------|
| API server | Go 1.24 + Echo v4 | REST, API-key + JWT auth, per-customer rate limiting, security headers, Prometheus metrics |
| Worker | Go 1.24 + asynq | Pulls CF logs, stores WORM objects, verifies integrity |
| Queue | Redis 7 (asynq) | Reliable at-least-once delivery, retry with exponential backoff |
| Database | PostgreSQL 16 | Customers, zones, log jobs, WORM chain hashes |
| Object store | Garage / S3-compatible | EU-sovereign, partitioned by zone/date/hour, multi-provider failover |
| Integrity | SHA-256 + WORM hash chain | NIS2/forensic-grade tamper evidence |

### Engineering Standards

- **Idempotency**: Deterministic S3 keys prevent duplicate artifacts on job retries.
- **CQRS**: API and Worker services scale independently — reads vs writes.
- **Exponential Backoff with Jitter**: `asynq` handles transient Cloudflare failures automatically.
- **Hexagonal Architecture**: Core logic decoupled from DB, storage, and queue; easy to unit test.
- **Graceful Degradation**: Multi-provider S3 failover — if primary is unreachable, secondary providers are tried in order.
- **Dependency Injection**: All components wired explicitly at startup; no global state.
- **WORM Chain**: `ChainHash = SHA256(prevHash ∥ objectSHA256 ∥ jobID)` — tamper-evident, forensic-grade.
- **Graceful Shutdown**: SIGTERM drains connections cleanly, preventing data loss during rolling updates.

## Deployment

### Docker Compose

Deploys the complete stack including HTTPS termination, PostgreSQL, Redis, and S3 storage.

```bash
curl -fsSL https://raw.githubusercontent.com/fabriziosalmi/rainlogs/main/install.sh | bash
```

### Kubernetes

Production-ready manifests including Ingress, HPA, and External Secrets.

```bash
# Infrastructure
kubectl apply -f k8s/00-base.yaml
kubectl apply -f k8s/10-dependencies.yaml

# Application
kubectl apply -f k8s/20-app.yaml

# Ingress & Scaling
kubectl apply -f k8s/25-ingress.yaml
kubectl apply -f k8s/30-hpa.yaml
```

## Local Development

### Prerequisites

- Go 1.24+
- Docker & Docker Compose
- Make

### Setup

```bash
# 1. Initialize repository
git clone https://github.com/fabriziosalmi/rainlogs.git
cd rainlogs

# 2. Configure environment
cp .env.example .env
# Generate secrets
openssl rand -hex 32   # RAINLOGS_JWT_SECRET
openssl rand -hex 32   # RAINLOGS_KMS_KEY

# 3. Start services
make docker-up

# 4. Initialize storage
make garage-init
make garage-create-bucket

# 5. Apply schema
make migrate-up

# 6. Run application
make dev-api     # API Server (:8080)
make dev-worker  # Worker Process
```

## API

All authenticated endpoints require `Authorization: Bearer rl_<token>`.
See the [full API reference](https://github.com/fabriziosalmi/rainlogs/blob/main/docs/guide/api-reference.md) for request/response shapes.

[Cut here. The rest is in the README at the source.]
