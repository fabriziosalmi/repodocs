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

0. **Refusal guard (`guard.json`)**: multi-word refusal phrases loaded fail-closed in both the chat (`app.js`) and the `<fabgpt-assistant>` widget (`fabgpt-assistant.js`) so harmful prompts are refused before routing. Defensive security questions remain answerable; self-harm prompts route to the help entry (`st-emotivo`).
1. **Dialogue acts (`dialog.json`)**: exact follow-up commands active only inside an open thread (`riassumi`, `fammi un esempio`, `e poi?`, `fonte?`, `torna indietro`, `perché?`). Outputs are extracted verbatim from the active answer, its code block, linked command card or suggestion graph.
2. **Deterministic fast-path (`tools_src/` -> generated `tools.js`)**: inputs computed directly instead of matched (JWT decode, CIDR math, `chmod` masks, cron expressions, well-known ports, Unix timestamps, IBAN validation, arithmetic, date/time).
3. **Knowledge base (`faq.json`)**: fuzzy keyword matcher over curated Q&A entries and smalltalk, with multi-turn context carry-over for elliptical follow-ups and rotating answer variants on repeated asks.
4. **Command cards (`commands.json`)**: operational one-liners grouped by topic. A card answers only when its score beats the KB threshold and score.
5. **Ground-truth layer (`ground.json`)**: chat-only baseline questions (no static pages, not in `sitemap.xml`). Cannot override layers above.
6. **Curated fallback**: rotating recovery responses that surface valid suggestion chips.

### Matching rules

- Input is lowercased, de-accented and tokenized; Italian and English stopwords are stripped.
- Single-word keywords match exactly, via Sorensen-Dice bigram similarity (`>= 0.7`), or via Damerau distance 1 with a first-letter guard.
- Multi-word keywords match as exact substrings (`>= 5` characters, score `2.0`) or fuzzy all-words-present phrases.
- A match is served only if its score goes past a single keyword (`>= 1.1`) or the entry accounts for at least half of the question, weighted by word rarity. Otherwise the chat proposes the closest entries.

[Cut here. The rest is in the README at the source.]
