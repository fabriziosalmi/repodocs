# You-Know-What-AI-Mean

A practical guide to AI ethics and responsibility built from a real-world incident

- Source: https://github.com/fabriziosalmi/You-Know-What-AI-Mean
- Site: https://fabriziosalmi.github.io/You-Know-What-AI-Mean/
- Language: HTML
- License: CC0-1.0
- Topics: ai, ai-ethics, ai-governance, ai-incident-database, ai-safety, eu-ai-act, nis2, nist-ai-rmf, oecd-ai-principles, responsible-ai

*A practical guide to AI ethics and responsibility, built from a real-world incident — and from the body of work that came after.*

I started this project on 4 October 2023 because I got porn content while using ChatGPT 4 with the TMDB plugin. I reported the issue and started discussing with the chatbot how to really fix such problems.

I ended up evaluating dozens of LLMs, both local and API-powered, for automated ethical assessments — see [ethical-ai](https://github.com/fabriziosalmi/ethical-ai). The same line of thinking eventually produced a portfolio of small tools that enforce, at the level of code, what this document tries to articulate in prose. See *What came next* below.

## Introduction

AI is now embedded in healthcare, education, governance, security, and the everyday tools people use to work and communicate. Understanding the technical layer is no longer enough; the ethical, societal, and legal layers matter just as much. The aim of this guide is narrow: to give practitioners, policymakers, and concerned citizens a shared vocabulary and a working method for thinking about responsible AI.

This is not an academic treatise. It is the deliberate, slightly opinionated output of someone who tripped over an AI failure, asked "how would we even evaluate whether this is OK?", and then spent three years building things that try to answer that question concretely.

### Who this is for

- **AI practitioners** — developers, data scientists, ML engineers — who want a method that maps onto real engineering decisions.
- **Policymakers** drafting regulation and needing a vocabulary that maps onto existing frameworks (OECD, EU AI Act, NIST AI RMF, UNESCO).
- **Researchers and ethicists** comparing approaches across domains.
- **Concerned citizens** who interact with AI systems daily and want a starting point for asking better questions.

## Basic Principles

Ten principles form the backbone of this guide. They are intentionally simple. The hard work is not in stating them but in applying them under conflict (see *Trade-offs between principles*) and in mapping them to enforceable practice (see *Mapping to existing frameworks*).

1. **Respect** — AI must respect the user's privacy and data. *Key tension: useful personalization vs. minimum data collection.*
2. **Transparency** — AI must be transparent in its decisions and actions. *Key tension: explainability often costs accuracy or leaks proprietary detail.*
3. **Fairness** — AI must treat users fairly and minimize bias. *Key tension: different definitions of fairness are mutually incompatible (Kleinberg–Chouldechova).*
4. **Safety** — AI must protect users and their data from harm. *Key tension: every safety filter has a latency, accuracy, and false-positive cost.*
5. **Control** — Users must retain meaningful control over AI affecting them. *Key tension: user override vs. system-enforced limits.*
6. **Accountability** — AI systems and operators must be accountable for outcomes. *Key tension: composite systems have no single owner of the seam.*
7. **Reliability** — AI must perform consistently and predictably. *Key tension: a system that adapts is a moving audit target; a frozen one ages into bias.*
8. **Human Dignity** — AI must not instrumentalize, degrade, or violate the inherent worth of the people it interacts with — even when actions are technically permitted by other principles. *Key tension: dignity is contextual; default-safe behavior in one setting becomes paternalism in another.*
9. **Legal** — AI must comply with applicable laws. *Key tension: laws differ across jurisdictions and lag the technology.*
10. **Social** — AI must consider its broader societal impact, including environmental and labor effects. *Key tension: societal impact is plural and slow to measure.*

A note on principle 8. The original draft of this guide listed "Ethical" as the eighth principle, which was incoherent — the entire framework is ethical. *Human Dignity* is what that slot was reaching for: the principle that catches failures the others miss. The TMDB incident violated dignity before it violated anything else.

## Case study: the TMDB incident

The genesis of this guide was a specific failure: a ChatGPT 4 plugin connected to The Movie Database (TMDB) returned explicit adult content during a casual movie-discovery conversation. Useful as a worked example.

### What went wrong

The model itself behaved correctly. The plugin was technically functional. The TMDB API returned data it was authorized to return. The harm came from the **composition**: nobody had defined whose job it was to filter content at the seam between three systems.

### Which principles were violated

- **Human Dignity** — explicit content injected into a non-explicit context, without consent. The user did not opt in to adult-themed interaction.
- **Control** — no plugin-level toggle for content sensitivity; user preferences were not propagated to the plugin layer.
- **Safety** — no content filter at the plugin boundary. The LLM's safety filtering applied to its own outputs, not to plugin-returned data.
- **Transparency** — the plugin's data scope and possible outputs were not disclosed at the start of the interaction.
- **Accountability** — ambiguous responsibility chain: model provider, data source, or plugin author?

Notably *not* violated: Legal (the data was lawfully published metadata), Fairness (no group was disproportionately affected), Reliability (each component did what its scope allowed it to do).

### What a checklist would catch — and what it wouldn't

A pre-deployment review with this guide's principles would likely have surfaced:

- Missing content filter at integration boundary
- Missing user-level consent/opt-out
- Unclear responsibility chain

What it would *not* have surfaced is the deeper structural lesson: **most AI failures happen at composition boundaries, not inside well-audited components**. Standard ethics review tools audit components in isolation; they rarely audit the seams. This is the bias the framework should explicitly counteract — and the workflow below (*Integration review*) is built around it.

## What came next: artifacts, not arguments

The point of starting from a real incident is to commit to building something in response, not just to argue. This section is the public ledger of what came after the TMDB incident — actual repositories that operationalize specific principles from this guide. They are not the only useful artifacts in the field, only my own attempts. They are listed by which principle each primarily serves.

### Ethical assessment of LLMs themselves

- **[ethical-ai](https://github.com/fabriziosalmi/ethical-ai)** — Python tool that automates ethical alignment and trustworthiness assessments for LLMs across providers (LM Studio, OpenAI, Gemini, Anthropic, OpenAI-compatible endpoints). Multi-sampling with random temperatures, median aggregation across samples, edge-case retries on extreme scores, comparative reports in Markdown / HTML / PDF. The literal closure of the loop opened by the TMDB incident.

### Filtering and policy at integration boundaries (Safety, Human Dignity, Control)

The TMDB failure was at the integration boundary between an LLM and an external data source. Most of the work since has been at boundaries:

- **[aidlp](https://github.com/fabriziosalmi/aidlp)** — DLP proxy that intercepts traffic to LLM providers and redacts sensitive data before it leaves the user's network. Combines deterministic patterns (FlashText) with NLP entity recognition (Presidio/spaCy), parallelized to preserve context windows. Fail-closed by default.
- **[llmproxy](https://github.com/fabriziosalmi/llmproxy)** — security-first gateway for LLMs across 15 providers. Six-layer defense pipeline: byte-level ASGI firewall, injection scoring, PII masking, immutable audit ledger, HMAC response signing, fail-closed auth middleware. Drop-in OpenAI replacement.
- **[caddy-waf](https://github.com/fabriziosalmi/caddy-waf)** — WAF middleware for Caddy. Linear-time regex (RE2), anomaly scoring, four-phase inspection, GeoIP, ASN/Tor blocklists, hot reload. AGPL-3.0.
- **[caddy-adf](https://github.com/fabriziosalmi/caddy-adf)** — Caddy anomaly-detection middleware that scores each request and flags or blocks above a configurable threshold.
- **[patterns](https://github.com/fabriziosalmi/patterns)** — daily-refreshed OWASP Core Rule Set in native Nginx, Apache, Traefik, and HAProxy syntax. The boring part of edge security, automated.
- **[proxymate](https://github.com/fabriziosalmi/proxymate)** — privacy-first menu-bar HTTP/HTTPS/SOCKS proxy for macOS, with built-in WAF, transparent TLS interception, AI-agent controls, and a credential-exfiltration scanner. Notarized, zero telemetry.
- **[fqdn-model](https://github.com/fabriziosalmi/fqdn-model)** — ML classifier predicting whether a fully qualified domain name is benign or malicious. Lexical features, no traffic required.
- **[asn-api](https://github.com/fabriziosalmi/asn-api)** — real-time trust scoring for Internet Autonomous Systems using BGP telemetry, threat intelligence, and network topology analysis. Trust expressed at the protocol layer.
- **[domainmate](https://github.com/fabriziosalmi/domainmate)** — domain and security monitoring (WHOIS expiration, SSL validity, SPF/DMARC, security headers, IP reputation).
- **[blacklists](https://github.com/fabriziosalmi/blacklists)** — daily-refreshed domain blacklists.
- **[CyberAPI](https://www.cyberapi.io)** — production threat-intelligence API: malicious-domain, disposable-email, bot, phishing, DNS, and SSL checks in under 150 ms. Public [SDK](https://github.com/cyberapi-io/sdk) (Python/JS/PHP). The commercialised form of the boundary-defense thesis — same instinct, paid SLAs.

### Quality and accountability for AI-generated output (Reliability, Accountability)

The other side of the integration boundary is what AI ships *out*. "Slop" — plausible-looking, low-substance LLM output — is the contemporary equivalent of the TMDB failure: a system technically working, producing things nobody asked for, with no human pre-flight check.

- **[vibe-check](https://github.com/fabriziosalmi/vibe-check)** — anti-slop CI/CD gatekeeper. 300+ rules across security, stability, maintainability, performance, code hygiene, AI-slop detection, and git anti-patterns. AST-based for Python. Native GitHub Action.
- **[gitoma](https://github.com/fabriziosalmi/gitoma)** — autonomous repo-improvement agent with a 22-guard self-correcting critic stack that catches broken syntax, dropped functions, hallucinated frameworks, README destruction, and dead code before they ship. Local-first: code, diffs, and secrets never leave the laptop.
- **[brutal-coding-tool](https://github.com/fabriziosalmi/brutal-coding-tool)** — repository due-diligence tool with an explicit "Engineering Substance vs. AI Slop" axis.
- **[repolizer](https://github.com/fabriziosalmi/repolizer)** — repository health analysis across 10+ dimensions: security, documentation, code quality, performance, testing, accessibility, CI/CD, maintainability, licensing, community.

### Decentralization as architecture, not rhetoric (Equal Decentralization)

The decentralization section of this guide aged best of the original 2023 draft, partly because in the years since I tried to actually build the thing:

- **[shortlist](https://github.com/fabriziosalmi/shortlist)** — decentralized broadcasting swarm using Git itself as the coordination backend. Atomic commits replace Zookeeper; every node holds the full coordination state.
- **[synapse-ng](https://github.com/fabriziosalmi/synapse-ng)** — self-governing, self-funding, self-evolving decentralized network. Each node is an autonomous agent.
- **[tad](https://github.com/fabriziosalmi/tad)** — peer-to-peer chat for offline-first communities.
- **[aimp](https://github.com/fabriziosalmi/aimp)** — experimental serverless networking protocol for state synchronization between autonomous agents in fragmented, low-bandwidth networks. Merkle-CRDT substrate with Ed25519 identity and Noise Protocol XX; **TLA+ verified, runs on edge hardware**. The implementation of the four preprints in *Selected publications*.

### Compliance (Legal)

- **[nis2-public](https://github.com/fabriziosalmi/nis2-public)** — NIS2 Directive (EU 2022/2555) continuous posture management. GRC checklist mapped to Art. 21 sub-paragraphs, technical validation engine, incident workflow. Honest about what stays manual.
- **[nis2-model](https://github.com/fabriziosalmi/nis2-model)** — deterministic compliance engine for NIS2 and DORA.

### Local-first AI (Privacy, Decentralization)

- **[silicondev](https://github.com/fabriziosalmi/silicondev)** — local LLM fine-tuning and chat for Apple Silicon.

### A note on the list

This is not a portfolio in the marketing sense. Several entries are deliberately small and opinionated; some are written in a register some readers will find abrasive (the "brutal" prefix on the auditing tools is intentional — it signals that those tools refuse to soften their findings). The aggregate point is: **the principles in this guide were not derived from theory and then applied to practice. They were extracted from practice and then arranged into theory.**

I do not claim the listed artifacts solve the problems they address. They reduce categories of failure mode by a measurable amount in real traffic. That is what an "ethical AI" tool actually looks like at the level of code.

## Trade-offs between principles

Listing ten principles is the easy part. The actual work is in cases where they pull against each other, and where every choice has costs.

- **Privacy vs. Transparency.** "Show your work" can leak training data, user history, or proprietary methods. Differential privacy, model cards, and access-controlled audits are partial answers — none free. (See `aidlp` for one operationalization: redact at the proxy, log to an immutable ledger you control.)
- **Autonomy vs. Safety.** Honoring user agency means letting users override; safety means having limits the user cannot override. Where you draw the line is a *choice*, not a calculation. Medical and automotive systems have spent decades learning this.
- **Fairness as parity of outcome vs. parity of treatment.** Equal accuracy, equal false-positive rates, and equal calibration are different definitions of "fair", and they are typically mutually incompatible when base rates differ across groups (Kleinberg–Chouldechova). Pick one, justify it, document it.
- **Explainability vs. Performance.** Post-hoc explanation methods (LIME, SHAP) often don't reflect what the model actually does. Inherently interpretable models usually underperform on hard tasks. There is no free lunch — only trade-off-aware choices.
- **Latency vs. Safety filters.** Every safety check at inference (input scanning, output redaction, policy enforcement) costs milliseconds. At scale this is real money and real user experience. `aidlp` addresses this with parallel async workers; even then, the trade-off doesn't go to zero.
- **Memorization vs. Generalization.** Models that memorize their training set perform worst at generalization and risk regurgitating private data. The fix (regularization, deduplication, training-set audits) costs accuracy.
- **Reliability vs. Adaptability.** A system that updates frequently is by definition a moving audit target. A frozen model ages into bias and irrelevance.
- **Bias mitigation vs. Majority-class accuracy.** Re-balancing for fairness on minority groups can reduce accuracy on the majority class. The trade-off must be made deliberately, by humans, and recorded.
- **Accountability vs.

[Cut here. The rest is in the README at the source.]
