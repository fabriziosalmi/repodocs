# wafcontrol

Cloudflare WAF Settings Automation using GitHub Actions

- Source: https://github.com/fabriziosalmi/wafcontrol
- Language: Python
- License: MIT
- Topics: cloudflare, cloudflare-api, cybersecurity, firewall-rules, rules, security, settings, waf, web-application-firewall, workflow, zones

WAFcontrol applies Cloudflare zone security settings and custom WAF rules across multiple domains using a YAML configuration file and the Cloudflare API. It is designed to run as a GitHub Actions workflow.

## What it does

The script `scripts/apply_cloudflare.py` reads `config/cloudflare.yaml`, validates the configuration, and calls Cloudflare's API to set the following per-zone settings:

- **Security Level** — `off`, `essentially_off`, `low`, `medium`, `high`, or `under_attack`
- **Browser Integrity Check** — `on` or `off`
- **Automatic HTTPS Rewrites** — `on` or `off`
- **Custom WAF Rules** — create or update rules in the zone's `http_request_firewall_custom` ruleset (actions: `block`, `challenge`, `allow`, `log`, `bypass`)

A `default` section in the config applies to all zones. Settings in a zone's own block override the defaults.

> **Note:** Custom WAF rules (rulesets) require a Cloudflare paid plan. Zone-level firewall settings (security level, browser integrity check, automatic HTTPS rewrites) are available on all plans.

## Prerequisites

- Python 3.10 or higher
- A Cloudflare API token with **Zone Settings: Edit** permission
- A GitHub repository secret named `CLOUDFLARE_API_TOKEN`

Install dependencies:

```bash
pip install pydantic requests PyYAML tenacity
```

## Configuration

Edit `config/cloudflare.yaml`. Settings defined under `default` apply to every zone unless overridden.

[Cut here. The rest is in the README at the source.]
