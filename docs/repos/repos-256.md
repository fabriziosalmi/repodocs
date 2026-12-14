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
3.

[Cut here. The rest is in the README at the source.]
