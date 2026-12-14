# ai-dependency-guard

Automatically scans your PRs and commits to ensure no LLM-hallucinated packages enter your dependency tree

- Source: https://github.com/fabriziosalmi/ai-dependency-guard
- Language: Python
- License: MIT
- Topics: dependency-management, devsecops, github-actions, hallucination-detection, llm-safety, llm-security, python, security-tools, slopsquatting, supply-chain-security

## Table of Contents
- Overview
- Architecture
- Prerequisites
- Usage Instructions
- Expected Output
- Technical Specifications
- Troubleshooting
- Support Policy and License

## Overview
AI Dependency Guard is an automated, zero-dependency GitHub Action designed to mitigate the risk of Phantom Dependency Squatting within Continuous Integration (CI) pipelines.

Large Language Models (LLMs) utilized for code generation frequently hallucinate non-existent dependencies within production manifests (`requirements.txt` and `package.json`). When developers commit these fabricated namespaces to a version control system, the repository becomes vulnerable to supply chain attacks. Threat actors can register these hallucinated names on public registries, resulting in arbitrary code execution during subsequent downstream builds.

This action parses dependency manifests during the Pull Request or push phases and performs real-time validation against the official PyPI and npm Application Programming Interfaces (APIs). The CI pipeline fails deterministically when it detects a hallucinated dependency.

## Architecture

The action employs a dual-validation mechanism to ensure comprehensive protection:

```mermaid
flowchart TD
    A[Extract Dependency from Manifest] --> B{Exists in Blocklist?}
    B -- Yes --> C[Fail CI: Known Squatted Package]
    B -- No --> D[Query Official Registry API]
    D -- HTTP 200 OK --> E[Pass: Valid Package]
    D -- HTTP 404 Not Found --> F[Fail CI: Hallucinated Package]
    D -- HTTP 5xx Timeout --> G[Pass: Fail-Open Assumption]
```

[Cut here. The rest is in the README at the source.]
