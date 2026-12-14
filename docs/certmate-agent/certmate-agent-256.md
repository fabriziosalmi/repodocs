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

[Cut here. The rest is in the README at the source.]
