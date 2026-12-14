# fqdn-model

Tiny and fast FQDN classifier to detect malicious domains

- Source: https://github.com/fabriziosalmi/fqdn-model
- Site: https://fabriziosalmi.github.io/fqdn-model/
- Language: Python
- License: MIT
- Topics: blacklist, classifier-model, dataset, domain-blocklist, domains, fqdn, model, training, waf

# FQDN (Fully Qualified Domain Name) Classifier

A Machine Learning classifier for predicting whether an FQDN (Fully Qualified Domain Name) is **benign** or **malicious**.

The project trains a classifier on features extracted from domain analysis (DNS, SSL, HTTP behavior, WHOIS, and lexical properties) and exposes a Flask API for inference.

> **Data Source**: The model can be trained using domain lists from [fabriziosalmi/blacklist](https://github.com/fabriziosalmi/blacklist) or any compatible blacklist/whitelist files.

## Key Features

*   **Feature Extraction**: Extracts ~22 binary/ternary features per domain including DNS record presence, SSL certificate validity, HTTP redirect behavior, HSTS, suspicious keywords, TLD risk, domain length, hyphen/digit counts, and optional WHOIS data.
*   **Multiple Model Types**: Supports Gaussian Naive Bayes, Logistic Regression, and Random Forest (default).
*   **Flask API**: REST API with input validation and health check endpoint.
*   **CLI Prediction**: Classify domains directly from the terminal using `predict.py`.
*   **Centralized Configuration**: All settings managed via `settings.py` with `config.ini` override support.
*   **Multithreaded Extraction**: Concurrent domain analysis using a configurable thread pool.

## Architecture

The project consists of three main components:

1.  **`augment.py`**: The ETL pipeline. Enriches raw FQDN lists with analysis features (DNS, HTTP, SSL, WHOIS) and writes a JSON dataset.
2.  **`fqdn_classifier.py`**: The training script. Trains a model on the augmented dataset and serializes it using `joblib`.
3.  **`api.py` / `predict.py`**: The inference layer.

[Cut here. The rest is in the README at the source.]
