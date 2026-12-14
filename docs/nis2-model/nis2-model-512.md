# nis2-model

NIS2 Compliance Assistant

- Source: https://github.com/fabriziosalmi/nis2-model
- Site: https://fabriziosalmi.github.io/nis2-model/
- Language: Rust
- License: EUPL-1.2
- Topics: compliance, cybersecurity, dora, eu-sovereign, nis2, rust

# NIS2 Compliance Assistant

**A deterministic compliance engine and web interface for the NIS2 Directive and DORA Regulation.**

Welcome to the NIS2 Compliance Assistant. This project is a hybrid platform that unifies a deterministic rules engine with an interactive web application.

It is designed to evaluate organizational data against legal texts using a strict, pre-compiled Rust logic engine, providing consistent and repeatable compliance assessments.

## Architecture

This project consists of two tightly integrated layers:

### 1. The Interactive Assistant (Web UI)
A browser-based application deployed via VitePress.
- **Semantic Chatbot:** Driven by a pre-computed dataset of verified Q&A entries across 5 languages.
- **Guided Assessment:** Interactive paths to map an organization's profile directly against legal requirements.
- **Local Evaluation:** Evaluates rules locally and securely within the browser via WebAssembly. No compliance data is transmitted to external providers.

### 2. The Deterministic Engine (Rust Core)
The core logic of the platform. A Rust workspace that models the compliance constraints of the [NIS2 Directive (EU 2022/2555)](https://eur-lex.europa.eu/eli/dir/2022/2555) and indexes the [DORA Regulation (EU 2022/2554)](https://eur-lex.europa.eu/eli/reg/2022/2554).
- **Rule Evaluation:** Given a company profile (sector, size, revenue), it evaluates applicability, maps the 16 core obligations, and calculates maximum sanctions.
- **Integration Ready:** Exposes the logic via WebAssembly (WASM), REST APIs, an MCP (Model Context Protocol) server, and CLI reporting tools.

## For Developers: The Rust Engine

The workspace is composed of several specialized crates:

[Cut here. The rest is in the README at the source.]
