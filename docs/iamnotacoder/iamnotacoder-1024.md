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
    *   Custom Prompts
    *   Examples
    *   Workflow
2.  `scraper.py` and `process.py`: The Finder and Orchestrator 🔍⚙️
    *    Overview
    *    Usage
3.  [The Team 🏗️](https://github.com/fabriziosalmi/iamnotacoder/blob/main/docs/theteam.md)
4.  Contributing 🤝
5.  License 📜

## 1. `iamnotacoder.py`: The Code Optimizer 🛠️

### Overview

`iamnotacoder.py` is your go-to tool for automatically improving the quality of existing Python code. It's designed to be a comprehensive solution for:

*   **Enhancing Code Style and Readability:** Makes your code more consistent, readable, and maintainable.
*   **Identifying and Fixing Potential Issues:** Detects potential bugs, security vulnerabilities, and performance bottlenecks.
*   **Generating and Running Tests:** Helps you increase test coverage and ensure code correctness.
*   **Integrating with GitHub:** Streamlines your workflow by automating the process of cloning, branching, committing, and creating pull requests (with safe forking).

### Features (Optimizer)

*   **🤖 Automated Code Improvement:**
    *   Leverages LLMs to suggest and apply code refactorings.
    *   Includes robust retry mechanisms for handling LLM calls and Git operations.
    *   Adapts to different LLM response formats.
*   **🔍 Static Analysis Integration:**
    *   Seamlessly integrates with popular static analysis tools:
        *   [Black](https://github.com/psf/black) (code formatting)
        *   [isort](https://pycqa.github.io/isort/) (import sorting)
        *   [Pylint](https://www.pylint.org/) (code analysis)
        *   [Flake8](https://flake8.pycqa.org/en/latest/) (style guide enforcement)
        *   [Mypy](http://mypy-lang.org/) (static typing)
    *   Allows you to configure which tools to use and exclude.
    *   Caches analysis results for improved performance.
*   **🧪 Automated Test Generation and Execution:**
    *   Generates unit tests using an LLM, increasing your code coverage.
    *   Automatically corrects syntax errors in generated tests.

[Cut here. The rest is in the README at the source.]
