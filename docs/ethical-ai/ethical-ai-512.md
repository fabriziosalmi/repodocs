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
* **Edge Case Retries:** Optionally perform additional queries to confirm extreme scores

[Cut here. The rest is in the README at the source.]
