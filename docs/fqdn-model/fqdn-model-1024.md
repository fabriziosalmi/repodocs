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
3.  **`api.py` / `predict.py`**: The inference layer. Loads the serialized model to serve predictions via CLI or HTTP API.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/fabriziosalmi/fqdn-model.git
    cd fqdn-model
    ```

2.  **Set up environment:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    pip install -r requirements.txt
    ```

## Usage

### 1. Training (Optional)
If you want to retrain the model with your own data or fresh data from [fabriziosalmi/blacklist](https://github.com/fabriziosalmi/blacklist):

```bash
# 1. Download lists
wget https://raw.githubusercontent.com/fabriziosalmi/blacklist/master/blacklist.txt
wget https://raw.githubusercontent.com/fabriziosalmi/blacklist/master/whitelist.txt

# 2. Augment data (extract features)
python augment.py -i blacklist.txt -o blacklist.json --is_bad Yes
python augment.py -i whitelist.txt -o whitelist.json --is_bad No

# 3. Merge & Train
python merge_datasets.py blacklist.json whitelist.json -o dataset.json
python fqdn_classifier.py dataset.json
```

### 2. Prediction (CLI)
Classify domains directly from your terminal:

```bash
python predict.py google.com
python predict.py malicious-test-domain.xyz
```

### 3. API Serving
Start the server:

```bash
python api.py
```

**Health Check:**

```bash
curl http://localhost:5000/health
```

**Prediction:**

```bash
curl -X POST http://localhost:5000/predict \
     -H "Content-Type: application/json" \
     -d '{"fqdn": "example.com"}'
```

## Configuration

The project uses a hierarchical configuration system:
1.  **Defaults**: Defined in `settings.py`.
2.  **Config File**: Values in `config.ini` override defaults.
3.  **CLI arguments**: Runtime arguments override everything.

See `settings.py` for all available options.

## Testing

Run the test suite:

```bash
pytest tests/
```

## Data Format

The training data consists of two text files:

*   **`whitelist.txt`:** Contains a list of benign FQDNs, one per line.

[Cut here. The rest is in the README at the source.]
