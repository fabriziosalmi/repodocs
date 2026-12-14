# fabgpt-faq

Risposte tecniche su Cybersecurity, AI & LLM, Proxmox e Cloudflare

- Source: https://github.com/fabriziosalmi/fabgpt-faq
- Site: https://chat.fabriziosalmi.com/
- Language: HTML
- License: MIT
- Topics: ai-chat, cybersecurity, faq, geo, knowledge-base, schema-org, seo, static-site, vanilla-javascript

Static, deterministic technical Q&A interface and static site generator with zero runtime LLM calls.

**Live:** https://chat.fabriziosalmi.com/

Part of Fabrizio Salmi's **FabGPT** projects (unrelated to the academic semiconductor paper *FabGPT*):

- **FabGPT-FAQ** (`chat.fabriziosalmi.com`): static technical Q&A, guided runbooks, command cheat-sheets and client-side tools.
- **FabGPT-coder** (`code.fabriziosalmi.com`): AI coding assistant by the same author.

## Overview

The root page presents a chat-style interface with free-text input, search-as-you-type suggestions and streamed output, backed by a client-side matcher rather than a language model. Every answer is stored in versioned JSON files and no text is generated at runtime. Code and part of the answers were written with the assistance of AI models. What an answer states that a machine can check (links, packages, images, flags and commands of the author's own projects) is looked up at the source and recorded in `facts.json`; the prose around it is not machine-checked.

The same source datasets are compiled by `build.py` into static HTML pages (one URL per question with `FAQPage` JSON-LD, canonical tags, sitemap and `llms.txt` / `llms-full.txt`). There is no backend, no database and no runtime package dependency.

## Message resolution pipeline

Every input passes through ordered layers. Each layer responds only when all upstream layers decline; lexical and dialogue routing is mirrored in Python (`qa.py`, `dialog.py`), while the shipped browser engine (`engine.js`) serving decision is gated directly under Node via `shipcheck.mjs` and `sessioncheck.mjs`:

[Cut here. The rest is in the README at the source.]
