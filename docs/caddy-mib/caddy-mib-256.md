# caddy-mib

Track and ban client IPs generating repetitive errors on Caddy

- Source: https://github.com/fabriziosalmi/caddy-mib
- Language: Go
- License: AGPL-3.0
- Topics: caddy, ip-ban, middleware, rate-limiting, security, waf

# Caddy MIB - Middleware IP Ban for Caddy

## Overview
**Caddy MIB (Middleware IP Ban)** is a powerful and flexible custom Caddy HTTP middleware designed to safeguard your web applications by proactively tracking client IP addresses exhibiting repetitive error patterns (e.g., `404 Not Found`, `500 Internal Server Error`). Upon exceeding a configurable error threshold, Caddy MIB temporarily bans the offending IP, effectively mitigating brute-force attacks, preventing abuse of non-existent resources, and limiting other forms of malicious activity. This middleware is an essential tool for any security-conscious web administrator using Caddy.

## Key Features
*   **Error Code Tracking**: Monitor specific HTTP error codes (e.g.

[Cut here. The rest is in the README at the source.]
