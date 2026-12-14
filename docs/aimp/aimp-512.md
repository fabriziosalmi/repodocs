# aimp

A serverless networking protocol designed for resilient state synchronization between autonomous agents in fragmented, low-bandwidth networks

- Source: https://github.com/fabriziosalmi/aimp
- Site: https://fabriziosalmi.github.io/aimp/
- Language: Rust
- License: MIT
- Topics: ai-agents, distributed-systems, networking, protocol, rust

# AIMP — AI Mesh Protocol

An experimental, serverless networking protocol for resilient state synchronization between autonomous agents in fragmented, low-bandwidth networks. Built on **Merkle-CRDTs** and **cryptographic identity** — no central authority, no global DNS, always writeable.

## Papers

| # | Version | Title | Link |
|---|---------|-------|------|
| 1 | v0.1.0 | Merkle-CRDT Protocol (L1/L2) | [ResearchGate](https://www.researchgate.net/publication/403127328_AIMP_AI_Mesh_Protocol_Design_and_Evaluation_of_a_Serverless_Merkle-CRDT_Protocol_for_Edge_Agent_Synchronization) |
| 2 | v0.2.0 | Epistemic Layer (L3) | [ResearchGate](https://www.researchgate.net/publication/403247988) |
| 3 | v0.3.0 | Correlation-Aware Aggregation (L3) | [ResearchGate](https://www.researchgate.net/publication/403250288) |
| 4 | v0.4.0 | Deterministic Semantic Topologies (L3) | [ResearchGate](https://www.researchgate.net/publication/403251653) |

> **Author profiles:** [ResearchGate](https://www.researchgate.net/profile/Fabrizio-Salmi/publications) · [ResearchHub](https://www.researchhub.com/author/8588952?tab=publications)

## Protocol Stack

| Layer | Version | Purpose |
|-------|---------|---------|
| **L1/L2** | v0.1.0 | Merkle-DAG CRDT, Ed25519 signing, Noise Protocol transport, BFT quorum |
| **L3** | v0.2.0 | Epistemic Layer: integer log-odds, two-pass trust propagation, Sybil-resistant reputation |
| **L3** | v0.3.0 | Correlation-Aware Aggregation: geometric discounting for correlated sensors/LLMs |
| **L3** | v0.4.0 | Deterministic Semantic Topologies: autonomous edge generation via 256-bit SimHash |

[Cut here. The rest is in the README at the source.]
