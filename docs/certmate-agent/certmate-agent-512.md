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

**Enterprise / high-scale** — multi-tenant, mTLS, white-label and NIS2-aligned deployments are available through *CertMate-ng

[Cut here. The rest is in the README at the source.]
