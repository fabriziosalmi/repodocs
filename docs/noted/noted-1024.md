# noted

Desktop app for taking notes in Markdown/HTML, with built-in AI, note links (wikilinks), global search, local history, and Git integration

- Source: https://github.com/fabriziosalmi/noted
- Site: https://fabriziosalmi.github.io/noted/
- Language: TypeScript
- License: MIT
- Topics: ai, backlinks, electron, knowledge-base, local-first, macos, markdown, markdown-editor, mcp, mcp-server, note-taking, notes-app, offline-first, personal-knowledge-management, privacy, react, tiptap, typescript, wikilinks, zettelkasten

Noted is an open-source desktop app for taking notes in Markdown/HTML, with built-in AI, note links (wikilinks), global search, local history, and Git integration. Local-first: your notes stay on your machine, there is no account and no telemetry.

**[▶ Watch the 15-second demo](https://github.com/fabriziosalmi/noted/blob/main/docs/public/media/demo.mp4)**
 ·
[Documentation](https://fabriziosalmi.github.io/noted/)

    **Full-text search** — every note, title and body
    **Quick open** — jump anywhere by name (⌘K)

**Documentation: [fabriziosalmi.github.io/noted](https://fabriziosalmi.github.io/noted/)** — installation, features, settings, keyboard shortcuts, the MCP server, and architecture.

## Download

Grab the latest build from the [**Releases page**](https://github.com/fabriziosalmi/noted/releases/latest):

- **macOS — Apple Silicon** — `Noted-<version>-arm64.dmg`
- **macOS — Intel** — `Noted-<version>.dmg`
- **Windows** — `Noted-<version>-x64-setup.exe`
- **Linux** — `Noted-<version>.AppImage` or `.deb`

The macOS builds are **signed & notarized** by Apple, so they open without the "unidentified developer" warning (requires **macOS 13 Ventura or later**). Windows and Linux installers are produced automatically for each tagged release by the [build workflow](https://github.com/fabriziosalmi/noted/blob/main/.github/workflows/release.yml); they are not code-signed yet, so expect a SmartScreen/Gatekeeper prompt on first launch. Prefer to build it yourself? See Development setup.

Once installed, Noted keeps itself current: it checks for new releases on launch and offers a one-click update (**{App menu} → Check for Updates…**). Nothing downloads without your say-so.

## What it offers today

- Rich TipTap-based editor (text, headings, code blocks, tables, formulas), with find and
  replace, a right-click menu with spelling suggestions, Back/Forward between notes, and zoom
- Wikilinks, backlinks, and a per-note connections panel
- Fast note switcher + global full-text search
- AI from the provider you choose:
  - a cloud service: OpenAI, Anthropic, Google Gemini, OpenRouter, Groq, Mistral AI, DeepSeek,
    xAI (Grok), Together AI, Fireworks AI, Cerebras, Hugging Face, Perplexity
  - a model on your own computer: LM Studio, Ollama, Unsloth Studio, llama.cpp server, vLLM, Jan
- Inline AI suggestions, slash commands, contextual chat
- Optional PII masking before AI calls
- Git integration (status, commit, push, PR)
- Local MCP server to read/write notes from compatible MCP clients
- File-first agent workflows via MCP with an enforced runtime engine
  (`create_agent_workflow`, `append_agent_event`, `advance_agent_state`,
  `approve_agent_gate`, `reject_agent_gate`)
- Export (HTML, Markdown, PDF, DOCX) and a quick-capture window

## Tech stack

- Electron + Vite + React + TypeScript
- Zustand for state management
- TipTap for the editor
- Vitest + Testing Library for tests
- ESLint flat config
- `esbuild` for the main/preload/MCP bundles

## Requirements

- Node.js 20+
- npm 10+
- macOS (primary target)

## Development setup

```bash
npm install
npm run dev
```

`npm run dev` starts the Vite renderer and uses the Electron bundles (`main` + `preload`) generated via `esbuild`.

[Cut here. The rest is in the README at the source.]
