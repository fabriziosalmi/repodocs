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
- **Custom WAF Rules** — create or update rules in the zone's

[Cut here. The rest is in the README at the source.]
