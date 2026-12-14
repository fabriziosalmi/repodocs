# dnscontrol-actions

Automate DNS updates and rollbacks across multiple providers using DNSControl and GitHub Actions

- Source: https://github.com/fabriziosalmi/dnscontrol-actions
- Language: JavaScript
- License: MIT
- Topics: aws-route53, cloudflare, configuration-management, dns, dns-automation, dns-backup, dns-management, dns-manager, dns-rollback, dnscontrol, github-action, github-actions, multi-provider, powerdns

Easily update, push, and rollback your DNS configuration using [DNSControl](https://github.com/StackExchange/dnscontrol) and [GitHub Actions](https://github.com/features/actions)

## Features

- **DNS configuration CD/CI** using DNSControl and GitHub Actions.
- **Preview DNS changes** upon each update to dnsconfig.js.
- **Manual push** configuration for safer DNS updates.
- Option to **rollback to a previous DNS configuration** in case of errors.
- Support for **multiple DNS providers** for enhanced **redundancy**.
- Optional: send notification via Apprise on rollback

## How to Use

### Quick run
1. Clone or fork this repository
2. Make changes
3. Apply configuration via GitHub Actions

> [!WARNING]
> Don't forget to set your repository visibility to **private** before to make changes

### Basic run

#### Setup Credentials:
- Refer to creds.json for example configurations of popular DNS providers.
- Populate the appropriate fields with your credentials.
- For security, use repository action secrets for sensitive information (e.g., `CLOUDFLARE_API_USER` and `CLOUDFLARE_API_TOKEN`).
- Remember to give workflows read/write permissions (https://github.com/user/repo/settings/actions)

#### Configure DNS:
- Edit and save your DNS settings in dnsconfig.js.
- This will automatically trigger the "Update DNS" action.

#### Push Configuration:
- After the update action has successfully executed, you can manually trigger the "Push Configuration" action to propagate DNS updates.

#### Rollback (if needed):
- If there are issues with the DNS update, manually trigger the "Rollback" action to restore the previous configuration.

## Advanced Configuration

- Multi-provider Redundancy: Define multiple DNS providers in dnsconfig.js to achieve redundancy across providers. Example: Using both Cloudflare and AWS.
- Note: When using Cloudflare's proxying feature in combination with another DNS provider, ensure you handle the logic behind these proxies.
