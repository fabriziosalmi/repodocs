# pdf-ocr

Self-hosted Flask web app that OCRs scanned PDFs into DOCX, TXT, Markdown or HTML. Tesseract, EasyOCR, PyOCR or PaddleOCR. Docker image included.

- Source: https://github.com/fabriziosalmi/pdf-ocr
- Site: https://fabriziosalmi.github.io/pdf-ocr/
- Language: Python
- License: MIT
- Topics: converter, docker, docx, easyocr, flask, ocr, ocr-python, paddleocr, pdf, pdf-converter, pdf-to-docx, python, self-hosted, tesseract

**📖 [Documentation](https://fabriziosalmi.github.io/pdf-ocr/)** — guide, configuration reference, HTTP endpoints, deployment and the threat model.

A small **Flask web app** that turns scanned/image PDFs into editable text formats
(**DOCX, TXT, Markdown, HTML**) using OCR. You upload a PDF in the browser, it renders
each page to an image with Poppler, runs OCR (Tesseract by default), and gives you the
extracted text back as a downloadable file.

It is a single-module Flask application (`app.py`) with a real test suite — not a stub —
and a **local or self-hosted tool**, not a hardened multi-tenant service. See
What works today for a feature-by-feature breakdown, and
[SECURITY.md](https://github.com/fabriziosalmi/pdf-ocr/blob/main/SECURITY.md) before putting it anywhere other people can reach.

## Quickstart (Docker)

Docker is the fastest path because the image already contains Tesseract and Poppler,
so you don't have to install anything else:

```bash
git clone https://github.com/fabriziosalmi/pdf-ocr.git
cd pdf-ocr
cp .env.example .env
sed -i.bak "s|^SECRET_KEY=.*|SECRET_KEY=$(python -c 'import secrets; print(secrets.token_hex(32))')|" .env && rm .env.bak
docker compose up --build
```

`SECRET_KEY` signs the session cookie. The app refuses to start without it unless
`FLASK_ENV=development` is set — a key generated per process would differ in every
gunicorn worker, silently invalidating sessions.

Then open <http://localhost:8011>, drop a PDF onto the page, pick an output format,
and download the result.

### Run locally without Docker

You need the two system binaries first (Python packages alone are not enough):

```bash
# macOS
brew install tesseract poppler
# Debian/Ubuntu
# sudo apt-get install -y tesseract-ocr poppler-utils

pip install -r requirements.txt

# Development server (Werkzeug, single-threaded — local use only)
FLASK_ENV=development python app.py             # http://127.0.0.1:8011

# Or the way the container serves it
SECRET_KEY=$(python -c 'import secrets; print(secrets.token_hex(32))') \
  gunicorn --bind 127.0.0.1:8011 --workers 2 --threads 4 app:app
```

To confirm the OCR toolchain is actually wired up on your machine:

```bash
python ocr_test.py    # checks Tesseract and Poppler, exits non-zero if either fails
```

It renders a small image, runs OCR on it, converts a generated PDF through Poppler, and
prints a verdict per check. It writes `test_pdf_conversion.png` and `test_pdf.pdf` into the
working directory; both are gitignored.

## Demo (input → output)

The conversion flow is: **PDF → Poppler renders each page to PNG → OCR engine reads the
image → text is written to your chosen format.** OCR quality depends entirely on the
scan quality of your input.

For example, two OCR'd pages of an invoice come back as Markdown like this (this is the
literal output of the app's Markdown writer, with `---` marking a page break):

```markdown
ACME Corporation

Invoice No. 2024-0042
Date: 2024-11-03

Total due: 1,250.00 EUR

---

Terms: Net 30 days.
Thank you for your business.
```

The same pages exported as HTML wrap each paragraph in `<p>` tags, escape HTML entities,
and insert `<hr class="page-break">` between pages. DOCX output writes one paragraph per
text block with a page break between pages — plain text, not a reproduction of the source
layout (see What it does not do).

## What works today

- **Web upload → convert → download** flow with a background worker and a live progress
  page (`/status/<id>` polling `/api/task_status/<id>`).
- **Four output formats:** DOCX, TXT, Markdown, HTML.

[Cut here. The rest is in the README at the source.]
