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
    *   Executes tests using `pytest`.
    *   Reports code coverage and lets you set minimum coverage thresholds.
*   **🐙 GitHub Integration:**
    *   Clones repositories (using shallow clones for efficiency).
    *   Creates new branches for your improvements.
    *   Generates detailed, customizable commit messages.
    *   Creates pull requests directly on GitHub.
    *   **🛡️ Forking Support:** Automatically forks the target repository for a safe, non-destructive workflow.
*   **⚙️ Configuration:**
    *   Supports configuration via TOML files for easy setup.
    *   Command-line options override configuration file settings.
*   **✨ Other Key Features:**
    *   **Dry Run Mode:** Performs all analysis and improvement steps, but doesn't commit, push, or create pull requests.
    *   **Local Commit Mode:** Makes changes and commits locally, but skips pull request creation.
    *   **Customizable LLM Prompts:** Tailor the LLM's behavior with custom prompts for different improvement categories (style, maintenance, security, performance, and tests).
    *   **Comprehensive Reports:** Generates detailed text and JSON reports summarizing changes, analysis results, and test outcomes.
    *   **Robust Error Handling:** Includes extensive error handling and informative error messages.
    *   **Progress Indicators:** Provides visual progress bars and console output using the `rich` library.
    *   **Fast Mode:** Reduces delays for faster execution (useful for quick checks).
    *   **Local LLM Support:** Integrates with local LLMs (e.g., LM Studio) via the OpenAI API.
    *   **Configurable Line Length:** Enforces a maximum line length (defaults to the PEP 8 standard of 79 characters).
    *   **Output File Options:** Save modified files to a different path than the original.

### Installation (Optimizer)

1.  **Clone the Repository:**

    ```bash
    git clone <your_iamnotacoder_repo_url>
    cd iamnotacoder
    ```

2.  **Install Dependencies:**

    ```bash
    pip install -r requirements.txt
    pip install black isort pylint flake8 mypy pytest pytest-cov  # Static analysis & testing tools
    ```

    Your `requirements.txt` should include at least:

    ```
    click
    openai
    toml
    GitPython
    rich
    PyGithub
    requests
    ```

### Usage (Optimizer)

**Basic Command Structure:**

```bash
python iamnotacoder.py --repo <repository_url> --files <file_paths> --branch <target_branch> --token <github_token> [options]
```

**Required Argument:**

*   `--files` (`-f`): 📄 Comma-separated paths to the Python files you want to improve (e.g., `src/module1.py,src/module2.py`).

**Required together, to work against a remote repository:**

These are optional: without them the tool improves the files where they are, on
your machine, and commits nothing.

*   `--repo` (`-r`): 🐙 The URL of the GitHub repository (e.g., `https://github.com/user/repo`).
*   `--branch` (`-b`): 🌿 The target branch in the repository (e.g., `main`, `develop`).
*   `--token` (`-t`): 🔑 Your GitHub Personal Access Token (PAT) with the `repo` scope.

**Common Options:**

*   `--config`: ⚙️ Path to a TOML configuration file. It has no short flag: `-c` is `--min-coverage`.
*   `--tools` (`-T`): 🛠️ Comma-separated list of static analysis tools to use (default: `black,isort,pylint,flake8,mypy`).
*   `--exclude-tools` (`-e`): ❌ Comma-separated list of tools to exclude.
*   `--llm-model` (`-m`): 🧠 The LLM model to use (default: `qwen2.5-coder-14b-instruct-mlx`). Supports both OpenAI and local LLM models.
*   `--llm-temperature` (`-temp`): 🔥 The temperature for the LLM (default: 0.2). Higher values increase randomness.
*   `--llm-custom-prompt` (`-p`): 📝 Path to a directory containing your custom prompt files (e.g., `prompt_style.txt`).
*   `--min-coverage` (`-c`): 📊 Minimum code coverage threshold (as a percentage).
*   `--no-dynamic-analysis`: 🚫 Disable test generation and execution.
*   `--dry-run`: 👀 Perform a dry run without making any actual changes (no commits, pushes, or pull requests).

[Cut here. The rest is in the README at the source.]
