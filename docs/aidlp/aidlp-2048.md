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
> **Inspection boundary (outbound only):** `aidlp` is an egress DLP proxy. It inspects outbound HTTP/HTTPS request bodies and query strings before they leave your network; upstream LLM responses are **not** scanned (`DLPAddon.response()` is intentionally a no-op). If an upstream model echoes or generates sensitive data in its reply, it passes through unmodified. The URL path, request headers, JSON object keys, WebSocket messages and metadata inside genuine binary bodies are not inspected either.

## Core Capabilities

| Capability | Implementation | Default / Behavior |
| :--- | :--- | :--- |
| **Hybrid Detection** | FlashText trie + Presidio / SpaCy (`en_core_web_sm`) | Both read pristine input; `ml_threshold: 0.5` |
| **Bounded ML Pool** | `asyncio.Queue` + persistent worker tasks + watchdog | `ml_workers: 4`, `ml_queue_maxsize: 1000`, `ml_timeout: 30.0s` |
| **Atomic Hot-Reload** | Background poller swapping `KeywordProcessor` reference | `reload_interval: 60.0s`; HashiCorp Vault (`pybreaker` + `timeout: 10.0s`) or `terms.txt` (`mtime`/`size`) |
| **Durable Term Writes** | `aidlp add-term` snapshots `terms.txt.bak`, `fsync` + atomic rename | Rejects entries > 512 chars or containing control characters |
| **Fail-Closed Policy** | Structured JSON `500` on engine error or timeout | `degrade_to_static_on_ml_timeout: false` (opt-in only) |
| **Validated Config** | `pydantic-settings` with `AIDLP_` env prefix | Precedence: env vars > `config.yaml` > built-in defaults |
| **Observability** | Prometheus exporter + JSON stdout logs with `X-Request-ID` | Metrics on `127.0.0.1:9090`, health probe on `GET /_health` |

## Installation

### Docker Compose (Recommended)

`docker-compose.yml` publishes all ports to `127.0.0.1` only, includes a native stdlib `HEALTHCHECK` on `http://aidlp/_health`, pre-provisions a Prometheus datasource and a 12-panel Grafana overview dashboard, and refuses to start until both `AIDLP_PROXY_AUTH_TOKEN` and `GF_SECURITY_ADMIN_PASSWORD` are set in `.env`.

```bash
cp .env.example .env          # set AIDLP_PROXY_AUTH_TOKEN and GF_SECURITY_ADMIN_PASSWORD
docker compose up --build -d

curl -x http://127.0.0.1:8080 \
     --proxy-header "Proxy-Authorization: Bearer $AIDLP_PROXY_AUTH_TOKEN" \
     -H "Content-Type: application/json" \
     -d '{"prompt": "My password is super_secret_token and my name is John Doe"}' \
     http://httpbin.org/post
```

Sanitized output received by the upstream endpoint:

```json
{
  "data": "{\"prompt\": \"My password is [REDACTED] and my name is [REDACTED]\"}"
}
```

### Local Setup (Poetry)

```bash
git clone https://github.com/fabriziosalmi/aidlp.git
cd aidlp
poetry install
poetry run pip install --no-deps \
  https://github.com/explosion/spacy-models/releases/download/en_core_web_sm-3.8.0/en_core_web_sm-3.8.0-py3-none-any.whl
poetry run aidlp start --port 8080
```

> [!NOTE]
> Installing the SpaCy model with `--no-deps` prevents `pip` from downgrading `spacy` or `typer` outside the constraints in `pyproject.toml`.

## Configuration

Settings load with strict precedence: **environment variables (`AIDLP_`) > `config.yaml` > built-in defaults**. When an environment variable overrides a key present in `config.yaml`, `aidlp` logs a startup warning naming the affected key.

### `config.yaml`

```yaml
proxy:
  port: 8080
  host: 127.0.0.1
  metrics_port: 9090
  metrics_host: 127.0.0.1
  # Required when binding a non-loopback host. Prefer AIDLP_PROXY__AUTH_TOKEN.
  # auth_token: null
  upstream_insecure: false

dlp:
  static_terms_file: "terms.txt"
  ml_enabled: true
  ml_threshold: 0.5
  ml_timeout: 30.0
  ml_workers: 4
  ml_queue_maxsize: 1000
  reload_interval: 60.0
  degrade_to_static_on_ml_timeout: false
  nlp_model: "en_core_web_sm"
  replacement_token: "[REDACTED]"
  secrets_provider:
    type: "file" # "file" or "vault"
    # vault:
    #   url: "http://localhost:8200"
    #   timeout: 10.0
    #   path: "aidlp/terms"
```

### Environment Variables

Use double underscores (`__`) for nested keys:

```bash
export AIDLP_PROXY__HOST="0.0.0.0"
export AIDLP_PROXY__AUTH_TOKEN="$(openssl rand -hex 32)"
export AIDLP_DLP__SECRETS_PROVIDER__TYPE="vault"
export AIDLP_DLP__SECRETS_PROVIDER__VAULT__URL="https://vault.internal:8200"
export AIDLP_DLP__SECRETS_PROVIDER__VAULT__TOKEN="hvs.your_token"
```

[Cut here. The rest is in the README at the source.]
