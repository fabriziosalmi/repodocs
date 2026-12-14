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

[Cut here. The rest is in the README at the source.]
