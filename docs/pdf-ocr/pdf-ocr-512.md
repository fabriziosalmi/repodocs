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

[Cut here. The rest is in the README at the source.]
