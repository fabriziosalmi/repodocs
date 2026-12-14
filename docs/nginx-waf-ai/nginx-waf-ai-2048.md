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
- **Random Forest Classifier**: Supervised classification for known attack types (SQL injection, XSS, brute force)
- Provides confidence scoring and threat categorization
- Supports incremental retraining with new data

#### WAF Rule Generator (`src/waf_rule_generator.py`)

- Generates IP blocking and URL pattern rules in nginx configuration syntax
- Manages rule lifecycle including expiration and cleanup

#### Nginx Manager (`src/nginx_manager.py`)

- Deploys rules to nginx nodes via SSH
- Backs up existing configuration before deployment
- Rolls back configuration on deployment or reload failure

## Installation

### Prerequisites

- Python 3.10+
- Docker and Docker Compose (for full stack deployment)
- Redis (required for API server)
- nginx nodes with SSH access (for rule deployment)

### Option 1: Docker Compose (recommended)

```bash
git clone https://github.com/fabriziosalmi/nginx-waf-ai.git
cd nginx-waf-ai

docker-compose up -d

# Verify services
docker-compose ps
```

Services started:

| Service | Port |
|---------|------|
| WAF AI API | 8000 |
| Control Panel | 8090 |
| Redis | 6379 |
| Prometheus | 9090 |
| Grafana | 3080 |
| Loki | 3100 |
| Nginx test node 1 | 8081 |
| Nginx test node 2 | 8082 |

### Option 2: Local development

```bash
git clone https://github.com/fabriziosalmi/nginx-waf-ai.git
cd nginx-waf-ai

python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

pip install -r requirements.txt

# Start Redis
redis-server

# Run the API server
python run_server.py
```

#### Environment variables

```bash
# API server
WAF_AI_HOST=0.0.0.0
WAF_AI_PORT=8000
WAF_AI_DEBUG=false

# Security
WAF_JWT_SECRET=your-256-bit-secret-key
WAF_ADMIN_PASSWORD=your-admin-password

# Redis
REDIS_URL=redis://localhost:6379

# ML model
WAF_AI_MODEL_PATH=models/waf_model.joblib
WAF_AI_THREAT_THRESHOLD=-0.5
WAF_AI_CONFIDENCE_THRESHOLD=0.8

# Nginx management
WAF_SSH_KEY_PATH=~/.ssh/nginx_key
WAF_NGINX_RELOAD_CMD=sudo systemctl reload nginx
```

See `.env.example` for a complete list of available settings.

#### Configuration files

Main configuration is in `config/waf_ai_config.json`. Example nginx node configuration in `config/nginx_nodes.json`:

```json
[
  {
    "node_id": "nginx-prod-1",
    "hostname": "web-server-1.example.com",
    "ssh_host": "10.0.1.10",
    "ssh_port": 22,
    "ssh_username": "nginx",
    "ssh_key_path": "~/.ssh/nginx_key",
    "nginx_config_path": "/etc/nginx/conf.d",
    "nginx_reload_command": "sudo systemctl reload nginx"
  }
]
```

## Quick Start

### Step 1: Start services

```bash
docker-compose up -d
curl http://localhost:8000/health
```

### Step 2: Train the ML model

```bash
# Using the API with sample data
curl -X POST "http://localhost:8000/api/training/start" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -d @data/sample_training_data.json

# Or using the CLI
python cli.py train \
  --training-data data/sample_training_data.json \
  --model-output models/waf_model.joblib
```

### Step 3: Add nginx nodes

```bash
curl -X POST "http://localhost:8000/api/nodes/add" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -d '{
    "node_id": "nginx-prod-1",
    "hostname": "web-server-1.example.com",
    "ssh_host": "10.0.1.10",
    "ssh_username": "nginx",
    "ssh_key_path": "~/.ssh/nginx_key",
    "nginx_config_path": "/etc/nginx/conf.d",
    "nginx_reload_command": "sudo systemctl reload nginx"
  }'
```

### Step 4: Start traffic collection and processing

```bash
# Start traffic collection
curl -X POST "http://localhost:8000/api/traffic/start-collection" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -d '["http://10.0.1.10:8080", "http://10.0.1.11:8080"]'

# Start real-time threat processing
curl -X POST "http://localhost:8000/api/processing/start" \
  -H "Authorization: Bearer YOUR_TOKEN"
```

[Cut here. The rest is in the README at the source.]
