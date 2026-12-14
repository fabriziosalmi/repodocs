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

| Crate | Purpose | Tests |
|-------|---------|-------|
| [`nis2-ingestion`](https://github.com/fabriziosalmi/nis2-model/blob/master/crates/ingestion/) | Parses `data/sources/*.json` into semantic chunks (35 NIS2 + 14 DORA) | 3 |
| [`nis2-vectordb`](https://github.com/fabriziosalmi/nis2-model/blob/master/crates/vectordb/) | Indexes chunks in LanceDB with BGE-Small embeddings (384-dim, HNSW) | 1 |
| [`nis2-rules`](https://github.com/fabriziosalmi/nis2-model/blob/master/crates/rules/) | Boolean decision trees: applicability, obligations, Art. 34 sanctions | 20 |
| [`nis2-mcp-server`](https://github.com/fabriziosalmi/nis2-model/blob/master/crates/mcp-server/) | Exposes 4 assessment tools via MCP JSON-RPC 2.0 over stdio | 13 |
| [`nis2-slm`](https://github.com/fabriziosalmi/nis2-model/blob/master/crates/slm/) | Generates localized compliance reports via template substitution | 18 |
| [`nis2-api`](https://github.com/fabriziosalmi/nis2-model/blob/master/crates/api/) | Axum REST API endpoints and benchmark binary | 6 |
| [`nis2-chat`](https://github.com/fabriziosalmi/nis2-model/blob/master/crates/chat/) | Dataset generation and tools for the web interface | 1 |

### Build and Test

```bash
cargo build --workspace
cargo test --workspace
```

### Rule Engine Logic

```text
CompanyProfile { sector, employees, annual_revenue_eur_m }
  |
  +-- Annex I sector (11) + size >= medium --> Essential (Art. 3(1))
  +-- Annex II sector (7) + size >= medium --> Important (Art. 3(2))
  +-- digital_infrastructure / ict_service_management_b2b / public_administration --> Essential (any size)
  +-- otherwise --> OutOfScope
  |
  +-- Maps 16 obligations: Art. 20 (2) + Art. 21(2)(a-j) (10) + Art. 23 (4)
  +-- Sanction: Essential = max(10M, 2% revenue) | Important = max(7M, 1.4% revenue)
  +-- Incident deadlines: 24h / 72h / 30d
```

*Note: Size threshold evaluates 50+ employees OR 10M+ EUR revenue (EU Rec. 2003/361/EC).*

[Cut here. The rest is in the README at the source.]
