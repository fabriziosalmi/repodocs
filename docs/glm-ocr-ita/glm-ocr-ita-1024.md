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
- **Weights:** [`fabriziosalmi/GLM-OCR-ita-mlx-8bit`](https://huggingface.co/fabriziosalmi/GLM-OCR-ita-mlx-8bit) on Hugging Face. A GGUF of the same fine-tuned weights, for llama.cpp on Linux, Windows and in Docker: [`fabriziosalmi/GLM-OCR-ita-GGUF`](https://huggingface.co/fabriziosalmi/GLM-OCR-ita-GGUF), measured on its own and not shown equivalent ([`docs/HARNESS.md`](https://github.com/fabriziosalmi/glm-ocr-ita/blob/main/docs/HARNESS.md)). **Current release: v1.5.0** ([`CHANGELOG.md`](https://github.com/fabriziosalmi/glm-ocr-ita/blob/main/CHANGELOG.md)).

## Results

### From the original model to v1.5.0

The same test pages read at each step (MLX, M4 16 GB; [`docs/RESULTS.md`](https://github.com/fabriziosalmi/glm-ocr-ita/blob/main/docs/RESULTS.md#release-v150)). The harness is the loop retry and, for PDFs, the text layer; the bands are v1.5.0's.

| Test set | Original | Fine-tuned alone | + harness | **+ bands (v1.5.0)** | Bands against the harness [95% CI] |
|---|---|---|---|---|---|
| XFUND, 50 real Italian forms | 74.6% | 74.9% | 77.7% | **79.9%** | +2.2 [+0.9, +4.0] |
| ocr-bench-v1, 50 stress pages | 83.7% | 91.8% | 91.8% | **96.6%** | +4.8 [+3.1, +6.6] |
| Omni Parse Bench, 80 real PDF pages | 56.0% | 58.2% | 75.5% | **77.2%** | +3.1 [+0.0, +6.9], not worse |
| 200 unseen letters, Italian and English | - | - | 92.4% | **96.1%** | +3.7 [+2.7, +4.8] |

No page lost to the bands on any set; they add about 20% to the time of a page.

Limits: ocr-bench and the letters are this project's own sets, built with the cases the release was improved on; XFUND and Omni Parse Bench are not. The letters were never read by the original model. On Omni Parse Bench, 29 of the 80 pages are read from their PDF text layer, which the bands do not touch.

### Against other OCR models

| 100 test pages, entities read exactly | All | XFUND forms (34) | ocr-bench (33) | Letters (33) |
|---|---|---|---|---|
| **GLM-OCR-ita v1.5.0** | **89.6%** | **80.2%** | **95.3%** | **98.0%** |
| GLM-OCR-ita, model alone | 84.2% | 74.4% | 90.9% | 92.1% |
| MiniCPM-OCR 1.0 with GLM-OCR-ita's harness | 83.1% | 78.0% | 81.4% | 93.1% |
| MiniCPM-OCR 1.0 | 76.8% | 76.4% | 75.4% | 78.9% |
| PaddleOCR-VL-1.6 | 74.5% | 66.8% | 69.3% | 92.1% |
| Xiaomi-OCR-0 | 72.9% | 71.6% | 81.9% | 65.2% |

On the 100 pages MiniCPM-OCR, PaddleOCR-VL and Xiaomi-OCR-0 are each behind v1.5.0 and behind the fine-tuned model alone, with 95% intervals that exclude zero. With the same harness, MiniCPM-OCR stays 6.5 points behind v1.5.0 (-6.5 [-9.9, -3.3]) and ties the model alone.

[Cut here. The rest is in the README at the source.]
