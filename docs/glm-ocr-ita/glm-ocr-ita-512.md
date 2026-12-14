# glm-ocr-ita

GLM-OCR fine-tuned for Italian documents and quantized to 8 bits for MLX on Apple Silicon: Italian +3.7, English +7.1 points, 45% of the size

- Source: https://github.com/fabriziosalmi/glm-ocr-ita
- Site: https://huggingface.co/fabriziosalmi/GLM-OCR-ita-mlx-8bit
- Language: Python
- License: MIT
- Topics: apple-silicon, document-ai, fine-tuning, glm-ocr, italian, italian-ocr, lora, mlx, mlx-vlm, ocr, quantization

**OCR for Italian documents on a Mac.** [GLM-OCR](https://huggingface.co/zai-org/GLM-OCR) fine-tuned for Italian, compressed to 8 bits, run locally on Apple Silicon with MLX. Born-digital PDFs are read from their own text layer, and the model reads only the pages that need it.

The whole story in six pages: [overview (English)](https://github.com/fabriziosalmi/glm-ocr-ita/blob/main/docs/overview-v1.5.0-en.pdf), [panoramica (italiano)](https://github.com/fabriziosalmi/glm-ocr-ita/blob/main/docs/overview-v1.5.0-it.pdf).

- **Better than the original** on real Italian forms, on real forms in four other European languages, and on real PDFs, at **45% of the size** (1.2 GB instead of 2.7) and a third less memory.
- **Measured the hard way.** Every test read is decided before it runs, in [`docs/LEDGER.md`](https://github.com/fabriziosalmi/glm-ocr-ita/blob/main/docs/LEDGER.md), with paired 95% intervals, and every number below is recomputed from the raw outputs by `pytest`. Losses are reported next to gains.
- **Weights:** [`fabriziosalmi/GLM-OCR-ita-mlx-8bit`](https://huggingface.co/fabriziosalmi/GLM-OCR-ita-mlx-8bit) on Hugging Face. A GGUF of the same fine-tuned weights, for llama.cpp on Linux, Windows and in Docker: [`fabriziosalmi/GLM-OCR-ita-GGUF`](https://huggingface.co/fabriziosalmi/GLM-OCR-ita-GGUF), measured on its own and not shown equivalent ([`docs/HARNESS.md`](https://github.com/fabriziosalmi/glm-ocr-ita/blob/main/docs/HARNESS.md)).

[Cut here. The rest is in the README at the source.]
