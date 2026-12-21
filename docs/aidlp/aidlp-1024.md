# aidlp

Data Loss Prevention (DLP) for LLM endpoints.

- Source: https://github.com/fabriziosalmi/aidlp
- Site: https://fabriziosalmi.github.io/aidlp/
- Language: Python
- License: MIT
- Topics: ai-security, data-loss-prevention, dlp, llm-security, mitmproxy, presidio, privacy, proxy, spacy

**AI DLP Proxy (`aidlp`)** is an HTTP/HTTPS Data Loss Prevention gateway built on `mitmproxy`, `FlashText`, and `Microsoft Presidio`. It intercepts outbound requests to LLM providers (such as OpenAI, Anthropic, or internal inference endpoints), redacts secrets and PII in real time without corrupting JSON schemas, and fails closed on engine errors.

Full documentation and interactive guides live at **[fabriziosalmi.github.io/aidlp](https://fabriziosalmi.github.io/aidlp/)**.

> [!IMPORTANT]
> **Security defaults since 2.0.0 and 3.0.0**
> - **Authenticated & loopback-first (3.0.0+):** `proxy.host` and `proxy.metrics_host` default to `127.0.0.1`. Binding a routable interface without `proxy.auth_token` causes startup to abort rather than run an open relay. With a token configured, callers send `Proxy-Authorization: Bearer <token>` (or `Basic base64(user:<token>)`), which is verified in constant time and stripped before forwarding. `/_health` remains unauthenticated for container probes.
> - **Upstream TLS verified by default (2.0.0+):** `proxy.ssl_bump` is deprecated and inert. Upstream server certificates are verified by default (TLS 1.2+ minimum). To reach a private CA or test endpoint without trusting its CA on the host, opt in explicitly with `proxy.upstream_insecure: true` or `--upstream-insecure`.
> - **Strict config & JSON health (4.0.0+):** Unknown keys inside config sections are rejected at startup (`extra="forbid"`), and `GET /_health` returns structured JSON (`200` healthy, `503` degraded).

## Architecture

`aidlp` terminates and inspects outbound HTTP/HTTPS traffic with `mitmproxy` (`src/proxy_core.py`) and delegates text analysis to `DLPEngine` (`src/dlp_engine.py`).

### Pristine Dual-Pass Redaction

Replacing static keywords before running NLP corrupts the surrounding context that SpaCy needs to recognize entities, while naive string replacement on raw JSON can break object keys (such as `"model"`) and trigger `400 Bad Request` errors upstream.

Instead, `aidlp` processes every inspectable payload in four deterministic steps:

1. **Deny-list binary filter & JSON AST walk:** A body declared as a binary media type (`image/*`, `audio/*`, `video/*`, `font/*`, PDF, archives) is skipped only when it is not valid UTF-8, so a text body sent under a binary `Content-Type` is still inspected; unknown or omitted content types are inspected. For `application/json`, `aidlp` traverses the parsed tree recursively and redacts string values only. Query strings are inspected as well.
2. **Pristine dual-pass extraction:** Both FlashText (static rules) and Microsoft Presidio / SpaCy (ML NER) read the exact unmodified string. Within a single request the two passes run sequentially (microseconds for FlashText, milliseconds for ML); across concurrent requests, ML inference runs inside a bounded `asyncio.Queue` worker pool (`ml_workers: 4`, `ml_queue_maxsize: 1000`) guarded by a watchdog that recycles stuck workers.
3. **O(N log N) span merge:** Extracted spans `(start, end, type)` from both passes are sorted and collapsed into disjoint ranges.
4. **Single-pass substitution:** Segments between spans are copied and joined once with `dlp.replacement_token` (default `[REDACTED]`). Any unhandled failure or ML timeout fails closed with HTTP `500` and `{"error": {"message": "DLP Policy Violation"}}`.

> [!NOTE]
> **Inspection boundary (outbound only):** `aidlp` is an egress DLP proxy. It inspects outbound HTTP/HTTPS request bodies and query strings before they leave your network; upstream LLM responses are **not** scanned (`DLPAddon.response()` is intentionally a no-op). If an upstream model echoes or generates sensitive data in its reply, it passes through unmodified.

[Cut here. The rest is in the README at the source.]
