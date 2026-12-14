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

*   **Feature Extraction**: Extracts ~22 binary/ternary features per domain including DNS record presence

[Cut here. The rest is in the README at the source.]
