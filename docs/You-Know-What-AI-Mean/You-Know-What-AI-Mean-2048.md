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

[Cut here. The rest is in the README at the source.]
