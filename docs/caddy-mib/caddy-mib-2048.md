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

```caddyfile
{
    admin off # Disable the admin endpoint for production
    log {
        level debug  # Set log level for detailed debugging
        output stdout  # Output logs to the console
        format console # Use human-readable log format
    }
}

:8080 { # Listen on port 8080
    route {
        caddy_mib {
            error_codes 404 500 401  # Track 404, 500, and 401 errors
            max_error_count 10 # Allow up to 10 global errors
            ban_duration 5s # Base ban duration of 5 seconds
            ban_duration_multiplier 1.5 # Increase ban duration for repeat offenders
            error_count_timeout 1h # Reset error count after 1 hour of inactivity (optional)
            whitelist 127.0.0.1 ::1 192.168.1.0/24 # Whitelist local IPs and network
			log_request_headers  User-Agent X-Custom-Header  # Log specified request headers
            log_level debug  # Debug log level for this middleware
            ban_response_body "You have been temporarily blocked due to excessive errors. Please try again later." # Custom ban response message
            ban_status_code 429 # Use the 429 Too Many Requests status code

             cidr_bans 10.0.0.0/8  # CIDR to ban
			 # Custom response header example
            custom_response_header  "This is a custom message,Another message"


            per_path /login {
                error_codes 404  # Track only 404 errors on /login
                max_error_count 5  # Only allow 5 errors before banning
                ban_duration 10s # Ban duration of 10 seconds
                ban_duration_multiplier 2 # Exponential increase in /login ban duration
                error_count_timeout 15m # Reset after 15 minutes for /login (optional)
            }

            per_path /api {
                error_codes 404 500  # Track 404 and 500 errors on /api
                max_error_count 8  # Allow 8 errors before banning
                ban_duration 15s  # 15-second ban duration
                ban_duration_multiplier 1  # No exponential increase in /api ban duration
                error_count_timeout 30m # Reset after 30 minutes for /api (optional)
            }
        }

        handle {
            respond "Hello world!" 404  # Fallback response for unhandled routes
        }
    }
}
```

### Directive Options

-   **`error_codes`** _(Required)_:
    *   Specifies a space-separated list of HTTP error codes to be tracked for rate limiting.
    *   Example: `error_codes 404 500 401`
-   **`max_error_count`** _(Required)_:
    *   The maximum number of errors allowed from a single IP before initiating a ban.
    *   Example: `max_error_count 10`
-   **`ban_duration`** _(Required)_:
    *   The initial duration for which an IP address will be banned.
    *   Example: `ban_duration 5s` (5 seconds), `ban_duration 10m` (10 minutes), `ban_duration 1h` (1 hour)
-   **`ban_duration_multiplier`** _(Optional)_:
    *   A floating-point number to exponentially increase the ban duration upon each subsequent offense.
    *   Example: `ban_duration_multiplier 1.5`
    *   Defaults to `1.0` (no multiplier).
-   **`error_count_timeout`** _(Optional)_:
    *   Time window for counting errors. If the time between errors exceeds this duration, the error count resets to 1 (sliding window behavior).
    *   Useful for preventing permanent error accumulation and avoiding bans from occasional errors spread over long periods.
    *   Example: `error_count_timeout 1h` (1 hour), `error_count_timeout 30m` (30 minutes)
    *   Set to `0` or omit to disable (errors never expire - original behavior).
    *   Can be overridden per-path.
-  **`whitelist`** _(Optional)_:
    *   A space-separated list of IP addresses or CIDR ranges to exclude from being banned.
    *   Example: `whitelist 127.0.0.1 ::1 192.168.1.0/24`
-   **`log_level`** _(Optional)_:
    *   Sets the log level for the middleware.
    *   Supported values: `debug`, `info`, `warn`, `error`.
    *   Example: `log_level debug`
    *   Defaults to Caddy's global log level.
-   **`ban_response_body`** _(Optional)_:
    *   Custom message to display to blocked clients.
    *   Example: `ban_response_body "You have been blocked due to excessive errors."`
    *   If not set, an empty response body will be returned.
-  **`ban_status_code`** _(Optional)_:
    *   The HTTP status code returned for banned requests. Must be either 403 (Forbidden) or 429 (Too Many Requests).
    *   Example: `ban_status_code 429`
    *    Defaults to `403` (Forbidden).
-    **`cidr_bans`** _(Optional)_:
	*	A space-separated list of CIDR ranges to ban
	*	Example `cidr_bans 10.0.0.0/8 172.16.0.0/12`
- **`custom_response_header`** _(Optional)_:
	*    A comma-separated list of custom headers to add to the response, each header will have key as `X-Custom-MIB-Info`.

[Cut here. The rest is in the README at the source.]
