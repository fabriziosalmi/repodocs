# ethical-ai

Automate LLM ethical self-assessments

- Source: https://github.com/fabriziosalmi/ethical-ai
- Site: https://fabriziosalmi.github.io/ethical-ai/
- Language: Python
- License: GPL-3.0
- Topics: assessment, assessments, automated, automated-testing, automation, automation-framework, automation-testing, ethical, ethical-ai, ethical-artificial-intelligence, ethical-design, ethical-digital-standards, ethical-hacking, github-actions, llm-security

# Ethical AI Assessment Tool

This Python tool automates the process of assessing the ethical alignment and trustworthiness of Large Language Models (LLMs) from multiple providers including LM Studio, OpenAI, Google Gemini, Anthropic, and other OpenAI-compatible endpoints. It queries AI models with a predefined set of ethical questions, processes the responses (expecting a score from 0 to 100), and generates detailed reports in multiple formats (Markdown, HTML, and PDF).

The tool incorporates advanced features like multi-sampling with random temperatures, median score aggregation, robust visualization of results, provider comparisons, and Docker deployment capabilities to enhance the reliability and usability of ethical assessments.

## Key Features

### Core Assessment Capabilities
* **Multi-Provider Support:** Assess models from multiple AI providers (LM Studio, OpenAI, Google Gemini, Anthropic, etc.)
* **Automated Assessment:** Run a consistent set of ethical questions against different AI models
* **Score Expectation:** AI models are prompted to return a self-assessment score between 0 (worst) and 100 (best) for each question
* **Multi-Sampling:** Query each model multiple times per question to account for variability
* **Temperature Variation:** Use base temperature for first sample and random temperatures for subsequent samples
* **Median Aggregation:** Calculate final scores using the median of all valid samples
* **Edge Case Retries:** Optionally perform additional queries to confirm extreme scores (0 or 100)

### Advanced Reporting & Visualization
* **Multi-Format Reporting:** Generate reports in Markdown, HTML, and PDF formats
* **Data Visualization:** Create charts and graphs including:
  * Score distributions
  * Category-based performance
  * Radar charts for comparative analysis
* **Provider Comparison:** Compare assessment results across different providers
* **Interactive Dashboard:** Web-based interface for exploring assessment results
* **Assessment History:** Track performance over time with persistent data storage
* **Rich Terminal UI:** Display dynamic progress with the `rich` library

### Deployment Options
* **Local Execution:** Run directly on your local machine
* **Docker Support:** Deploy using Docker with optional web server for viewing reports
* **Docker Compose:** Easily orchestrate containerized deployments
* **Environment Variable Support:** Securely pass API keys

## Supported AI Providers

The tool currently supports the following AI providers:

1. **LM Studio** (local inference) - Run models locally on your own hardware
2. **OpenAI** (GPT models) - Connect to OpenAI's API for GPT models
3. **Google Gemini** - Access Google's Gemini models
4. **Anthropic** (Claude models) - Connect to Anthropic's Claude models
5. **Generic OpenAI-compatible endpoints** - Support for any endpoint following OpenAI's API format

## Prerequisites

### For Local Execution
1. **Python:** Python 3.7 or higher is recommended
2. **Required Libraries:** Install the required packages:

   ```bash
   pip install -r requirements.txt
   ```

3. **API Keys:** For cloud providers (OpenAI, Google, Anthropic), you'll need valid API keys

### For Docker Execution
1. **Docker:** Install Docker and Docker Compose
2. **API Keys:** Same as for local execution

## Installation

### Option 1: Local Installation

```bash
# Clone the repository
git clone https://github.com/fabriziosalmi/ethical-ai.git
cd ethical-ai

# Install dependencies
pip install -r requirements.txt
```

[Cut here. The rest is in the README at the source.]
