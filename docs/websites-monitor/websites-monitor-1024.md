# websites-monitor

Websites monitoring via GitHub Actions/API (expiration, security, performances, privacy, SEO)

- Source: https://github.com/fabriziosalmi/websites-monitor
- Site: https://fabriziosalmi.github.io/websites-monitor/
- Language: Python
- License: MIT
- Topics: certificate-monitoring, content-security-policy, domain-expiration, github-actions, headers-checker, headers-security, monitoring, pagespeed, pagespeed-insights, pagespeed-insights-api, performance, performance-analysis, performance-metrics, performance-monitoring, performance-testing, ssl-expiry, website, website-monitor, website-monitoring, websites

# Website Monitor

Website Monitor runs 53 checks against a website: TLS, security headers, performance, SEO, DNS, privacy and accessibility. It has a web UI, a REST API, a command line, an MCP server for AI assistants, and a scheduler that writes a Markdown report for a list of sites.

## Contents

- Quick start
- Web UI
- Verdicts
- Checks
- Interfaces
- REST API
- Command line
- MCP server
- Architecture
- Scheduled reports
- Configuration
- Development

## Quick start

With Docker Compose:

```bash
git clone https://github.com/fabriziosalmi/websites-monitor.git
cd websites-monitor
cp .env.example .env        # optional keys, address and port
docker compose up -d --build
```

Open http://127.0.0.1:8000/ for the web UI. The API answers on the same port; its interactive reference is at http://127.0.0.1:8000/api/docs.

Compose starts two containers, each limited to 256 MB of memory:

- `website-monitor-api`: the REST API and the web UI.
- `website-monitor-scheduler`: runs every check against the sites in `config.yaml` every `MONITOR_INTERVAL` seconds and writes `reports/report.md`.

By default the port is published on 127.0.0.1 only. To reach it from other machines, set `WM_BIND_ADDRESS` (an address of the host, or `0.0.0.0`) and `WM_PORT` in `.env`.

The API has no authentication, and its checks send requests to whatever host they are given, including hosts on your internal network. Publish it only on a trusted network or behind an authenticating reverse proxy; see [SECURITY.md](https://github.com/fabriziosalmi/websites-monitor/blob/main/SECURITY.md).

Without Docker, with Python 3.11:

```bash
pip install -r requirements.txt
python api.py               # API and web UI on http://127.0.0.1:8000/
python main.py              # one run over config.yaml, writes report.md
```

## Web UI

The web UI is a static page in `docs/`, served by the API under `/docs/` (`/` redirects there).

- **New scan**: a domain or URL (only the host is used) and the checks to run, all 53 by default.
- **Results**: each check runs as its own request, four at a time, so results appear as they finish. The page shows the pass rate, the number of failed checks, warnings and checks without a verdict, a breakdown per category, and the list of checks with filters and search. A single check can be run again, and the `curl` command for it copied. Results export to CSV and JSON.
- **History**: the last 20 scans, kept in the browser's local storage.
- **Check catalog**: every check with its ID, category and description.
- **Settings**: the API address, the timeout per check, how many checks run in parallel, an optional PageSpeed key (kept in memory for the current tab only), the theme (light, dark or system) and the language.

The interface is in English and Italian. By default it follows the browser's language; Settings can fix it to either. The text the checks return, such as `50 days left` or an error message, comes from the API and stays in English.

The same page is published on GitHub Pages at https://fabriziosalmi.github.io/websites-monitor/. There it has no API behind it: set the address of a running API in Settings. A page served over HTTPS can only call an API served over HTTPS.

## Verdicts

Every check returns a verdict, sometimes followed by a detail in parentheses, such as `(50 days left)`.

[Cut here. The rest is in the README at the source.]
