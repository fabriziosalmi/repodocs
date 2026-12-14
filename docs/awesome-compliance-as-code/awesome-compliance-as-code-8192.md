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
- [EAR (EAT Attestation Results)](https://github.com/veraison/ear) - Go implementation of the IETF RATS Attestation Results for Secure Interactions (AR4SI) token format over CBOR and JSON. `[EU-CRA]` `[SLSA]` `Apache-2.0`
- [IETF SCITT Architecture](https://github.com/ietf-wg-scitt/draft-ietf-scitt-architecture) - IETF Supply Chain Integrity, Transparency, and Trust working group specification for append-only transparency services and signed receipts. `[EU-CRA]` `[SLSA]` `BSD-2-Clause`
- [in-toto Attestation Framework](https://github.com/in-toto/attestation) - Vendor-neutral specifications and schemas for cryptographically verifiable software supply-chain step metadata and predicates. `[EU-CRA]` `[SLSA]` `Apache-2.0`
- [Notary Project Specifications](https://github.com/notaryproject/specifications) - Open standard defining X.509 and COSE cryptographic signature envelopes, trust stores, and verification policies for OCI registry artifacts. `[EU-CRA]` `[SLSA]` `Apache-2.0`
- [Sigstore Protobuf Specs](https://github.com/sigstore/protobuf-specs) - Protocol Buffer and JSON schema definitions for Sigstore cryptographic bundles, verification material, and transparency log entries. `[EU-CRA]` `[SLSA]` `Apache-2.0`
- [SLSA (Supply-chain Levels for Software Artifacts)](https://github.com/slsa-framework/slsa) - Security framework and provenance specification defining verifiable build integrity levels for software artifacts. `[SLSA]` `[EU-CRA]` `Community-Spec-1.0`
- [TUF (The Update Framework) Specification](https://github.com/theupdateframework/specification) - CNCF specification designing compromise-resilient software repository metadata, threshold signatures, and role delegations. `[EU-CRA]` `[SLSA]` `Community-Spec-1.0`
- [Uptane Standard](https://github.com/uptane/uptane-standard) - Compromise-resilient software update security framework designed for automotive, embedded, and IoT systems subject to statutory safety rules. `[EU-CRA]` `[NIS2]` `Community-Spec-1.0`

## 2. Policy-as-Code (PaC) Engines & Domain Languages

Evaluation engines that process structured inputs (ASTs, JSON, admission requests, infrastructure plans) and emit deterministic allow/deny decisions.

### General-Purpose Policy & Constraint Engines

- [Buf CLI](https://github.com/bufbuild/buf) - Protocol Buffer schema linter and breaking-change detector enforcing API contract invariants and wire-format compatibility in CI pipelines. `[Multi-Framework]` `[DORA]` `Apache-2.0`
- [Cedar](https://github.com/cedar-policy/cedar) - Formally verified policy language and evaluation engine developed for fine-grained permissions and automated mathematical reasoning over authorization policies. `[NIST-800-53]` `[SOC2/ISO27001]` `Apache-2.0`
- [Cedar Formal Specification](https://github.com/cedar-policy/cedar-spec) - Formal mathematical models and Lean verification proofs guaranteeing soundness and safety of the Cedar policy evaluation engine. `[NIST-800-53]` `[SOC2/ISO27001]` `Apache-2.0`
- [cedar-go](https://github.com/cedar-policy/cedar-go) - Native Go implementation of the Cedar policy evaluation engine for embedding fine-grained authorization checks into cloud-native services. `[NIST-800-53]` `[SOC2/ISO27001]` `Apache-2.0`
- [cedar-java](https://github.com/cedar-policy/cedar-java) - Official Java bindings and JVM integration library for the formally verified Cedar authorization policy engine. `[NIST-800-53]` `[SOC2/ISO27001]` `Apache-2.0`
- [CEL (Common Expression Language) Spec](https://github.com/cel-expr/cel-spec) - Non-Turing-complete expression language specification designed for fast, safe, embedded policy evaluation inside Kubernetes and RPC gateways. `[Multi-Framework]` `Apache-2.0`
- [cel-go](https://github.com/cel-expr/cel-go) - Reference Go implementation of the Common Expression Language for evaluating linear-time compliance and admission expressions. `[Multi-Framework]` `Apache-2.0`
- [cel-rust](https://github.com/cel-rust/cel-rust) - Native Rust interpreter for the Common Expression Language (CEL) enabling memory-safe, linear-time policy evaluation in Rust services. `[Multi-Framework]` `MIT`
- [Crossplane](https://github.com/crossplane/crossplane) - CNCF cloud-native control plane framework that enforces declarative infrastructure compositions, drift reconciliation, and validation schemas via Kubernetes CRDs. `[DORA]` `[NIS2]` `Apache-2.0`
- [CUE](https://github.com/cue-lang/cue) - Strongly typed constraint and data validation language based on lattice logic for unifying schemas, configurations, and compliance rules. `[Multi-Framework]` `Apache-2.0`
- [cvc5](https://github.com/cvc5/cvc5) - Automated theorem prover and Satisfiability Modulo Theories (SMT) solver used to mathematically verify cloud IAM policies and Cedar invariants. `[NIST-800-53]` `[Multi-Framework]` `BSD-3-Clause`
- [Dhall Configuration Language](https://github.com/dhall-lang/dhall-haskell) - Programmable, non-Turing-complete configuration language with static types and guaranteed termination for generating verified infrastructure policies. `[Multi-Framework]` `BSD-3-Clause`
- [Jsonnet](https://github.com/google/jsonnet) - Hermetic data-templating and constraint language for synthesizing deterministic JSON, YAML, and Kubernetes configuration manifests. `[Multi-Framework]` `Apache-2.0`
- [KCL (Kubernetes Configuration Language)](https://github.com/kcl-lang/kcl) - CNCF constraint-based record and functional language designed for validating cloud-native configurations and policy schemas in CI. `[Multi-Framework]` `[CIS]` `Apache-2.0`
- [Nickel](https://github.com/nickel-lang/nickel) - Configuration and policy language with gradual typing and contract verification for generating validated infrastructure manifests. `[Multi-Framework]` `MIT`
- [Open Policy Agent (OPA)](https://github.com/open-policy-agent/opa) - General-purpose policy engine using the declarative Rego language to decouple policy evaluation from application and infrastructure services. `[Multi-Framework]` `Apache-2.0`
- [Pkl](https://github.com/apple/pkl) - Configuration-as-code language with rich type and constraint validation capable of rendering verified JSON, YAML, XML, and property files. `[Multi-Framework]` `Apache-2.0`
- [Protovalidate](https://github.com/bufbuild/protovalidate) - Protocol Buffer validation library powered by Common Expression Language (CEL) constraints for enforcing schema invariants at RPC boundaries. `[Multi-Framework]` `Apache-2.0`
- [Regal](https://github.com/open-policy-agent/regal) - Linter and language server for Open Policy Agent Rego policies that enforces correctness, performance, and style rules across policy repositories. `[Multi-Framework]` `Apache-2.0`
- [Regorus](https://github.com/microsoft/regorus) - Fast, lightweight Rust implementation of the Open Policy Agent Rego evaluation engine suitable for embedded and WebAssembly environments. `[Multi-Framework]` `MIT`
- [Starlark-Go](https://github.com/google/starlark-go) - Go interpreter for the hermetic, deterministic Starlark configuration dialect used to embed side-effect-free policy evaluation in build and CI systems. `[Multi-Framework]` `BSD-3-Clause`
- [Wasmtime](https://github.com/bytecodealliance/wasmtime) - Bytecode Alliance WebAssembly runtime with capability-based WASI sandboxing used to execute isolated OPA and Kubewarden compliance policies. `[Multi-Framework]` `[EU-CRA]` `Apache-2.0`
- [Z3 Theorem Prover](https://github.com/Z3Prover/z3) - High-performance SMT constraint solver developed by Microsoft Research for formal verification of network reachability and access control policies. `[NIST-800-53]` `[Multi-Framework]` `MIT`

### Kubernetes Admission & Policy Controllers

- [Capsule](https://github.com/projectcapsule/capsule) - Kubernetes multi-tenancy and policy operator that enforces namespace isolation, resource quotas, ingress hostnames, and container registry allowlists. `[NIS2]` `[CIS]` `Apache-2.0`
- [cert-manager csi-driver](https://github.com/cert-manager/csi-driver) - Container Storage Interface (CSI) driver for cert-manager that provisions short-lived X.509 mTLS workload certificates directly into pod filesystems. `[DORA]` `[NIS2]` `Apache-2.0`
- [Chainsaw](https://github.com/kyverno/chainsaw) - Declarative end-to-end testing tool for Kubernetes operators and admission controllers to verify that compliance policies reject non-conformant workloads. `[NIS2]` `[DORA]` `Apache-2.0`
- [Connaisseur](https://github.com/sse-secure-systems/connaisseur) - Kubernetes mutating admission controller that verifies container image signatures and Cosign/Notary attestations before pinning digests at deployment. `[EU-CRA]` `[SLSA]` `Apache-2.0`
- [Fairwinds Gemini](https://github.com/FairwindsOps/gemini) - Kubernetes operator that automates VolumeSnapshot creation and retention schedules to enforce disaster-recovery backup policies. `[DORA]` `[SOC2/ISO27001]` `Apache-2.0`
- [Gatekeeper (OPA)](https://github.com/open-policy-agent/gatekeeper) - Customizable Kubernetes admission webhook and audit controller that enforces CRD-based OPA policies across clusters. `[NIS2]` `[DORA]` `Apache-2.0`
- [kube-mgmt](https://github.com/open-policy-agent/kube-mgmt) - Sidecar controller that synchronizes Kubernetes ConfigMaps and cluster resources into Open Policy Agent instances for policy evaluation. `[NIS2]` `[CIS]` `Apache-2.0`
- [Kubewarden Admission Controller](https://github.com/kubewarden/adm-controller) - Kubernetes policy controller that manages and executes WebAssembly (Wasm) admission policies written in Rust, Go, Rego, or CEL. `[NIS2]` `[CIS]` `Apache-2.0`
- [Kyverno](https://github.com/kyverno/kyverno) - Cloud-native policy engine designed for Kubernetes that validates, mutates, generates, and verifies resource configurations and image signatures using declarative YAML. `[NIS2]` `[DORA]` `Apache-2.0`
- [OPA Constraint Framework](https://github.com/open-policy-agent/frameworks) - Library backing OPA Gatekeeper that implements extensible ConstraintTemplates and CRD-driven policy evaluation. `[NIS2]` `[DORA]` `Apache-2.0`
- [OPA Envoy Plugin](https://github.com/open-policy-agent/opa-envoy-plugin) - Envoy External Authorization (`ext_authz`) gRPC plugin built on Open Policy Agent for enforcing L7 API access and mTLS policies across service meshes. `[NIS2]` `[DORA]` `Apache-2.0`
- [Pepr](https://github.com/defenseunicorns/pepr) - TypeScript Kubernetes controller framework for authoring strongly typed admission validation, mutation, and continuous runtime compliance policies. `[NIST-800-53]` `[CIS]` `Apache-2.0`
- [Policy Reporter (Kyverno)](https://github.com/kyverno/policy-reporter) - Observability and reporting toolkit that aggregates Kubernetes `PolicyReport` CRDs from Kyverno, Trivy, and Falco into Prometheus metrics and audit dashboards. `[NIS2]` `[DORA]` `MIT`
- [Ratify (Notary Project)](https://github.com/notaryproject/ratify) - Kubernetes admission verification engine that validates container signatures, SBOMs, and vulnerability reports prior to pod admission. `[EU-CRA]` `[SLSA]` `Apache-2.0`
- [Sigstore Policy Controller](https://github.com/sigstore/policy-controller) - Kubernetes admission controller that enforces Cosign container image signatures, Fulcio identities, and attested SBOM policies before pod scheduling. `[EU-CRA]` `[SLSA]` `Apache-2.0`

### Fine-Grained Authorization & Access Control Engines

- [Apache Casbin](https://github.com/apache/casbin) - Authorization library supporting ACL, RBAC, ABAC, and ReBAC access control models across Go, Python, Java, Rust, and Node.js. `[NIST-800-53]` `[SOC2/ISO27001]` `Apache-2.0`
- [Apache Ranger](https://github.com/apache/ranger) - Centralized security framework for defining, administering, and auditing fine-grained data access policies across Hadoop, SQL, and lakehouse platforms. `[GDPR]` `[DORA]` `Apache-2.0`
- [Authelia](https://github.com/authelia/authelia) - Open-source authentication and authorization server providing OpenID Connect 1.0, WebAuthn MFA, and declarative per-resource access control policies. `[NIS2]` `[SOC2/ISO27001]` `Apache-2.0`
- [Casbin-RS](https://github.com/apache/casbin-rs) - Native Rust implementation of the Apache Casbin authorization library supporting ACL, RBAC, and ABAC access control models with minimal memory overhead. `[NIST-800-53]` `[SOC2/ISO27001]` `Apache-2.0`
- [Cerbos](https://github.com/cerbos/cerbos) - Stateless, cloud-native access control decision engine that evaluates context-aware YAML authorization policies via gRPC and REST APIs. `[SOC2/ISO27001]` `[NIST-800-53]` `Apache-2.0`
- [jCasbin](https://github.com/apache/casbin-jcasbin) - Official Java authorization library for Apache Casbin supporting ACL, RBAC, and ABAC access control enforcement across JVM services. `[NIST-800-53]` `[SOC2/ISO27001]` `Apache-2.0`
- [node-casbin](https://github.com/apache/casbin-node-casbin) - Official Node.js and TypeScript authorization library implementing Apache Casbin RBAC, ABAC, and ReBAC policy evaluation. `[NIST-800-53]` `[SOC2/ISO27001]` `Apache-2.0`
- [OAuth2 Proxy](https://github.com/oauth2-proxy/oauth2-proxy) - Identity-aware reverse proxy that authenticates HTTP requests against OIDC Providers and enforces group, role, and email-domain access rules. `[NIS2]` `[SOC2/ISO27001]` `MIT`
- [OPAL (Open Policy Administration Layer)](https://github.com/permitio/opal) - Event-driven administration layer for Open Policy Agent and Cedar that synchronizes real-time policy and authorization data updates to edge engines. `[SOC2/ISO27001]` `[Multi-Framework]` `Apache-2.0`
- [OpenFGA](https://github.com/openfga/openfga) - Relationship-based access control (ReBAC) and authorization engine inspired by Google Zanzibar with auditable authorization modeling. `[SOC2/ISO27001]` `[NIST-800-53]` `Apache-2.0`
- [OpenFGA CLI](https://github.com/openfga/cli) - Command-line interface for validating, testing, and running declarative unit assertions against OpenFGA relationship-based authorization models in CI. `[SOC2/ISO27001]` `[NIST-800-53]` `Apache-2.0`
- [OpenFGA Language & Parser](https://github.com/openfga/language) - Multi-language parser and schema validator for transforming OpenFGA authorization DSL models into auditable JSON syntax trees. `[SOC2/ISO27001]` `[NIST-800-53]` `Apache-2.0`
- [Ory Hydra](https://github.com/ory/hydra) - Cloud-native OAuth 2.0 and OpenID Connect server certified by the OpenID Foundation for issuing cryptographic access tokens. `[NIS2]` `[PCI-DSS]` `Apache-2.0`
- [Ory Keto](https://github.com/ory/keto) - Open-source implementation of Google Zanzibar providing gRPC and REST APIs for relationship-based access control and permission checks. `[SOC2/ISO27001]` `[NIST-800-53]` `Apache-2.0`
- [Ory Kratos](https://github.com/ory/kratos) - Headless cloud-native identity and user management engine enforcing JSON Schema identity traits, passkeys, and MFA flows. `[NIS2]` `[GDPR]` `Apache-2.0`
- [Ory Oathkeeper](https://github.com/ory/oathkeeper) - Cloud-native Identity and Access Proxy (IAP) that authenticates, authorizes, and mutates incoming HTTP traffic using declarative rules. `[NIS2]` `[DORA]` `Apache-2.0`
- [Permify](https://github.com/Permify/permify) - Zanzibar-inspired authorization service with a domain-specific schema language for modeling RBAC, ABAC, and ReBAC permissions. `[SOC2/ISO27001]` `[NIST-800-53]` `AGPL-3.0`
- [Pomerium](https://github.com/pomerium/pomerium) - CNCF identity-aware zero-trust access proxy that enforces continuous per-request authentication and Policy Language authorization checks. `[NIS2]` `[DORA]` `Apache-2.0`
- [PyCasbin](https://github.com/apache/casbin-pycasbin) - Official Python authorization library implementing Apache Casbin ACL, RBAC, and ABAC policy enforcement for web APIs and data services. `[NIST-800-53]` `[SOC2/ISO27001]` `Apache-2.0`
- [SpiceDB](https://github.com/authzed/spicedb) - Open-source, Zanzibar-inspired database and policy engine for storing and evaluating fine-grained permissions across distributed applications. `[SOC2/ISO27001]` `[NIST-800-53]` `Apache-2.0`
- [Topaz](https://github.com/aserto-dev/topaz) - Fine-grained authorization service combining Open Policy Agent policy evaluation with a Zanzibar directory graph. `[SOC2/ISO27001]` `[NIST-800-53]` `Apache-2.0`
- [zed (AuthZed CLI)](https://github.com/authzed/zed) - Official command-line client for validating SpiceDB permission schemas, running relationship assertions, and auditing access graphs in CI. `[SOC2/ISO27001]` `[NIST-800-53]` `Apache-2.0`

[Cut here. The rest is in the README at the source.]
