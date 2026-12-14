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
*   **Error Code Tracking**: Monitor specific HTTP error codes (e.g., 404, 500).
*   **Configurable Error Limits**: Set max errors per IP before banning.
*   **Flexible Ban Times**: Use human-readable formats (e.g., 5s, 10m, 1h).
*   **Exponential Ban Increase**: Ban duration grows for repeat offenders.
*   **Sliding Window Error Tracking**: Reset error counts after a period of inactivity (optional).
*   **Trusted IP Whitelisting**: Exclude specific IPs or CIDRs from bans.
*   **Path-Specific Settings**: Tailor limits and bans per URL path.
*   **Custom Ban Messages**: Set custom response bodies and headers.
*   **Adjustable Ban Status Codes**: Choose between 403 or 429 for banned IPs.
*   **Detailed Logging**: Track IP, error code, ban times, and request data.
*   **Automatic Ban Removal**: Bans are automatically lifted upon expiration.

## Requirements
- **Go 1.20 or later** - For building the custom Caddy module.
- **Caddy v2.9.0 or later** - The Caddy web server and its plugin framework.

## Table of Contents
- **Overview**: The core purpose of Caddy MIB.
- **Key Features**: A detailed breakdown of the middleware's functionalities.
- **Requirements**: Software dependencies for installation.
- **Installation**: Step-by-step instructions for building and including the module.
- **Configuration**: Options and examples for customizing Caddy MIB.
- **Usage**: Common use cases and scenarios.
- **Debugging**: Tips and strategies for troubleshooting issues.
- **License**: Legal information regarding the usage and distribution of the software.
- **Contributions**: How to participate in the development of Caddy MIB.
- **Support**: Ways to seek assistance and report issues.

## Installation

### 1. Build Caddy with the MIB Module
`xcaddy` fetches the module itself, so no clone is needed:

```bash
xcaddy build --with github.com/fabriziosalmi/caddy-mib
```

### 2. Or build from a local checkout
To build what is in a working tree, for example while changing the module:

```bash
git clone https://github.com/fabriziosalmi/caddy-mib.git
cd caddy-mib
xcaddy build --with github.com/fabriziosalmi/caddy-mib=./
```

### 3. Verify the Installation
Check that the module is compiled in:

```bash
./caddy list-modules | grep caddy_mib
```

You should see `http.handlers.caddy_mib`.

## Configuration

### Caddyfile Example
Here's a comprehensive example showcasing a range of options:

[Cut here. The rest is in the README at the source.]
