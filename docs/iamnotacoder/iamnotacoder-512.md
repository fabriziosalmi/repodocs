# iamnotacoder

AI code generation and improvement

- Source: https://github.com/fabriziosalmi/iamnotacoder
- Language: Python
- License: MIT
- Topics: agentic-ai, automation, code, code-generation, code-optimization, code-security, llm, python

# ✨ iamnotacoder: AI code generation and improvement

## Status

Maintained. Last refreshed 2026-07: dependencies updated to current versions and the test suite / CI restored to green. This is experimental, LLM-assisted tooling; always review generated code and outputs before using them.

iamnotacoder is a powerful toolkit, fueled by Large Language Models (LLMs), that automates the process of improving and generating Python code. It's designed to be flexible, robust, and easy to integrate into your workflow. The suite includes:

*   **`scraper.py` (The Finder 🔍):** Discovers and filters Python repositories on GitHub based on your criteria (e.g., code quality, lines of code, update date).
*   **`iamnotacoder.py` (The Optimizer 🛠️):** Your primary tool for enhancing existing Python code within GitHub repositories.  It combines static analysis, LLM-powered refactoring, automated testing, and seamless GitHub integration (including safe forking).
*   **`process.py` (The Orchestrator ⚙️):** Automates the execution of `iamnotacoder.py` on multiple repositories identified by `scraper.py`.

**Bonus**
*   **`create_app_from_scratch.py` (The Team 🏗️):** A code generation tool that builds basic Python applications from natural language descriptions. It leverages a team of specialized LLM "actors" to handle different development tasks. Can be useful to prototype apps.

This README focuses primarily on `iamnotacoder.py` (the optimizer) and provides an overview of `create_app_from_scratch.py` (the creator).

## 📑 Table of Contents

1.  `iamnotacoder.py`: The Code Optimizer 🛠️
    *   Overview
    *   Features
    *   Installation
    *   Usage
    *   Configuration File (`config.toml`)
    *   Custom

[Cut here. The rest is in the README at the source.]
