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
- Rule rollback requires SSH access to nginx

[Cut here. The rest is in the README at the source.]
