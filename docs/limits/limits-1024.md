# limits

Automated rate limits implementation for web servers

- Source: https://github.com/fabriziosalmi/limits
- Language: Python
- License: MIT
- Topics: apache, caddy, caddyserver, haproxy, nginx, rate-limit, rate-limiting, traefik, waf, web-application-firewall, webserver

Python scripts that generate rate limiting configuration files for common web servers from a single `config.yaml` file. A GitHub Actions workflow runs these scripts daily and commits updated configs to the repository.

## Features

*   **Multi-Web Server Support:** Generates rate limiting configurations for Apache (mod_evasive), Nginx, Traefik, and HAProxy.
*   **Centralized Configuration:** Uses a single `config.yaml` file to define global and path-specific rate limits, as well as IP whitelisting/blacklisting.
*   **Automated Config Generation:** GitHub Actions runs the generation scripts daily and commits the resulting files to `rate_limit_rules/`.
*   **Limiting Strategies:** Supports limiting by IP address, User-Agent, or a named request header.
*   **Path-Specific Overrides:** Configure different rate limits for individual URL paths in addition to a global default.

## Supported Web Servers

*   **Nginx**
*   **Apache** (mod_evasive: one limit per client IP; per-path limits are not supported)
*   **Traefik**
*   **HAProxy**

> [!NOTE]
> If you use Caddy please check the [caddy-waf](https://github.com/fabriziosalmi/caddy-waf) project.

## Project Structure

```
limits/
├── rate_limit_rules/       # Generated rate limit config files
│   ├── nginx/              # Nginx rate limit configs
│   ├── apache/             # Apache rate limit configs (mod_evasive)
│   ├── traefik/            # Traefik rate limit configs
│   └── haproxy/            # HAProxy rate limit configs
├── import_apache_rate_limit.py
├── import_haproxy_rate_limit.py
├── import_nginx_rate_limit.py
├── import_traefik_rate_limit.py
├── ratelimit.py            # Loads and validates config.yaml
├── ratelimit2nginx.py      # Generates Nginx config
├── ratelimit2apache.py     # Generates Apache mod_evasive config
├── ratelimit2traefik.py    # Generates Traefik config
├── ratelimit2haproxy.py    # Generates HAProxy config
├── config.yaml             # Rate limit definitions
├── requirements.txt        # Python dependencies
├── CONTRIBUTING.md         # Contribution guidelines
├── CHANGELOG.md            # Project changelog
└── .github/workflows/      # GitHub Actions workflow for automated generation
    └── update_limits.py
```

## How It Works

### 1. Configuration

   *   The `config.yaml` file allows you to configure your desired rate limits, including global settings, path-specific settings, whitelists, blacklists and advanced options.

   ```yaml
   # config.yaml
    global:
      enabled: true
      requests_per_minute: 60
      burst: 20
      window: 1m
      limit_by: ip
      # limit_by_header: custom_header

    paths:
      /login:
        enabled: true
        requests_per_minute: 10
        burst: 5
        window: 1m
        limit_by: ip
      /api:
        enabled: true
        requests_per_minute: 120
        burst: 40
        window: 1m
        limit_by: ip
      '/search/(.*)':
        enabled: true
        requests_per_minute: 100
        burst: 20
        window: 1m
        limit_by: ip

    whitelist:
      enabled: false
      ips:
        - 192.168.1.10
        - 192.168.1.11/32
        - 2001:0db8::/32

    blacklist:
      enabled: false
      ips:
        - 192.168.1.20
        - 192.168.1.22/32

    advanced:
      log_level: info
   ```

### 2. Generation

*   The `ratelimit.py` script loads and validates the configurations from `config.yaml`.
*   `ratelimit2nginx.py` generates Nginx configuration
*   `ratelimit2apache.py` generates Apache mod_evasive configuration
*   `ratelimit2traefik.py` generates Traefik configuration
*   `ratelimit2haproxy.py` generates HAProxy

[Cut here. The rest is in the README at the source.]
