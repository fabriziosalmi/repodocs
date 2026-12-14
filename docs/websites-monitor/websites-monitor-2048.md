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

Every check returns a verdict, sometimes followed by a detail in parentheses, such as `(50 days left)`. The API returns the verdict as a coloured circle at the start of the `result` string:

| Symbol | Verdict | Meaning |
|---|---|---|
| U+1F7E2 green circle | Pass | The site meets the check. |
| U+1F7E1 yellow circle, U+1F7E0 orange circle | Warning | Partly met, or worth a look. |
| U+1F534 red circle | Fail | The site does not meet the check. |
| U+26AA white circle | No verdict | The check could not decide: an error, a timeout, a missing API key, or nothing to check. The detail says why when the check knows, for example `(no PageSpeed API key)`. |

The pass rate in the web UI is the share of passed checks among those with a verdict; checks without a verdict are left out.

## Checks

Some checks need a key to give a verdict; without it they return no verdict and name the key:

- `pagespeed_performances` needs `PAGESPEED_API_KEY`. The score is mapped onto Lighthouse's bands: 90 to 100 pass, 50 to 89 warning, 0 to 49 fail.
- `data_leakage` needs `GITHUB_TOKEN` (GitHub code search requires authentication).
- `accessibility` uses Lighthouse through the PageSpeed API, then the WAVE API if `WAVE_API_KEY` is set, and otherwise its own heuristics on the page HTML; a heuristic result is marked `(heuristic)`.
- `browser_compatibility` loads the page in Chrome and Firefox through Selenium. The Docker image ships no browser, so there it returns `(no browser available)`.
- `dns_blacklist` checks the IPv4 address the domain resolves to. Behind a CDN that is the CDN's address.

All 53 checks

**Security** (10)

| Check | ID | What it looks at |
|---|---|---|
| SSL certificate | `ssl_cert` | Validity and days to expiry |
| TLS cipher strength | `ssl_cipher_strength` | Negotiated cipher suite |
| Security headers | `security_headers` | CSP, X-Frame-Options and others |
| HSTS | `hsts` | Strict-Transport-Security header |
| XSS protection | `xss_protection` | X-XSS-Protection header |
| CORS policy | `cors_headers` | Cross-origin response headers |
| Mixed content | `mixed_content` | HTTP resources on HTTPS pages |
| Subresource integrity | `subresource_integrity` | SRI on external scripts and styles |
| Rate limiting | `rate_limiting` | Response to a burst of requests |
| Data leakage | `data_leakage` | Mentions in public GitHub code |

**Performance** (8)

| Check | ID | What it looks at |
|---|---|---|
| PageSpeed score | `pagespeed_performances` | Google PageSpeed Insights |
| Load time | `website_load_time` | Total time to load the page |
| Server response time | `server_response_time` | Time to first byte |
| Brotli compression | `brotli_compression` | Content-Encoding: br |
| Asset minification | `asset_minification` | CSS and JavaScript minified |
| CDN | `cdn` | Content delivery network in front |
| Redirect chains | `redirect_chains` | Number of hops to the final URL |
| HTTPS redirect | `redirects` | HTTP redirects to HTTPS |

**SEO and content** (9)

| Check | ID | What it looks at |
|---|---|---|
| Sitemap | `sitemap` | sitemap.xml present and valid |
| robots.txt | `robot_txt` | Present and well formed |
| Open Graph tags | `open_graph_protocol` | Social sharing metadata |
| Image alt text | `alt_tags` | Every image has an alt attribute |
| Semantic markup | `semantic_markup` | Structured data in the page |
| Canonical URL | `url_canonicalization` | rel="canonical" link |
| Favicon | `favicon` | Site icon present |
| Broken links | `broken_links` | Internal links that fail |
| External links | `external_links` | Outbound links reachable |

**Domain and DNS** (7)

| Check | ID | What it looks at |
|---|---|---|
| Domain expiration | `domain_expiration` | Registration expiry date |
| DNSSEC | `dnssec` | Signed DNS zone |
| DNS blocklists | `dns_blacklist` | Listed on DNS-based blocklists |
| Breach exposure | `domain_breach` | Domain in known data breaches |
| Domain blocklists | `domainsblacklists_blacklist` | Aggregated threat lists |
| Subdomains | `subdomain_enumeration` | Common subdomains that resolve |
| Email records | `email_domain` | SPF and mail records |

**Privacy and tracking** (10)

[Cut here. The rest is in the README at the source.]
