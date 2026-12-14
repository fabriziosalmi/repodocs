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
>

[Cut here. The rest is in the README at the source.]
