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
  scoring, optional guards (Shannon entropy, zlib compression ratio, and an n-gram
  perplexity check) can short-circuit a query to a `SILENCED` decision.
- **Silence engine** (`silence/core/silence_engine.py`) — maps a confidence (and a simple
  risk heuristic) to one of five states: `YES`, `NO`, `DUNNO`, `PROBABLE`, `WAITING`.
- **Generators** (`silence/core/generators/`) — `L0DeterministicGenerator` (regex + FAQ),
  `L1TemplateGenerator` (Jinja2 templates), and `L2LLMGenerator` (Hugging Face
  `transformers`, defaults to `Qwen2-0.5B-Instruct`, off by default because it needs a
  model download).

## Components in this repository

These modules exist and are covered by unit tests; maturity varies (see Status).

- **Proactive observers** (`silence/proactive/`) — a file watcher, git monitor, cursor
  tracker, execution monitor, and time contextualizer, plus an orchestrator and an
  intent/preemptive-generation layer that aggregate workspace signals.
- **Learning loop** (`silence/learning/`) — logs queries/feedback, extracts query
  patterns (k-means over embeddings), and a distillation engine that (in simulation)
  proposes promoting frequent, high-accuracy patterns to cheaper levels.
- **A/B testing** (`silence/testing/ab_manager.py`) — experiment/variant allocation and
  result recording.
- **Monitoring** (`silence/monitoring/`) — a metrics collector, a Prometheus exporter with
  a `/metrics` endpoint, and an SLO monitor.
- **Resilience** (`silence/resilience/`) — circuit breaker, token-bucket rate limiter, and
  retry-with-backoff helpers.
- **Distributed cache** (`silence/cache/distributed_cache.py`) — a Redis-backed cache with
  client-side sharding.
- **API** (`silence/api/`) — a FastAPI app and a WebSocket handler exposing the router.

## Installation

```bash
git clone https://github.com/fabriziosalmi/silence.git
cd silence

python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

pip install -e ".[dev]"
pre-commit install
```

Note: installing pulls `torch`, `transformers`, and `sentence-transformers`, which are
large.

[Cut here. The rest is in the README at the source.]
