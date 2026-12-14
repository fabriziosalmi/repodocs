# nginx-waf-ai

Automatically detect threats and deploy WAF rules using machine learning

- Source: https://github.com/fabriziosalmi/nginx-waf-ai
- Language: HTML
- License: MIT
- Topics: automation, deployment, machine-learning, nginx, waf, web-application-firewall

A machine learning system for nginx Web Application Firewall (WAF) rule generation and deployment.

Quick Start • API Documentation • Architecture • Installation • Testing

## Overview

Nginx WAF AI analyzes HTTP traffic patterns, detects threats using machine learning, and generates protective WAF rules for nginx deployments. The system exposes a REST API, includes a web-based control panel, and ships with a CLI for common operations.

> **Note**: This project is early-stage. Several API endpoints are partial or incomplete. See [API.md](https://github.com/fabriziosalmi/nginx-waf-ai/blob/main/API.md) for the full implementation status.

### Features

- **Traffic Analysis** - Collects and parses HTTP request data from nginx nodes
- **ML-based Threat Detection** - Uses scikit-learn Isolation Forest (anomaly detection) and Random Forest (classification) models
- **WAF Rule Generation** - Converts ML predictions into nginx `deny`/`allow` rules
- **Multi-node Management** - Deploys rules to nginx nodes via SSH with configuration rollback on failure
- **REST API** - FastAPI server with JWT authentication and role-based access control
- **Control Panel** - Single-page HTML dashboard served via Docker
- **Monitoring** - Prometheus metrics endpoint; optional Grafana/Loki stack via Docker Compose

### Known Limitations

- `/auth/login` and `/auth/api-key` endpoints are currently commented out in the source; use the API directly with default credentials or create users via `/auth/users`
- Several endpoint stubs exist (see [API.md](https://github.com/fabriziosalmi/nginx-waf-ai/blob/main/API.md) for details)
- No WebSocket support
- No MLflow integration
- Rule rollback requires SSH access to nginx nodes

## Architecture

```mermaid
graph TB
    subgraph "Traffic Sources"
        N1[Nginx Node 1]
        N2[Nginx Node 2]
        N3[Nginx Node N...]
    end

    subgraph "WAF AI Core"
        TC[Traffic Collector]
        ML[ML Engine]
        RG[Rule Generator]
        API[FastAPI Server]
    end

    subgraph "Management Interface"
        CP[Control Panel]
    end

    subgraph "Storage & Cache"
        R[(Redis)]
        M[(Models)]
    end

    subgraph "Monitoring Stack"
        P[Prometheus]
        G[Grafana]
        L[Loki]
    end

    subgraph "Deployment"
        NM[Nginx Manager]
        SSH[SSH Deploy]
    end

    N1 --> TC
    N2 --> TC
    N3 --> TC

    TC --> ML
    ML --> RG
    RG --> NM
    NM --> SSH
    SSH --> N1
    SSH --> N2
    SSH --> N3

    API <--> TC
    API <--> ML
    API <--> RG
    API <--> NM

    CP --> API
    CP --> G
    CP --> P

    ML <--> R
    ML <--> M

    API --> P
    P --> G
    TC --> L
```

### Components

| Component | File | Description |
|-----------|------|-------------|
| Traffic Collector | `src/traffic_collector.py` | HTTP traffic ingestion and feature extraction |
| ML Engine | `src/ml_engine.py` | Threat detection using Isolation Forest and Random Forest |
| WAF Rule Generator | `src/waf_rule_generator.py` | Converts ML predictions into nginx rules |
| Nginx Manager | `src/nginx_manager.py` | SSH-based rule deployment to nginx nodes |
| API Server | `src/main.py` | FastAPI REST API with JWT auth and RBAC |
| Control Panel | `control-panel.html` / `docker/control-panel/` | Web interface for system management |

#### Traffic Collector (`src/traffic_collector.py`)

- Collects HTTP requests from nginx access logs or API endpoints
- Extracts security-relevant features: URL patterns, HTTP method, headers, payload size, time patterns, and suspicious pattern flags (SQL injection, XSS)
- Normalizes data for ML analysis

#### ML Engine (`src/ml_engine.py`)

- **Isolation Forest**: Unsupervised anomaly detection for unknown threats
- **Random Forest

[Cut here. The rest is in the README at the source.]
