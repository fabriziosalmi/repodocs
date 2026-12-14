# rainlogs

Cloudflare log archiving for NIS2-compliant European businesses

- Source: https://github.com/fabriziosalmi/rainlogs
- Site: https://fabriziosalmi.github.io/rainlogs/
- Language: Go
- License: Apache-2.0
- Topics: archive, cloudflare, compliance, logpull-api, logs, nis2, nis2-compliance

    **Cloudflare log archiving for NIS2-compliant European businesses.**

RainLogs provides automated log collection, cryptographic verification, and long-term retention for Cloudflare zones. It is designed for EU-sovereign environments, storing data in S3-compatible object storage (Garage, Hetzner, Contabo) with WORM (Write Once, Read Many) integrity guarantees to meet NIS2 and GDPR requirements.

## Core Capabilities

### Compliance & Security
- **Data Integrity**: SHA-256 hash chaining ensures logs are tamper-evident. A CLI tool `rainlogs-verify` allows for independent auditing of the cryptographic chain.

[Cut here. The rest is in the README at the source.]
