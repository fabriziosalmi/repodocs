# cf-box

cf-box is a set of Python tools to play with API and multiple Cloudflare accounts.

- Source: https://github.com/fabriziosalmi/cf-box
- Language: Python
- License: AGPL-3.0
- Topics: allowlist, blacklist, cloudflare, cloudflare-api, denylist, ip, ip-ranges, lists, python, rules, waf, whitelist

# cf-box: Cloudflare Management Toolkit

`cf-box` is a comprehensive, production-ready suite of Python tools designed to streamline and automate interactions with the Cloudflare API, enabling efficient management of multiple Cloudflare accounts and their associated resources.

## Features

*   **Account report (`cf-ip-manager`):** List the Cloudflare accounts your token can see, in a Markdown report. Despite its name it does not synchronize IP lists. [Link](https://github.com/fabriziosalmi/cf-box/blob/main/ip_list_manager.md)
*   **Data Export:** Export detailed data from all your Cloudflare accounts, including zones and DNS records, to various formats (JSON, CSV, Excel, PDF). [Link](https://github.com/fabriziosalmi/cf-box/blob/main/data_export.md)
*   **Analytics Export:** Fetch and export aggregated analytics data from Cloudflare using GraphQL
*   **Async/Await Support:** Modern async architecture using aiohttp for improved performance
*   **Structured Logging:** Professional logging with structlog for better observability
*   **Type Safety:** Pydantic models for API response validation
*   **SQLAlchemy Integration:** Secure database operations with parameterized queries

## Installation

### From Source

```bash
git clone https://github.com/fabriziosalmi/cf-box.git
cd cf-box
pip install -e ".[dev]"
```

### Using Docker

```bash
docker build -t cf-box .
docker run -e CLOUDFLARE_API_TOKEN=your_token cf-box
```

Or using Docker Compose:

```bash
docker-compose up cf-data-export
```

## Quick Start

1. Set your Cloudflare API token:

```bash
export CLOUDFLARE_API_TOKEN=your_api_token_here
```

2. Configure `config.yaml` with your settings

3. Run the tools:

[Cut here. The rest is in the README at the source.]
