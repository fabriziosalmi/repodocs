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

[Cut here. The rest is in the README at the source.]
