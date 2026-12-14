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
- [SPIFFE Specification](https://github.com/spiffe/spiffe) - CNCF open standard defining cryptographic workload identities (SVIDs), trust domains, and short-lived X.509/JWT federation APIs for zero-trust infrastructure. `[DORA]` `[NIST-800-53]` `Apache-2.0`
- [TAXII 2.1 Specification (OASIS CTI)](https://github.com/oasis-tcs/cti-taxii2) - OASIS RESTful API and transport specification for exchanging structured cyber threat intelligence and STIX 2.1 indicator collections. `[NIS2]` `[DORA]` `BSD-3-Clause`

### Software Bill of Materials (SBOM, CBOM, SaaSBOM, HBOM)

- [Croissant ML Dataset Metadata Format](https://github.com/mlcommons/croissant) - MLCommons JSON-LD metadata specification for describing machine learning datasets, lineage, and licensing under EU AI Act data governance rules. `[EU-AI-Act]` `[ISO-42001]` `Apache-2.0`
- [CycloneDX Property Taxonomy](https://github.com/CycloneDX/cyclonedx-property-taxonomy) - Official namespace and property taxonomy extending CycloneDX SBOMs with standardized security, AI, and cryptographic metadata fields. `[EU-CRA]` `[NIS2]` `Apache-2.0`
- [CycloneDX Specification](https://github.com/CycloneDX/specification) - OWASP standard for Software, Hardware, Cryptography, and SaaS Bills of Materials (SBOM, HBOM, CBOM, SaaSBOM) with formal vulnerability and compliance attestations. `[EU-CRA]` `[NIS2]` `Apache-2.0`
- [CycloneDX Transparency Exchange API (TEA)](https://github.com/CycloneDX/transparency-exchange-api) - Standard REST API specification for automated discovery and exchange of SBOM, CBOM, VEX, and compliance attestations across supply-chain participants. `[EU-CRA]` `[NIS2]` `Apache-2.0`
- [OmniBOR Specification](https://github.com/omnibor/spec) - Minimalist artifact identity specification constructing reproducible content-addressable dependency graphs across software build trees. `[EU-CRA]` `[SLSA]` `Community-Spec-1.0`
- [Package URL (purl) Specification](https://github.com/package-url/purl-spec) - Universal, URI-based identifier standard for referencing software packages reliably across package managers, SBOM formats, and vulnerability databases. `[EU-CRA]` `[Multi-Framework]` `MIT`
- [packageurl-go](https://github.com/package-url/packageurl-go) - Official Go parser, canonicalizer, and builder implementation of the Package URL (`purl`) specification for SBOM and vulnerability tools. `[EU-CRA]` `[Multi-Framework]` `MIT`
- [SPDX (Software Package Data Exchange)](https://github.com/spdx/spdx-spec) - ISO/IEC 5962:2021 open standard for communicating software bill of materials components, licenses, copyrights, and security references. `[EU-CRA]` `[NIS2]` `Community-Spec-1.0`
- [SPDX 3.0 Model](https://github.com/spdx/spdx-3-model) - Next-iteration domain model for the SPDX standard introducing dedicated profiles for software, AI datasets, build provenance, and licensing. `[EU-CRA]` `[EU-AI-Act]` `Community-Spec-1.0`
- [SPDX License List Data](https://github.com/spdx/license-list-data) - Machine-readable JSON, RDF, and text distributions of the canonical SPDX License List and standard license exceptions. `[EU-CRA]` `[Multi-Framework]` `CC0-1.0`
- [SPDX License List XML](https://github.com/spdx/license-list-XML) - Canonical XML dataset of open-source licenses and exceptions backing SPDX license identifiers across compliance scanners. `[EU-CRA]` `[Multi-Framework]` `CC0-1.0`
- [SPDX Specification Examples](https://github.com/spdx/spdx-examples) - Official reference collection of validated SPDX SBOM documents in JSON, YAML, XML, and tag-value formats for conformance testing. `[EU-CRA]` `[NIS2]` `GPL-3.0`
- [Version Range Specification (vers)](https://github.com/package-url/vers-spec) - Universal URI-based syntax specification for expressing software package version ranges consistently across vulnerability advisories and SBOMs. `[EU-CRA]` `[Multi-Framework]` `MIT`

### Vulnerability, Advisory & Exploitability Formats

- [CISA Known Exploited Vulnerabilities (KEV) Catalog](https://github.com/cisagov/kev-data) - Machine-readable JSON and CSV feed maintained by CISA cataloging vulnerabilities actively exploited in the wild for mandatory remediation prioritization. `[EU-CRA]` `[NIS2]` `CC0-1.0`
- [CISA Vulnrichment](https://github.com/cisagov/vulnrichment) - Machine-readable CVE v5 repository maintained by CISA enriching vulnerability records with SSVC decision trees, CVSS vectors, and CWE mappings. `[EU-CRA]` `[NIS2]` `CC0-1.0`
- [CSAF (Common Security Advisory Framework)](https://github.com/oasis-tcs/csaf) - OASIS standard for publishing and consuming machine-readable security advisories and vulnerability disclosures across software supply chains. `[EU-CRA]` `[NIS2]` `BSD-3-Clause`
- [CSAF Go Tools (gocsaf)](https://github.com/gocsaf/csaf) - Go CLI suite developed with the German Federal Office for Information Security (BSI) for aggregating, verifying, and distributing OASIS CSAF 2.0 security advisories. `[EU-CRA]` `[NIS2]` `Apache-2.0`
- [CVE JSON Record Format Schema](https://github.com/CVEProject/cve-schema) - Official JSON Schema specification for Common Vulnerabilities and Exposures (CVE) v5 records, CVSS vectors, and CWE problem types. `[EU-CRA]` `[NIS2]` `CC0-1.0`
- [GitHub Security Advisory Database](https://github.com/github/advisory-database) - Open-source OSV-formatted vulnerability database covering npm, PyPI, Go, Rust, Maven, NuGet, Composer, and RubyGems ecosystems. `[EU-CRA]` `[NIS2]` `CC-BY-4.0`
- [Go Vulnerability Database (vulndb)](https://github.com/golang/vulndb) - Official Go security advisory database publishing OSV-formatted vulnerability reports with symbol-level call-stack metadata. `[EU-CRA]` `[NIS2]` `BSD-3-Clause`
- [OpenSSF Malicious Packages OSV Dataset](https://github.com/ossf/malicious-packages) - Curated collection of Open Source Vulnerability (OSV) reports tracking confirmed malicious packages across npm, PyPI, RubyGems, and Crates.io. `[EU-CRA]` `[NIS2]` `Apache-2.0`
- [OpenVEX](https://github.com/openvex/spec) - Minimal, interoperable Vulnerability Exploitability eXchange specification for attesting whether a vulnerability listed in an SBOM is exploitable in practice. `[EU-CRA]` `[NIS2]` `CC0-1.0`
- [OSV Schema (Open Source Vulnerability)](https://github.com/ossf/osv-schema) - OpenSSF JSON schema for describing vulnerabilities precisely across open-source ecosystems and commit ranges. `[EU-CRA]` `[NIS2]` `Apache-2.0`
- [Python Packaging Advisory Database](https://github.com/pypa/advisory-database) - Canonical repository of OSV-formatted security advisories for Python packages published on PyPI. `[EU-CRA]` `[NIS2]` `CC-BY-4.0`
- [SARIF (Static Analysis Results Interchange Format)](https://github.com/oasis-tcs/sarif-spec) - OASIS JSON standard unifying the output of static analysis and compliance scanners across CI/CD systems. `[Multi-Framework]` `BSD-3-Clause`
- [Secvisogram](https://github.com/secvisogram/secvisogram) - OASIS CSAF 2.0 reference editor and JSON Schema validator for authoring and signing machine-readable security advisories. `[EU-CRA]` `[NIS2]` `MIT`
- [STIX 2.1 Specification (OASIS CTI)](https://github.com/oasis-tcs/cti-stix2) - Structured Threat Information Expression JSON schema for exchanging cyber threat intelligence and vulnerability indicators. `[NIS2]` `[DORA]` `BSD-3-Clause`

### Provenance & Attestation Specifications

- [C2PA Technical Specifications](https://github.com/c2pa-org/specifications) - Coalition for Content Provenance and Authenticity open standard for binding cryptographic provenance manifests to digital media and AI-generated outputs. `[EU-AI-Act]` `[SLSA]` `CC-BY-4.0`
- [CoRIM (Concise Reference Integrity Manifest)](https://github.com/veraison/corim) - Go library implementing the IETF RATS Concise Reference Integrity Manifest specification for hardware, firmware, and TEE cryptographic measurements. `[EU-CRA]` `[SLSA]` `Apache-2.0`
- [DSSE (Dead Simple Signing Envelope)](https://github.com/secure-systems-lab/dsse) - Cryptographic signature envelope specification designed to sign arbitrary supply-chain metadata and in-toto predicates without canonicalization bugs. `[SLSA]` `[EU-CRA]` `Apache-2.0`
- [EAR (EAT Attestation Results)](https://github.com/veraison/ear) - Go implementation of the IETF RATS Attestation Results for Secure Interactions (AR4SI) token format over CBOR and JSON.

[Cut here. The rest is in the README at the source.]
