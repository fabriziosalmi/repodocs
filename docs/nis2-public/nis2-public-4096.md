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

| Sub-paragraph | Scope | Implementation status | How the platform supports it |
|---------------|-------|-----------------------|------------------------------|
| (a) Risk analysis policies | Methodology, periodic updates | **Partial** — automated bridge from scanner findings | Governance checklist + `POST /governance/sync-risk` automatically escalates checklist items when HIGH/CRITICAL scanner findings are open; risk summary via `GET /governance/risk-summary` |
| (b) Incident handling | Detection, response, CSIRT notification | **Implemented** — end to end, dashboard included | Declare an incident and its 24 h / 72 h / 1-month clocks start from the recorded detection time; Celery beat checks every 15 min and dispatches to the notification channels you configure (email / signed webhook / Slack), with Redis-backed dedup and a test-send per channel. Submission to CSIRT Italia remains a manual step |
| (c) Business continuity | BCP, DRP, backup, periodic testing | **Implemented** — manual verification | BIA module (RTO/RPO/MTPD), 5-dimension impact scoring, BCP/DRP gap detection, editable from the dashboard |
| (d) Supply chain security | Vendor assessment, contracts, monitoring | **Implemented** — transparent scoring formula | Vendor Risk module, editable from the dashboard, with a documented 100-point scoring formula (certification, data access, audit recency, geography, security clauses) and an auditor-facing `GET /vendors/score-formula` |
| (e) Secure acquisition and development | SDLC, code review, vulnerability management | **Partial** — scanner automates surface checks | Technical validation engine (TLS, headers, secrets, ports) + governance checklist for organisational controls |
| (f) Effectiveness assessment | Internal audits, KPIs, penetration testing | **Partial** — scan-driven | Technical validation engine + checklist |
| (g) Cyber hygiene and training | Awareness, phishing simulation | **Manual** | Governance checklist (human verification required by design) |
| (h) Cryptography | Crypto policy, key management | **Partial** — automated for public-facing TLS | Technical validation (TLS version, cipher suites, cert expiry, HSTS) + checklist for key-management policy |
| (i) Human resources security | Onboarding/offboarding, screening, PAM | **Manual** | Governance checklist (human verification required by design) |
| (j) Authentication and access control | MFA, RBAC, PAM, SSO, access logging | **Implemented** — TOTP MFA, RBAC, audit log, API key scopes | TOTP MFA enrolled and removed from the profile screen, with single-use recovery codes and an MFA-gated login; role-based access in three tiers (admin / auditor / viewer, defined in `app/dependencies.py`: auditor creates and edits the compliance record but cannot delete or reconfigure), per-request scoped API keys (`dual_auth_with_scope`), per-request audit log, RS256 JWT with `GET /.well-known/jwks.json` |

The per-sub-paragraph detail, with what each status rests on, is in
[docs/reference/compliance-matrix.md](https://github.com/fabriziosalmi/nis2-public/blob/main/docs/reference/compliance-matrix.md)
([italiano](https://github.com/fabriziosalmi/nis2-public/blob/main/docs/it/reference/compliance-matrix.md)). The statuses there and
here are checked against each other in CI.

**Legend**: *Implemented* = available end-to-end, dashboard included, with no manual step required. *Partial* = either the automated checks cover only the technically observable surface and organisational controls need human verification, or the capability exists in the API but not yet in the dashboard — the "How the platform supports it" column says which. *Manual* = the directive explicitly requires human judgement; automation cannot substitute.

### Art. 23 — Incident reporting (CSIRT)

Incident lifecycle aligned with the legal deadlines:

| Phase | Deadline | Platform support | Reachable from |
|-------|----------|------------------|----------------|
| Early Warning | 24 hours | Clock starts at the recorded detection time; alert 2 h before / on breach | **Dashboard** — declare, revise, close |
| Incident Notification | 72 hours | Structured taxonomy, impact category, affected systems; alert 2 h before / on breach | **Dashboard** |
| Final Report | 1 month | Aggregated data, impact assessment, lessons learned; alert 2 h before / on breach | **Dashboard** |
| Live countdown across open incidents | — | 24h / 72h / 1-month clocks, per incident | **Dashboard** |

> **Before relying on the alerting**, configure at least one notification channel
> under Settings → Notifications and use its test-send. With none configured the
> deadline monitor falls back to emailing organisation admins, which needs
> `SMTP_*` set; with neither, the alert is written to the application log only.
>
> Deadlines are computed from the **detection time you record**, not from when
> you entered the incident, and they are fixed at declaration — a later edit
> cannot move an obligation you may already have acted on.
>
> **Submission to CSIRT Italia is a manual step** through `csirt.gov.it`. There is no automated push to the CSIRT portal.

### Art. 21(2)(d): Supply chain (Vendor Risk Management)

| Feature | Status |
|---------|--------|
| Vendor inventory with criticality classification (1-4) | Implemented |
| Security assessment scoring (0-100) | Implemented |
| Contract tracking (SLA, audit rights, security clauses) | Implemented |
| Geographic location and data access level | Implemented |
| Certification tracking (ISO 27001, SOC2, CSA STAR) | Implemented |
| Relevant NIS supplier flag for the ACN list (Determinazione ACN 314287/2026, art. 18) | Implemented |

### Business Impact Analysis (BIA)

| Feature | Status |
|---------|--------|
| Business process inventory with criticality levels | Implemented |
| RTO/RPO/MTPD definition per process | Implemented |
| 5-dimension impact scoring (financial, operational, reputational, regulatory, safety) | Implemented |
| Asset and vendor dependency mapping | Implemented |
| BCP/DRP gap detection | Implemented |
| Impact matrix with automatic gap identification | Implemented |

## National transposition modules

The NIS2 Directive requires each EU member state to transpose it into national law. This platform provides a reference implementation for Italy, extensible to other jurisdictions.

### Italy: D.Lgs 138/2024 + Determine ACN

| Reference | Coverage |
|-----------|----------|
| D.Lgs 138/2024 (Italian NIS2 transposition) | Art. 21 cross-reference in the governance checklist |
| Determinazione ACN 379907/2025 | Baseline security measures (annex 1 for important entities, annex 2 for essential entities) and baseline significant incidents (annexes 3 and 4) |
| Determinazione ACN 127434/2026 | Deadlines for entities first listed in 2026: baseline measures by 31 July 2027, significant-incident notification from 1 January 2027 |
| Determinazione ACN 155238/2026 | Model for listing and categorising activities and services (art. 30 D.Lgs 138/2024); not covered by the platform |
| Determinazione ACN 314287/2026 | Art. 18: list of relevant NIS suppliers. Replaced Determinazione 127437/2026 from 25 October 2026 |
| ACN BIA template | Internal model in place; alignment to the official ACN model pending publication |
| Compliance deadlines | Real countdowns: CSIRT referent (Dec 2026), 24h notification (Jan 2027), baseline measures (Jul 2027). Shown with urgency bands on the Compliance screen |
| ACN-compatible JSON export | `/api/v1/acn-export/art18` and `/api/v1/acn-export/bia`, with export buttons on Suppliers and Business Impact. The supplier export carries the five fields of art. 18, c. 1 of Determinazione ACN 314287/2026 and names the ones each supplier still lacks; the BIA export is still the platform's own preliminary model |

> **ACN supplier export.** Art. 18, c. 1 of Determinazione ACN 314287/2026 asks, for each relevant NIS supplier, for the name, the tax code (codice fiscale), the country of the registered office, the CPV codes and the relevance criterion used. The supplier export carries all five and lists, per supplier, the ones still empty. Its layout is the platform's own; the list is submitted through the annual information update on the ACN Portal. The model for categorising activities and services (Determinazione ACN 155238/2026) is a separate obligation that this export does not cover.

### Other EU member states (extensible)

The governance checklist maps to NIS2 Art. 21 at the EU level. National-specific modules (like the Italian ACN module) can be added for ANSSI (France), BSI (Germany), CCN-CERT (Spain) and others — contributions welcome.

## Deployment: designed for on-premise

> A CISO of an essential entity will not upload their vulnerability data to a third-party cloud. This platform is designed to run inside your perimeter.

### Prerequisites

| Tool | Why | Notes |
|---|---|---|
| **Docker** + **Docker Compose v2.20+** | Runs the API, web, scanner, postgres, redis, celery containers | `compose v2.20` is required for `--wait` on healthchecks (`make dev` / `make prod` rely on it) |
| **GNU Make** | Drives the standardised targets (`dev`, `prod`, `clean`, `test`, etc.) | Pre-installed on macOS / Linux. On Windows: install via Git Bash, WSL2, or Chocolatey |
| **Python 3.10+** on the host | Used by `make clean`, `make clean-all`, and `make test-*` (pytest) | Linux/macOS package manager works; on Windows install from python.org (the Microsoft Store stub at `%LOCALAPPDATA%\Microsoft\WindowsApps\python.exe` is **not** a real Python — disable that alias in Settings → Apps → Apps & Features → App execution aliases). The Makefile detects `python3` / `py` / `python` in that order. |
| **`openssl`** (or any random-bytes generator) | Generates `JWT_SECRET`, `POSTGRES_PASSWORD`, `NIS2_APP_PASSWORD` and `REDIS_PASSWORD` for production deploys | `openssl rand -base64 32` is the canonical recipe |

> The platform itself runs inside containers and pulls all its runtime deps from the images — Node, Postgres, Redis, the Python interpreter for the

[Cut here. The rest is in the README at the source.]
