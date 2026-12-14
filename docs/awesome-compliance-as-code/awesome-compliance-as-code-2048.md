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
- [CloudEvents Specification](https://github.com/cloudevents/spec) - CNCF specification for describing event data in a common, interoperable format across security telemetry and compliance automation pipelines. `[DORA]` `[Multi-Framework]` `Apache-2.0`
- [Common Cloud Controls (FINOS CCC)](https://github.com/finos/common-cloud-controls) - Open standard maintained by FINOS describing consistent cyber, operational, and resiliency controls for financial-sector cloud deployments. `[DORA]` `[SOC2/ISO27001]` `Community-Spec-1.0`
- [Gemara (OpenSSF GRC Schema)](https://github.com/gemaraproj/gemara) - OpenSSF data model and YAML schema framework for expressing Layer 1-4 security guidance, control catalogs, policy rules, and automated compliance evaluation logs. `[Multi-Framework]` `[EU-CRA]` `Apache-2.0`
- [JSON Schema Specification](https://github.com/json-schema-org/json-schema-spec) - Canonical vocabulary specification for annotating, constraining, and validating structured JSON documents across compliance pipelines. `[Multi-Framework]` `BSD-3-Clause`
- [JSON Schema Store](https://github.com/SchemaStore/schemastore) - Universal repository of machine-readable JSON Schema definitions used to validate CI/CD workflows, Kubernetes manifests, and security configuration files. `[Multi-Framework]` `Apache-2.0`
- [NIST Metaschema Framework](https://github.com/usnistgov/metaschema) - Schema modeling framework developed by NIST that generates synchronized XML, JSON, and YAML validation schemas backing the OSCAL ecosystem. `[NIST-800-53]` `[Multi-Framework]` `Public-Domain`
- [NIST OSCAL (Open Security Controls Assessment Language)](https://github.com/usnistgov/OSCAL) - Standardized XML, JSON, and YAML schemas developed by NIST for expressing control catalogs, baselines, System Security Plans (SSP), and assessment results. `[NIST-800-53]` `[Multi-Framework]` `Public-Domain`
- [OCI Distribution Specification](https://github.com/opencontainers/distribution-spec) - Open Container Initiative API standard for distributing container images, SBOMs, and cryptographic referrers across registries. `[EU-CRA]` `[SLSA]` `Apache-2.0`
- [OCI Image Specification](https://github.com/opencontainers/image-spec) - Open Container Initiative schema defining interoperable container image manifests, filesystem layers, and cryptographic configuration annotations. `[EU-CRA]` `[CIS]` `Apache-2.0`
- [OCI Runtime Specification](https://github.com/opencontainers/runtime-spec) - Open Container Initiative specification governing container execution state, Linux namespaces, cgroups, and seccomp security boundaries. `[CIS]` `[NIS2]` `Apache-2.0`
- [OCSF Schema (Open Cybersecurity Schema Framework)](https://github.com/ocsf/ocsf-schema) - Vendor-agnostic JSON event schema standardizing security telemetry, audit logs, and compliance posture findings across detection platforms. `[DORA]` `[NIS2]` `Apache-2.0`
- [OpenAPI Specification (OAS)](https://github.com/OAI/OpenAPI-Specification) - Linux Foundation standard defining language-agnostic REST API contracts, payload schemas, and OAuth2/mTLS security requirements. `[Multi-Framework]` `[PCI-DSS]` `Apache-2.0`
- [OpenSSF Security Insights Specification](https://github.com/ossf/security-insights) - Machine-readable YAML schema enabling software projects to publish verifiable attestations of their security governance, vulnerability reporting, and build controls. `[EU-CRA]` `[SLSA]` `Community-Spec-1.0`
- [OpenTelemetry Protocol (OTLP) Specification](https://github.com/open-telemetry/opentelemetry-proto) - Canonical Protocol Buffer schema definitions for transporting traces, metrics, and immutable security audit logs across distributed systems. `[DORA]` `[SOC2/ISO27001]` `Apache-2.0`
- [OpenTelemetry Semantic Conventions](https://github.com/open-telemetry/semantic-conventions) - Standardized attribute naming and schema definitions for logs, traces, and audit events across distributed systems. `[DORA]` `[SOC2/ISO27001]` `Apache-2.0`
- [OpenTelemetry Specification](https://github.com/open-telemetry/opentelemetry-specification) - Cross-language architectural specification governing OpenTelemetry traces, metrics, logs, and immutable audit telemetry SDKs. `[DORA]` `[SOC2/ISO27001]` `Apache-2.0`
- [SPIFFE Specification](https://github.com/spiffe/spiffe) - CNCF open standard defining cryptographic workload identities (SVIDs), trust domains, and short-lived X.509/JWT federation APIs for zero-trust infrastructure.

[Cut here. The rest is in the README at the source.]
