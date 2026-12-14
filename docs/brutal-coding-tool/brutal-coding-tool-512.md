# brutal-coding-tool

Audit your vibecode and make it brutally solid :)

- Source: https://github.com/fabriziosalmi/brutal-coding-tool
- Language: TypeScript
- License: MIT
- Topics: ai, code-review, gemini, llm-security, repo-audit, typescript

# 💀 Brutal Rep Auditor

> "Is your code Engineering Substance or AI Slop?"

**Brutal Rep Auditor** is a ruthless, AI-powered technical due-diligence tool. Paste a public GitHub repo URL and it fetches the repo's structure, commit history, and a sample of its files, then asks Google's Gemini to produce a "Brutal Reality Check": a scored, opinionated audit that tries to separate *Engineering Substance* from *AI Slop*.

It runs entirely in the browser — there is no backend.

## 🚀 Quickstart

```bash
git clone https://github.com/fabriziosalmi/brutal-coding-tool && cd brutal-coding-tool
npm install
npm run dev
```

Then open <http://localhost:3000>, paste a repo URL, enter your **Google Gemini API key** ([get a free one from Google AI Studio](https://aistudio.google.com/apikey)) in the field on the page, and hit **Initiate Brutal Audit**.

> **Bring-your-own-key (BYO-key).** There is no backend and no build-time key. You paste your Gemini key into the UI; it is saved in your browser's `localStorage` and sent only to Google's Gemini API — it is never committed and never inlined into the JavaScript. Because nothing secret is baked into the build, the site is **safe to deploy publicly**.

## 🎬 Demo

**Input** — a public repo URL (optionally a GitHub token under *Advanced Options* to dodge API rate limits):

```
https://github.com/fabriziosalmi/wildbox
```

**Output** — the app fetches context, runs the audit, and renders a report (see the screenshot above). In that run it returned:

- **Verdict**: *"A chaotic, over-engineered 'Cyberpunk' prototype held together by duct tape, LLM prompts, and 50 GitHub Actions workflows."*
- **Score**: `57/100` — Grade **C** (*Vibe Coding Detected*)
- **Radar + breakdown

[Cut here. The rest is in the README at the source.]
