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

[Cut here. The rest is in the README at the source.]
