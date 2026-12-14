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

It is a single-module Flask application (`app.py`) with a real test suite —

[Cut here. The rest is in the README at the source.]
