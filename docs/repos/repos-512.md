# repos

My repositories

- Source: https://github.com/fabriziosalmi/repos
- Site: https://fabriziosalmi.github.io/repos/
- Language: Python
- License: AGPL-3.0
- Topics: automation, github-stars, github-stats, repositories, tracker

# fabriziosalmi.github.io/repos

Personal portfolio site — auto-updated from GitHub data.

[**→ Live site**](https://fabriziosalmi.github.io/repos/)

## What this repo does

1. A nightly GitHub Action (`deploy.yml`) calls the GitHub API and writes
   `public_data/repositories-data.json` (via [`stats.py`](https://github.com/fabriziosalmi/repos/blob/main/stats.py)).
2. That JSON is fed to an Astro site in [`astro-frontend/`](https://github.com/fabriziosalmi/repos/blob/main/astro-frontend/) which
   renders the portfolio in [`docs/`](https://github.com/fabriziosalmi/repos/blob/main/docs/) for GitHub Pages.
3. A separate weekly job (`weekly-report.yml`) generates a report from the same
   data via [`reporter.py`](https://github.com/fabriziosalmi/repos/blob/main/reporter.py) and commits it under [`reports/`](https://github.com/fabriziosalmi/repos/blob/main/reports/).
4. A daily job (`citation-check.yml`) compares the `CITATION.cff` of every public
   repository with its latest release via [`citation_fleet.py`](https://github.com/fabriziosalmi/repos/blob/main/citation_fleet.py)
   and fails when one names another version or another day. It changes nothing.

That's the whole loop. The Python at the root is the data layer; the Astro
project is the presentation layer.

## Local development

```bash
# Data (needs a GitHub PAT)
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export MY_PAT=ghp_...
python stats.py                  # writes public_data/repositories-data.json

# Site
cd astro-frontend
npm install
cp ../public_data/repositories-data.json src/data/repositories.json
npm run dev                      # http://localhost:4321/repos/
```

[Cut here. The rest is in the README at the source.]
