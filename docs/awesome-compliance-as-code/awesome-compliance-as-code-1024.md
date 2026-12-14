# awesome-compliance-as-code

A curated list of open-source Compliance-as-Code specifications, policy engines, supply-chain verifiers, runtime auditors, and regulatory-to-code mappings.

- Source: https://github.com/fabriziosalmi/awesome-compliance-as-code
- Site: https://fabriziosalmi.github.io/awesome-compliance-as-code/
- Language: Python
- License: CC0-1.0
- Topics: awesome, awesome-list, compliance, compliance-as-code, cyber-resilience-act, cyclonedx, devsecops, dora, eu-ai-act, grc, kyverno, nis2, open-policy-agent, oscal, policy-as-code, sbom, security-automation, slsa, spdx, supply-chain-security

A curated list of open-source Compliance-as-Code (CaC) specifications, policy engines, supply-chain verifiers, runtime auditors, and regulatory-to-code mappings for automating technical compliance across CI/CD pipelines and production infrastructure.

Compliance-as-Code translates statutory regulations, security baselines, and industry standards into machine-readable specifications, declarative policies, and automated verification gates. If a requirement cannot be validated via CLI, queried via API, or enforced in a deployment pipeline, it does not belong in this catalog.

## Contents

- 1. Machine-Readable Formats & Data Protocols
  - Control & Assessment Schemas
  - Software Bill of Materials (SBOM, CBOM, SaaSBOM, HBOM)
  - Vulnerability, Advisory & Exploitability Formats
  - Provenance & Attestation Specifications
- 2. Policy-as-Code (PaC) Engines & Domain Languages
  - General-Purpose Policy & Constraint Engines
  - Kubernetes Admission & Policy Controllers
  - Fine-Grained Authorization & Access Control Engines
- 3. Infrastructure-as-Code (IaC) & Static Config Auditing
  - Multi-Cloud & Terraform Scanners
  - Kubernetes Manifest, Helm & Container Linters
  - Source Code, Secrets & Privacy Static Analyzers
- 4. Software Supply Chain & Artifact Integrity
  - SBOM Generation & Manipulation
  - Vulnerability Correlation & VEX Tooling
  - Cryptographic Signing, Provenance & Transparency Logs
  - License Compliance & Dependency Governance
  - Supply-Chain Graph & Policy Aggregators
- 5. Host, Kernel & Runtime Hardening
  - SCAP, CIS & STIG Host Auditing
  - Kubernetes Node & Cluster Runtime Benchmarks
  - eBPF & Kernel Runtime Policy Enforcement
  - Fleet Telemetry, Cryptography & Log Integrity
- 6. Automated Evidence Gathering & Cloud Posture
  - SQL-Over-Infrastructure & Asset Graph Engines
  - Continuous Cloud Security Posture & Drift Engines
  - OSCAL Automation & Evidence-as-Code Frameworks
- 7. AI/ML Compliance & Model Governance
  - LLM Red-Teaming, Guardrails & Safety Gates
  - RAG Faithfulness, Hallucination & Benchmark Evaluation
  - Algorithmic Fairness, Differential Privacy & Artifact Integrity
- 8. Pre-Built Policy Packs & Mappings
  - Machine-Readable Control Catalogs & Requirements
  - Kubernetes, OPA & Kyverno Policy Libraries
  - Host, Edge & Cloud Hardening Baselines
- 9. Educational & Reference Architectures
  - Supply-Chain & Open-Source Security Frameworks
  - Cloud, GitOps & AI Governance Blueprints
- Regulatory-to-Code Mapping Matrix
- Reference Implementations
- Contributing
- License

## 1. Machine-Readable Formats & Data Protocols

Serializable schemas (JSON, YAML, XML, Protobuf) that replace ambiguous natural-language compliance requirements with deterministic data structures.

### Control & Assessment Schemas

- [AsyncAPI Specification](https://github.com/asyncapi/spec) - Linux Foundation open standard for defining message-driven APIs, event payloads, and security authentication schemas in YAML and JSON. `[Multi-Framework]` `[DORA]` `Apache-2.0`
- [CloudEvents Specification](https://github.com/cloudevents/spec) - CNCF specification for describing event data in a common, interoperable format across security telemetry and compliance automation pipelines.

[Cut here. The rest is in the README at the source.]
