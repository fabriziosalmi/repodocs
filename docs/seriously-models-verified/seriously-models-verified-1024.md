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

[Cut here. The rest is in the README at the source.]
