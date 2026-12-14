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
  chain instead of breaking it.

[Cut here. The rest is in the README at the source.]
