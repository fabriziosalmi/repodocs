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
> - **Authenticated & loopback-first (3.0.0+):** `proxy.host` and `proxy.metrics_host` default to `127.0.0.1`.

[Cut here. The rest is in the README at the source.]
