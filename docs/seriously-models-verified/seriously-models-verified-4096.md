# seriously-models-verified

Source-verified audit of frontier LLM benchmark reporting (2021-2026): every number is a verbatim quote on a pinned primary source page

- Source: https://github.com/fabriziosalmi/seriously-models-verified
- Language: Python
- License: MIT

# Seriously, Models? A Source-Verified Audit of Frontier LLM Benchmark Reporting (2021-2026)

Every number in this repository is a verbatim quote on a specific page of a SHA-256-pinned primary source (190 documents: arXiv papers by version, vendor pages and system cards by Wayback Machine capture, GitHub files by commit). 1,083 claims are checked mechanically on every build; a number that cannot be found on its cited page is not published.

## Findings

1. **12 contradictions (class A):** the same model, benchmark and declared protocol carry different published numbers. Median difference 1.1 points, range 0.1 to 9.7. They include a transcription error in a competitor's table, a vendor publishing different numbers for its own model in two papers under identical protocol text, competitors reporting a rival higher or lower than the rival itself, and text that disagrees with the table next to it.
2. **12 protocol asymmetries (class B):** the same model and benchmark under different disclosed protocols. Median difference 6.47 points, range 0.58 to 16.0. The protocol a headline chooses (consensus voting, parallel sampling, a modified prompt, a different scaffold or checkpoint under the same label) moves the reported number by several points.
3. **12 pairs are not comparable (class C)** and are shown only as context: different benchmarks or test sets, unestablished checkpoint identity, or an unstated protocol. No statistic pools classes.

| Case | Class | Model | Benchmark | Published values | Difference (pts) |
| :---: | :---: | :--- | :--- | :--- | :---: |
| [A1](https://github.com/fabriziosalmi/seriously-models-verified/blob/main/DISCREPANCY_AUDIT.md#a1) | A | Minerva 540B | GSM8K (single sample) | 68.5 (Meta (LLaMA-1 TR, Table 7)) vs 58.8 (Google (Minerva TR, Table 3)) | 9.7 |
| [A2](https://github.com/fabriziosalmi/seriously-models-verified/blob/main/DISCREPANCY_AUDIT.md#a2) | A | Mistral 7B | HumanEval (0-shot) | 30.5 (Mistral AI (Mistral 7B TR, Table 2)) vs 26.2 (Mistral AI (Mixtral TR, Table 2)) | 4.3 |
| [A3](https://github.com/fabriziosalmi/seriously-models-verified/blob/main/DISCREPANCY_AUDIT.md#a3) | A | Mistral 7B | MMLU (5-shot) | 62.5 (Mistral AI (Mixtral TR, Table 2)) vs 60.1 (Mistral AI (Mistral 7B TR, Table 2)) | 2.4 |
| [A4](https://github.com/fabriziosalmi/seriously-models-verified/blob/main/DISCREPANCY_AUDIT.md#a4) | A | Mistral 7B | GSM8K (8-shot maj@8) | 52.2 (Mistral AI (Mistral 7B TR, Table 2)) vs 50.0 (Mistral AI (Mixtral TR, Table 2)) | 2.2 |
| [A5](https://github.com/fabriziosalmi/seriously-models-verified/blob/main/DISCREPANCY_AUDIT.md#a5) | A | Claude 3.5 Sonnet (June 2024) | MMLU (5-shot) | 89.9 (Meta (Llama 3 Herd TR, Table 2)) vs 88.7 (Anthropic (Claude 3.5 Sonnet model card addendum, Table 1)) | 1.2 |
| [A6](https://github.com/fabriziosalmi/seriously-models-verified/blob/main/DISCREPANCY_AUDIT.md#a6) | A | Claude 3.5 Sonnet (new, 2024-10-22) | MMLU (0-shot CoT) | 89.3 (Anthropic (October 2024 addendum, Table 7)) vs 88.3 (DeepSeek (DeepSeek-R1 TR v1, Table 4)) | 1.0 |
| [A7](https://github.com/fabriziosalmi/seriously-models-verified/blob/main/DISCREPANCY_AUDIT.md#a7) | A | Chinchilla | MMLU (5-shot) | 67.6 (DeepMind (Chinchilla TR, Table 6 and Section 4.2.2)) vs 67.5 (DeepMind (Chinchilla TR, abstract)) | 0.1 |
| [A8](https://github.com/fabriziosalmi/seriously-models-verified/blob/main/DISCREPANCY_AUDIT.md#a8) | A | PaLM 540B | GSM8K (8-shot chain-of-thought) | 56.9 (Wei et al. (Google), arXiv:2201.11903v6 Table 1) vs 54.0 (Chowdhery et al. (Google), arXiv:2204.02311v5 Table 10) | 2.9 |
| [A9](https://github.com/fabriziosalmi/seriously-models-verified/blob/main/DISCREPANCY_AUDIT.md#a9) | A | GPT-4 | MMLU (5-shot) | 86.5 (TII (Falcon series paper, Table 19), quoting GPT-4 paper) vs 86.4 (OpenAI (GPT-4 Technical Report)) | 0.1 |
| [A10](https://github.com/fabriziosalmi/seriously-models-verified/blob/main/DISCREPANCY_AUDIT.md#a10) | A | GPT-J 6B | HumanEval pass@1 | 11.62 (Chen et al. (Codex paper), Table 1) vs 11.4 (Chen et al. (Codex paper), abstract) | 0.22 |
| [A11](https://github.com/fabriziosalmi/seriously-models-verified/blob/main/DISCREPANCY_AUDIT.md#a11) | A | Llama 2 70B | HumanEval (0-shot pass@1) | 30.5 (Meta (Code Llama paper, v3)) vs 29.9 (Meta (Touvron et al. 2023b, Table 4)) | 0.6 |
| [A12](https://github.com/fabriziosalmi/seriously-models-verified/blob/main/DISCREPANCY_AUDIT.md#a12) | A | GPT-6 Astra | Terminal-Bench 4.0 | 57.9 (OpenAI, GPT-6 Astra launch post (Wayback capture 2026-09-03)) vs 57.7 (OpenAI, GPT-6 Astra launch post (Wayback capture 2026-09-03)) | 0.2 |
| [B1](https://github.com/fabriziosalmi/seriously-models-verified/blob/main/DISCREPANCY_AUDIT.md#b1) | B | Mixtral 8x7B | GSM8K | 74.4 (Mistral AI (Mixtral TR, Table 2)) vs 58.4 (Mistral AI (Mixtral TR, Table 3)) | 16.0 |
| [B2](https://github.com/fabriziosalmi/seriously-models-verified/blob/main/DISCREPANCY_AUDIT.md#b2) | B | OpenAI o3-mini (high) | SWE-bench Verified | 61.0 (OpenAI (GPT-4.5 launch post, Feb 27 2025)) vs 49.3 (OpenAI (GPT-4.1 launch post, Apr 14 2025, appendix)) | 11.7 |
| [B3](https://github.com/fabriziosalmi/seriously-models-verified/blob/main/DISCREPANCY_AUDIT.md#b3) | B | PaLM 2 | GSM8K | 91.0 (Google (PaLM 2 TR, Table 7)) vs 80.7 (Google (PaLM 2 TR, Table 7)) | 10.3 |
| [B4](https://github.com/fabriziosalmi/seriously-models-verified/blob/main/DISCREPANCY_AUDIT.md#b4) | B | Claude Sonnet 5.5 | Terminal-Bench 4.0 | 70.6 (Anthropic (Claude Sonnet 5.5 page)) vs 63.6 (Artificial Analysis (model page, capture 2026-10-16)) | 7.0 |
| [B5](https://github.com/fabriziosalmi/seriously-models-verified/blob/main/DISCREPANCY_AUDIT.md#b5) | B | Claude Opus 5.5 | Terminal-Bench 4.0 | 66.4 (Anthropic (Claude Opus 5.5 page)) vs 59.6 (Artificial Analysis (model page, capture 2026-10-18)) | 6.8 |
| [B6](https://github.com/fabriziosalmi/seriously-models-verified/blob/main/DISCREPANCY_AUDIT.md#b6) | B | Claude 3.7 Sonnet | SWE-bench Verified (489-task subset) | 70.3 (Anthropic (Claude 3.7 Sonnet launch post)) vs 63.7 (Anthropic (Claude 3.7 Sonnet launch post)) | 6.6 |
| [B7](https://github.com/fabriziosalmi/seriously-models-verified/blob/main/DISCREPANCY_AUDIT.md#b7) | B | Gemini Ultra | MMLU | 90.04 (Google (Gemini 1.0 TR, Table 2)) vs 83.7 (Google (Gemini 1.0 TR, Table 2)) | 6.34 |
| [B8](https://github.com/fabriziosalmi/seriously-models-verified/blob/main/DISCREPANCY_AUDIT.md#b8) | B | gpt-4o (2024-05-13) | GPQA (subset not named in the README) | 53.6 (OpenAI (simple-evals README, commit 294cb1f, 2024-05-13)) vs 49.9 (OpenAI (simple-evals README, commit 294cb1f, 2024-05-13)) | 3.7 |
| [B9](https://github.com/fabriziosalmi/seriously-models-verified/blob/main/DISCREPANCY_AUDIT.md#b9) | B | Claude 3.5 Sonnet (June 2024) | MMLU | 90.4 (Anthropic (Claude 3.5 Sonnet model card addendum, Table 1)) vs 88.3 (Anthropic (Claude 3.5 Sonnet model card addendum, Table 1)) | 2.1 |
| [B10](https://github.com/fabriziosalmi/seriously-models-verified/blob/main/DISCREPANCY_AUDIT.md#b10) | B | Claude 3.5 Sonnet (June 2024) | MMLU-Pro | 77.0 (Meta (Llama 3 Herd of Models, Table 2)) vs 75.1 (Anthropic (Claude 3.5 Sonnet (New) & Haiku addendum, Oct 2024, Table 7)) | 1.9 |
| [B11](https://github.com/fabriziosalmi/seriously-models-verified/blob/main/DISCREPANCY_AUDIT.md#b11) | B | Claude Opus 4.6 | SWE-bench Verified | 81.42 (Anthropic, Introducing Claude Opus 4.6) vs 80.84 (Anthropic, Claude Opus 4.6 System Card (Feb 2026)) | 0.58 |
| [B12](https://github.com/fabriziosalmi/seriously-models-verified/blob/main/DISCREPANCY_AUDIT.md#b12) | B | GPT-6 Astra | Terminal-Bench 4.0 | 59.1 (Artificial Analysis model page (Wayback)) vs 57.7 (OpenAI, GPT-6 Astra launch post (Wayback capture 2026-09-03)) | 1.4 |

## Month-by-month dataset

718 verified scores for 229 model names across 70 months (January 2021 to October 2026; 64 months contain at least one verified score). Each score cites its claim. Figure 4 tracks, per benchmark, the highest value published by each month, dated by when the reporting document was public (the first arXiv version when the number is already in it). Protocols differ between points; oracle metrics such as pass@100 are excluded.

[Cut here. The rest is in the README at the source.]
