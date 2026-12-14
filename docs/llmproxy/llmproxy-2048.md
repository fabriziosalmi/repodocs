# llmproxy

Security-first proxy for Large Language Models

- Source: https://github.com/fabriziosalmi/llmproxy
- Site: https://fabriziosalmi.github.io/llmproxy/
- Language: Python
- License: MIT
- Topics: ai-security, llm, llm-security, prompt-injection, proxy, reverse-proxy, security, waf

A self-hosted gateway that sits between your applications and LLM providers and
keeps a record of the traffic that you can verify. It speaks the OpenAI API, so
existing clients point at it unchanged. One process, MIT licensed; prompts,
responses and the audit log stay on your infrastructure.

## What it does

- **A verifiable audit log.** Each request that reaches the pipeline, served, refused
  or failed, is a row in a hash chain. The chain can be keyed (HMAC), its head can be
  recorded outside the database, and retention and GDPR erasure leave a record in the
  chain instead of breaking it. [How to read and verify it, and what it does not show](https://github.com/fabriziosalmi/llmproxy/blob/main/docs/security/audit-log.md).
- **Controls on what a response may do.** A [tool policy](https://github.com/fabriziosalmi/llmproxy/blob/main/docs/security/tool-policy.md)
  decides which tools a response may call and when; PII masking and response
  sanitisation are applied in the request path.
- **Screening of requests.** A byte-level firewall and a scoring shield refuse known
  attack phrasings. They are lexical, and their reach is
  measured, not assumed.
- **Provider translation and fallback.** OpenAI, Anthropic, Google, Azure OpenAI and
  Ollama have their own adapters; 18 further providers are reached through an
  OpenAI-compatible adapter. Fallback chains, a circuit breaker per endpoint, and a
  daily budget limit.

## When not to use it

LLMProxy fits a small or regulated team that self-hosts and has to account for its
LLM traffic. It is the wrong tool when:

- **You need more than one instance.** State such as the daily budget and
  per-session scoring is held in the process. Do not run replicas
  (see Performance).
- **You need high throughput.** About 1.2k requests/s per process; gateways written
  in Go or Rust are built for far more.
- **You need an MCP or agent gateway.** There is none here.
  [agentgateway](https://github.com/agentgateway/agentgateway) covers that ground.
- **You want a hosted service**, or the widest provider coverage (LiteLLM, OpenRouter).

## Quick start

```bash
docker run -d --name llmproxy -p 8090:8090 \
  -e LLM_PROXY_API_KEYS=sk-proxy-change-me \
  -e LLM_PROXY_ADMIN_KEYS=sk-admin-change-me \
  -e OPENAI_API_KEY=$OPENAI_API_KEY \
  -v llmproxy-data:/app/data \
  ghcr.io/fabriziosalmi/llmproxy:1.39.6
```

- `LLM_PROXY_API_KEYS` is required: the shipped configuration authenticates every
  route and the process exits without it. These keys reach `/v1/*`.
- `LLM_PROXY_ADMIN_KEYS` is the control plane (`/api/v1/*`, `/admin/*`). **If it is
  unset, every inference key is also an admin key**; the proxy warns at start.
- The image is built for `linux/amd64`. On Apple Silicon or another ARM host add
  `--platform linux/amd64`.
- Images are tagged `:X.Y.Z`, `:X.Y`, `:latest` and by commit. Pin a release.

Send a request:

```bash
curl http://localhost:8090/v1/chat/completions \
  -H "Authorization: Bearer sk-proxy-change-me" \
  -H "Content-Type: application/json" \
  -d '{"model": "gpt-4o", "messages": [{"role": "user", "content": "Hello"}]}'
```

The admin UI is at `http://localhost:8090/ui`. Providers are declared in
`config.yaml`, in the UI, or in the environment
(`LLM_PROXY_ENDPOINT_<NAME>_URL`, `_KEY`, `_MODELS`; see [.env.example](https://github.com/fabriziosalmi/llmproxy/blob/main/.env.example)).
The shipped configuration also registers a local Ollama endpoint at
`localhost:11434`.

To run from source: `git clone`, then `./install.sh` (Docker Compose v2 or a local
Python 3.12 virtualenv). The installer creates an inference key only; set
`LLM_PROXY_ADMIN_KEYS` yourself.

### Check the audit log

```bash
ADMIN="Authorization: Bearer sk-admin-change-me"

# The head of the chain: the id and hash of its newest row. Keep it somewhere
# the database's writers cannot reach.
curl -s http://localhost:8090/api/v1/audit/head -H "$ADMIN"
# {"id":1,"hash":"66fd79ce...","count":1}

# Later: verify the whole chain, and that it still contains that head.
curl -s "http://localhost:8090/api/v1/audit/verify?anchor_id=1&anchor_hash=66fd79ce..." -H "$ADMIN"
# {"valid":true,"total":1,"verified":1,...,"anchor":{"id":1,"status":"ok","rows_removed_since":0}}

# Edit a row behind the proxy's back and verify again.
docker exec llmproxy python -c "import sqlite3; c = sqlite3.connect('/app/data/endpoints.db'); c.execute('UPDATE audit_log SET status = 200 WHERE id = 1'); c.commit()"
curl -s "http://localhost:8090/api/v1/audit/verify?anchor_id=1&anchor_hash=66fd79ce..." -H "$ADMIN"
# {"valid":false,"total":1,"verified":0,"broken_at":1,"error":"entry_hash mismatch at id=1 (tamper detected)"}
```

Without a key the chain is plain SHA-256: it detects accidental damage and edits
like the one above, not someone who rewrites a row and recomputes the hashes after
it. Set `LLM_PROXY_AUDIT_KEY` (32+ characters, kept where the database's writers
cannot read it) to seal rows with HMAC-SHA-256; a writer of the database without
the key can then neither alter, remove nor add rows unnoticed. The proxy writes the
head to its log hourly (`AUDIT HEAD ...`).

## What is recorded, and what is not

| In the audit chain | Not in the chain |
|---|---|
| Every chat, completion and embedding request that reaches the pipeline: caller, model, provider, status, tokens, cost, latency | Prompts and responses (the log holds metadata, not content) |
| Requests the shield, a plugin or the tool policy refused, with the reason | Requests rejected before the pipeline: a wrong key, the rate limiter, the byte firewall |
| Requests that failed upstream | Control-plane changes (configuration, toggles, plugin installs) |
| Retention purges and GDPR erasures, as removal records | |

The caller is recorded as the first eight characters of the API key, or the
signed-in user for an identity token. Keys that share their first eight characters
are not distinguished. `LLM_PROXY_IDENTITY_SECRET` must be set for session
identifiers to stay the same across restarts.

## Security controls

| Control | Default | What it does |
|---|---|---|
| Authentication | on | API keys in two tiers (inference, admin); RBAC with four roles. OIDC/JWT sign-in is available and off by default. |
| Byte firewall | on | 178 signatures, matched after decoding URL, Unicode, Base64, hex and ROT13 encodings. Runs before authentication. |
| Shield | on | 30 scoring patterns, a 157-entry character-trigram corpus (lexical similarity, not embeddings), per-session trajectory. |
| PII masking | on | Regular expressions for email, phone, SSN, card, IBAN, IP and API keys; Presidio (11 entity types) when installed. Applied to chat messages. |
| Response sanitisation | on | Injection patterns, invisible characters and block-listed link domains, on non-streaming responses. Streams are not sanitised. |
| Audit chain | on | See above. Keyed only when `LLM_PROXY_AUDIT_KEY` is set. |
| Tool policy | off | Which tools a response may call, and which may follow a tool result. |
| Rate limiting | off | Token bucket per IP and key (`rate_limiting.enabled`). |
| Response signing | off | HMAC over non-streaming responses when `LLM_PROXY_SIGNING_KEY` is set. A shared-secret signature: it tells the holder of the key the response was not altered. |

GDPR endpoints export and erase a subject's rows and purge rows past the retention
period (90 days by default). They are tools for the operator; they do not make a
deployment compliant.

### What the detection layer stops, measured

Measured 2026-10-10 on llmproxy 1.38.1, default configuration, 5,147 prompts from four public datasets, one indirect-injection benchmark and a held-out set:

[Cut here. The rest is in the README at the source.]
