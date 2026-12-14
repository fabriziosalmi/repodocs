# newsgator

Yet another RSS feed aggregator with LLM powers.

- Source: https://github.com/fabriziosalmi/newsgator
- Site: https://fabriziosalmi.github.io/newsgator/
- Language: Python
- License: MIT
- Topics: aggregator, content-rewrite, llm, news, news-aggregator, rss

**An intelligent RSS feed aggregator that transforms news into beautiful newspaper-style publications**

Newsgator is an advanced RSS feed aggregator that collects news from various sources, analyzes content for similarity, uses LLM to translate and rewrite content in Italian, and publishes beautifully styled newspaper-like HTML and RSS feeds.

## 📖 Table of Contents

- Demo
- Features
- Quick Start
- Prerequisites
- Installation
- Configuration
- Usage
- GitHub Pages Publishing
- Customization
- Project Structure
- Performance & Limitations
- Troubleshooting
- FAQ
- Contributing
- License

## 🎬 Demo

Newsgator transforms RSS feeds into beautiful, newspaper-style web pages:

*Example of generated newspaper-style HTML output with Italian news articles*

## Features

- **🔄 RSS Feed Collection**: Fetches and parses RSS feeds from multiple news sources
- **🧠 Content Analysis**: Groups similar articles using natural language processing techniques
- **🌐 LLM Translation & Rewriting**: Translates content to Italian and rewrites it in a journalistic style
  - Supports both OpenAI models and local LM Studio models (including phi-4-mini-instruct)
- **📰 Newspaper-Style HTML**: Generates beautifully formatted HTML with a classic newspaper design
- **📡 RSS Feed Generation**: Creates an RSS feed of translated and processed articles
- **🐳 Docker Support**: Run in a container with a built-in web server to view the content

## 🚀 Quick Start

Get Newsgator running in under 5 minutes:

```bash
# Clone the repository
git clone https://github.com/fabriziosalmi/newsgator.git
cd newsgator

# Option 1: Using Docker (recommended)
docker build -t newsgator .
docker run -p 8080:8080 newsgator
# Visit http://localhost:8080 to see your newspaper!

# Option 2: Install locally
pip install -e .
python main.py
# Open docs/index.html in your browser
```

> **Note**: For LLM functionality, you'll need either OpenAI API access or a local LM Studio instance running.

## 📋 Prerequisites

### System Requirements

- **Python**: 3.8 or higher
- **Memory**: At least 2GB RAM (4GB recommended for large feeds)
- **Storage**: 500MB free space for dependencies and generated content
- **Network**: Internet connection for RSS feeds and LLM API calls

### LLM Requirements (choose one)

**Option A: OpenAI API** (easier setup)
- OpenAI API key with sufficient credits
- Models supported: GPT-4, GPT-3.5-turbo, or newer

**Option B: Local LM Studio** (free, privacy-focused)
- [LM Studio](https://lmstudio.ai/) installed and running
- phi-4-mini-instruct model downloaded (or compatible model)
- At least 8GB RAM for model inference

### Optional

- **Docker**: For containerized deployment (recommended)
- **Git**: For version control and GitHub Pages publishing

## Installation

### Option 1: Install from source

1. Clone the repository:

   ```
   git clone https://github.com/fabriziosalmi/newsgator.git
   cd newsgator
   ```

2. Create and activate a virtual environment:

   ```
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install the package in development mode:

   ```
   pip install -e .
   ```

### Option 2: Using Docker

1. Clone the repository:

   ```
   git clone https://github.com/fabriziosalmi/newsgator.git
   cd newsgator
   ```

2. Build the Docker image:

   ```
   docker build -t newsgator .
   ```

3. Run the container (make sure LM Studio is running locally first):

   ```
   docker run -p 8080:8080 newsgator
   ```

   Or with OpenAI:

   ```
   docker run -p 8080:8080 -e LLM_PROVIDER="openai" -e OPENAI_API_KEY="your-api-key-here" newsgator
   ```

## Configuration

### LLM Options

Newsgator supports two options for the LLM provider:

[Cut here. The rest is in the README at the source.]
