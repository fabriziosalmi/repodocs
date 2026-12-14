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
- **Data Sovereignty**: Fully compatible with EU-based S3-compliant storage providers, ensuring no data exits the legal jurisdiction.
- **Retention Management**: Automated policies strictly enforce data retention periods (e.g., 395 days) to comply with GDPR storage limitation principles.
- **Access Control**: Role-Based Access Control (RBAC) separates administrative privileges from read-only access.

### Infrastructure & Reliability
- **Adaptive Collection**: Automatically selects the optimal retrieval method based on the Cloudflare plan level (Logpull, Instant Logs, or GraphQL).
- **Scalable Export**: Replaces Logpush for bulk export of large datasets to private S3 buckets.
- **Resilience**: Implements circuit breakers, exponential backoff, and automatic retries for robust operation against API failures.
- **High Availability**: Supports primary and secondary S3 storage providers with automatic failover.
- **Resource Management**: Configurable quotas per tenant to ensure fair resource allocation.

[Cut here. The rest is in the README at the source.]
