# cloudflare-backup-actions

Cloudflare zones and records backup via Github Actions

- Source: https://github.com/fabriziosalmi/cloudflare-backup-actions
- License: GPL-3.0
- Topics: backup, backup-dns-data, cloudflare, cloudflare-api, cloudflare-backup, cloudflare-dns, dns-backup, dns-record, dns-records, domain, domain-name-service, domain-name-system, domains, domains-list, github-action, github-actions, records, zones

This GitHub Actions workflow provides a simple and automated way to back up your Cloudflare zones and DNS records to JSON files, stored securely within your private GitHub repository.

## Key Features

*   **Scheduled Backups:** Automate backups on a regular schedule using cron expressions.
*   **Comprehensive Coverage:** Backs up all zones associated with your Cloudflare account.
*   **Detailed Records:** Captures all DNS records for each zone.
*   **Secure Storage:** Stores backups as JSON files within your private GitHub repository.
*   **Sequential Execution:** Ensures zone backups complete successfully before attempting record backups.

## Getting Started

Follow these steps to set up and configure your Cloudflare backup workflow:

1.  **Fork the Repository:** Create a copy of this repository in your GitHub account.

2.  **Set Repository to Private:** **IMPORTANT:** Change the repository visibility to **private**. This is crucial to prevent exposing your Cloudflare configuration data.

    > **⚠️ WARNING: SECURITY ALERT! ⚠️**
    >
    > Navigate to `https://github.com/YOUR_USERNAME/YOUR_REPO/settings` and change the repository visibility to **Private**.  Failure to do so will expose your Cloudflare zones and records to the public. We are not responsible for any security breaches resulting from neglecting this step. If you accidentally made the repository public, delete the fork immediately.

3.  **Enable GitHub Actions:** If GitHub Actions are not already enabled for your repository, enable them in the repository settings.

[Cut here. The rest is in the README at the source.]
