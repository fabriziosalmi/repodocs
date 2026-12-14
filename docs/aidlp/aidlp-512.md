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

`aidlp` terminates and inspects outbound HTTP/HTTPS traffic with `mitmproxy` (`src/proxy_core.py`) and delegates text analysis to `DLPEngine`

[Cut here. The rest is in the README at the source.]
