# silence

Multi-level AI inference with semantic zoom: routes queries through deterministic, tiny-model and LLM tiers by complexity for cost-aware inference

- Source: https://github.com/fabriziosalmi/silence
- Language: Python
- License: MIT
- Topics: ai-inference, cost-optimization, llm, llm-routing, python, semantic-zoom

**An experimental, multi-level inference router (alpha).**

Silence is a research prototype that routes each query through progressively more
expensive layers — from a deterministic pattern matcher, to lightweight templates, to a
full language model — deciding at each step whether a cheaper layer is confident enough to
answer. It also explores *semantic silence*: treating "not responding yet" as a valid
outcome rather than always producing text.

> ⚠️ **Status: alpha / experimental.** APIs are unstable, several components are early or
> placeholder implementations, and **no benchmarks or performance numbers have been
> published**. Do not use this in production. See Status below.

## Concept

The design borrows the idea of "semantic zoom" (as in map or 3D engines): most requests
can be served at a coarse, cheap level, and you only "zoom in" to heavier machinery when
the cheaper levels are not confident. Silence applies this to inference by organising
generation into tiers and routing by a confidence score.

## Architecture

```
query
  │
  ├─ pre-routing guards (entropy / compression / perplexity)  ── may return SILENCED
  │
  ▼
confidence score
  │  ≥ 0.8 ─────────────▶ L0: deterministic (regex / FAQ / templates)
  │  ≥ 0.6 ─────────────▶ L1: Jinja2 templates with slot filling
  │  <  0.6 ────────────▶ L2: small instruct LLM (optional, disabled by default)
```

- **Router** (`silence/core/router.py`) — scores a query and selects a level. Before
  scoring, optional guards (Shannon entropy, zlib compression ratio, and an

[Cut here. The rest is in the README at the source.]
