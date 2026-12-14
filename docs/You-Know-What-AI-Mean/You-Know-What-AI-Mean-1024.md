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
9. **Legal** — AI must comply with applicable laws.

[Cut here. The rest is in the README at the source.]
