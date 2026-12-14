# certmate-agent

Documentation assistant for CertMate

- Source: https://github.com/fabriziosalmi/certmate-agent
- Site: https://agent.certmate.org/
- Language: Python
- License: MIT
- Topics: agent, agentic-ai, agentic-workflow, certmate, chatbot, llm-agents, ssl-certificates, ssl-management, ssl-monitoring, tls-certificate, tls-mutual-authentication

Documentation assistant for [CertMate](https://www.certmate.org)
([source](https://github.com/fabriziosalmi/certmate)).

Embedded local LLM (LM Studio by default) + retrieval over CertMate's
documentation. Ask how a feature works, how to configure a DNS provider, what
DNS-01 or a deploy hook actually does.

Unlike a generic chat, it is instructed to search the CertMate documentation
before answering and to cite the file each claim came from. That is a prompt
rule, not a guarantee: nothing yet checks that an answer stays inside the
retrieved text, or that the agent declines when retrieval finds nothing.

**It does not connect to a running CertMate instance and holds no
credentials.** For driving a live instance from an assistant, CertMate ships
its own MCP server (`mcp/` in the CertMate repository), maintained where the
API is maintained. This agent used to map that API too; a second mapping could
only drift out of date, and it had — so it was removed in 0.2.0 along with the
credential it needed to be useful.

## Ecosystem

Part of the [CertMate](https://github.com/fabriziosalmi/certmate) ecosystem:

- **[CertMate](https://github.com/fabriziosalmi/certmate)** — open-source SSL certificate management (API + UI).
- **[certmate-tools](https://github.com/fabriziosalmi/certmate-tools)** — free, privacy-first, client-side TLS / certificate / ACME diagnostics.
- **[nis2-public](https://github.com/fabriziosalmi/nis2-public)** — NIS2 continuous posture management & remediation.

**Enterprise / high-scale** — multi-tenant, mTLS, white-label and NIS2-aligned deployments are available through *CertMate-ng* (source-available, BSL 1.1, EU-built). Contact **<email>**.

## Architecture

```
 user ──► widget (vanilla web component)
            │ SSE
            ▼
       FastAPI agent ──► LM Studio (chat + embeddings, OpenAI-compatible)
            │
            └─► local docs index (gzipped JSON, no network at query time)
```

- Single LLM endpoint, configurable via env (LM Studio by default).
- One tool, `docs_search`, executed inline against the local index.
- No CertMate connection and no credential: the agent cannot read or change
  anything on an instance, which is the point.
- sqlite for conversations + audit log.

## Run

```bash
cp .env.example .env
# point LMSTUDIO_URL at your LM Studio server. There is no CertMate URL or
# token to set: config.py has no such setting and the agent never calls one.

uv pip install -e .          # or: pip install -e .
python -m agent.main
```

Open `http://127.0.0.1:8765/widget/` for the standalone test page.

Embed in CertMate or any page:

```html
<script type="module" src="http://127.0.0.1:8765/widget/certmate-agent.js"></script>
<link rel="stylesheet" href="http://127.0.0.1:8765/widget/certmate-agent.css">
<certmate-agent endpoint="http://127.0.0.1:8765"></certmate-agent>
```

## Endpoints

| Method | Path | What |
|---|---|---|
| GET | `/health` | agent + LM Studio health |
| GET | `/models` | check the configured chat/embed models are loaded |
| POST | `/chat` | SSE stream — body `{message, history?}` |

## Model notes

Configured by default with `google/gemma-4-e2b` (chat) and
`text-embedding-embeddinggemma-300m` (embeddings).

Gemma's small variants are "thinking" models — they spend tokens on internal reasoning before
producing output. If you see empty assistant replies, raise `AGENT_MAX_TOKENS` (try 2048+), or
swap to an instruct model with reliable native tool-calling such as `qwen/qwen3-8b`.

## Tool surface

One tool: `docs_search`, retrieval over the CertMate documentation, executed
locally against the index.

[Cut here. The rest is in the README at the source.]
