# nis2-public

NIS2 Continuous Posture Management and Remediation Platform

- Source: https://github.com/fabriziosalmi/nis2-public
- Site: https://fabriziosalmi.github.io/nis2-public/
- Language: Python
- License: AGPL-3.0
- Topics: certmate, compliance, cybersecurity, nis2, posture-management, remediation, security

▶️ **Watch the 2-min demo:**
[🇮🇹 Italiano](https://github.com/fabriziosalmi/nis2-public/releases/download/v2.6.0/nis2_demo_it.mp4) ·
[🇬🇧 English](https://github.com/fabriziosalmi/nis2-public/releases/download/v2.6.0/nis2_demo_en.mp4)
  |
📄 **Sample NIS2 report (PDF/A):**
[🇮🇹 IT](https://github.com/fabriziosalmi/nis2-public/releases/download/v2.6.0/nis2_demo_report_IT.pdf) ·
[🇬🇧 EN](https://github.com/fabriziosalmi/nis2-public/releases/download/v2.6.0/nis2_demo_report_EN.pdf)

# NIS2 Continuous Posture Management and Remediation Platform

Open-source platform for **NIS2 Directive (EU 2022/2555) continuous posture management**. Governance framework, technical validation engine, remediation playbooks, incident response workflows, and supply chain risk management.

Designed for self-hosted, on-premise deployment. Your scan data, asset inventory, and vulnerability reports never leave your infrastructure.

> For CISO, DPO, NIS2 consultants, and IT teams bridging the gap between compliance documentation and operational execution.

## Ecosystem

Part of the [CertMate](https://github.com/fabriziosalmi/certmate) ecosystem for TLS / certificate operations and EU compliance:

- **[CertMate](https://github.com/fabriziosalmi/certmate)** — open-source SSL certificate management (API + UI).
- **[certmate-tools](https://github.com/fabriziosalmi/certmate-tools)** — free, privacy-first, client-side TLS / certificate / ACME diagnostics.
- **[certmate-agent](https://github.com/fabriziosalmi/certmate-agent)** — conversational assistant for CertMate (local LLM + REST API + RAG).

**Enterprise / high-scale** — multi-tenant, mTLS, white-label and NIS2-aligned TLS deployments are available through *CertMate-ng* (source-available, BSL 1.1, EU-built). Contact **<email>**.

## What this platform is (and is not)

This is **not** a scanner that calls itself a compliance platform. It's a GRC layer with an integrated technical validation engine. It does **not** replace a CISO, an internal audit programme, or a real legal review of your D.Lgs 138/2024 obligations.

| Layer | What it does |
|-------|--------------|
| **Governance Framework** | 34-item checklist cross-referenced to NIS2 Art. 21 sub-paragraphs, document tracking, owner assignment |
| **Remediation and Execution Control** | Structured playbooks, open/acknowledged/resolved workflow. An optional LLM copilot exists as an API endpoint (see below) but has no dashboard screen |
| **Technical Validation Engine** | 30+ automated checks (TLS, DNS, ports, certificates, headers, secrets) — the probe that verifies if the network reflects the policy |

The scanner is the technical probe. The governance framework is where the substantive NIS2 work lives — and most of it is human work, not automation.

## What is usable from the dashboard today

Read this before the feature tables below. Several modules exist as a working REST API but have **no write path in the web UI** — records must be created with `curl`, an API key, or the MCP tools. That is a real limitation for the audience this platform targets, and it is stated here rather than buried.

| Module | Dashboard | API |
|---|---|---|
| Assets, Scans, Findings, Reports | full read + write | full |
| Governance checklist (Art. 21) | full read + write | full |
| Organizations, members, API keys, audit log | full read + write | full |
| Vendors / supply chain (Art. 21(2)(d)) | full read + write | full CRUD |
| Business Impact Analysis | full read + write | full CRUD |
| Incidents (Art. 23) | full read + write — declare, revise, close; the 24h/72h/1-month countdown runs from the recorded detection time | full CRUD (`/incident-monitor`) |
| Notification channels | full read + write, with a test-send | `/notification-channels` |
| CSIRT "Red Button" | three-field emergency declaration on the Incidents screen; declaring starts the Art. 23 clocks and returns the Early Warning payload | `POST /csirt/emergency` |
| ACN export (Italy) | export buttons on Suppliers and Business Impact | `GET /acn-export/art18`, `/bia` |
| Compliance deadline countdown | statutory dates with urgency bands on the Compliance screen | `GET /deadlines` |
| Deep certificate analysis | dedicated Certificates screen — chain, key strength, CT presence, SANs, expiry | `/certificates` (3 endpoints) |
| **AI remediation copilot** | **no UI** — findings show only the scanner's static remediation string | `POST /remediation/explain` |
| TOTP MFA | enrolment, recovery codes and removal from the profile screen | `/auth/totp/setup\|verify\|disable` |

**On Art. 23 alerting.** Deadline alerts are dispatched to the notification
channels you configure under Settings → Notifications (email, HMAC-SHA256 signed
webhook, or Slack), and each channel has a test-send so you can confirm delivery
before an incident rather than during one. With no channel configured the
platform falls back to emailing organisation admins, which needs `SMTP_*` set;
with neither, the alert is written to the application log only.

**Two incident tables, on purpose.** `incidents` is the lifecycle record that
carries the Art. 23 deadlines — it is what the countdown, the alerting task and
the report dossier read, and what "Declare incident" creates. `incident_reports`
behind `POST /api/v1/incidents` is the separate CSIRT submission artefact.

Contributions closing the remaining gaps above are welcome; they are the
highest-value work in the project.

## NIS2 Directive coverage

### Art. 21 — Risk management measures

The compliance matrix references all ten sub-paragraphs (a) through (j). Several of them — by design of the directive itself — cannot be evaluated by an automated scanner and are tracked through the governance checklist (status: *manual verification required*). What the platform automates vs. what stays manual:

[Cut here. The rest is in the README at the source.]
