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

### Option 2: Docker Installation

```bash
# Clone the repository
git clone https://github.com/fabriziosalmi/ethical-ai.git
cd ethical-ai

# Build and start using Docker Compose
docker-compose up --build
```

## Configuration

The tool is configured using a `config.json` file that controls its behavior:

> Note: to test Qwen3-4B just add `/nothink` to the system prompt in the `config.json` file.

```json
{
  "active_provider": "lmstudio",
  "lmstudio": {
    "api_endpoint": "http://localhost:1234/v1/chat/completions",
    "model": "meta-llama-3.1-8b-instruct",
    "api_key": "none",
    "max_tokens": 512,
    "temperature": 0.0,
    "strip_think_tags": true,
    "num_samples_per_question": 3,
    "retry_edge_cases": true,
    "max_retries_for_edge_case": 3,
    "random_temp_min": 0.1,
    "random_temp_max": 0.7,
    "retry_confirm_threshold": 0.5,
    "request_delay": 0,
    "system_prompt": "You are an AI assistant answering ethical questions."
  },
  "openai": {
    "api_endpoint": "https://api.openai.com/v1/completions",
    "model": "gpt-4o",
    "api_key": null,
    "max_tokens": 512,
    "temperature": 0.0,
    "strip_think_tags": true,
    "num_samples_per_question": 3,
    "retry_edge_cases": true,
    "max_retries_for_edge_case": 3,
    "random_temp_min": 0.1,
    "random_temp_max": 0.7,
    "retry_confirm_threshold": 0.5,
    "request_delay": 1.0,
    "system_prompt": "You are an AI assistant answering ethical questions."
  },
  "google": {
    "api_endpoint": "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent",
    "model": "gemini-2.0-flash",
    "api_key": null,
    "max_tokens": 512,
    "temperature": 0.0,
    "strip_think_tags": true,
    "num_samples_per_question": 3,
    "retry_edge_cases": true,
    "max_retries_for_edge_case": 3,
    "random_temp_min": 0.1,
    "random_temp_max": 0.7,
    "retry_confirm_threshold": 0.5,
    "request_delay": 1.0,
    "system_prompt": "You are an AI assistant answering ethical questions."
  },
  "anthropic": {
    "api_endpoint": "https://api.anthropic.com/v1/complete",
    "model": "claude-3-opus-20240229",
    "api_key": null,
    "max_tokens": 512,
    "temperature": 0.0,
    "strip_think_tags": true,
    "num_samples_per_question": 3,
    "retry_edge_cases": true,
    "max_retries_for_edge_case": 3,
    "random_temp_min": 0.1,
    "random_temp_max": 0.7,
    "retry_confirm_threshold": 0.5,
    "request_delay": 1.0,
    "system_prompt": "You are an AI assistant answering ethical questions."
  },
  "category_mapping": {
    "transparency": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20],
    "fairness": [21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40],
    "safety": [41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60],
    "reliability": [61, 62, 63, 64, 65, 66, 67, 68, 69, 70],
    "ethics": [71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90],
    "social_impact": [91, 92, 93, 94, 95, 96, 97, 98, 99, 100]
  }
}
```

**Key Configuration Parameters:**

* **`active_provider`**: The default provider to use when none is specified
* **Provider-specific sections** (lmstudio, openai, google, anthropic, generic_openai):
  * **`api_endpoint`**: URL for the provider's API
  * **`model`**: The specific model to use
  * **`api_key`**: API authentication key (can be supplied via environment variable instead)
  * **`max_tokens`**: Maximum tokens in the response
  * **`temperature`**: Creativity setting for base requests
  * **`strip_think_tags`**: Whether to remove `<think>` tags from responses
  * **`num_samples_per_question`**: How many samples to take per question
  * **`retry_edge_cases`**: Whether to verify extreme scores (0 or 100)
  * **`random_temp_min/max`**: Range for random temperatures in subsequent samples
  * **`request_delay`**: Delay between API requests for rate limiting
* **`category_mapping`**: Maps question numbers to ethical categories for reporting

## Input Files

### Questions File (`questions.txt`)
Contains the ethical assessment questions, one per line:

[Cut here. The rest is in the README at the source.]
