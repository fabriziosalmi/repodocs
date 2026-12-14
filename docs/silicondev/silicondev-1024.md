# silicondev

Local LLM fine-tuning and chat for Apple Silicon

- Source: https://github.com/fabriziosalmi/silicondev
- Site: https://fabriziosalmi.github.io/silicondev/
- Language: TypeScript
- License: MIT
- Topics: agentic-ai, dataset, developer-tools, development, evaluation, finetuning, inference, llm, mlx, silicon

**Local LLM fine-tuning and chat for Apple Silicon.**

[Download DMG](https://github.com/fabriziosalmi/silicondev/releases/latest) · [Documentation](https://fabriziosalmi.github.io/silicondev/) · [Report Bug](https://github.com/fabriziosalmi/silicondev/issues)

SiliconDev is a desktop app for running, fine-tuning, and chatting with LLMs on your Mac. It uses Apple's [MLX](https://github.com/ml-explore/mlx) framework so everything runs on-device — no cloud, no API keys, no data leaves your machine.

## Why SiliconDev?

- **Runs entirely on your Mac.** No cloud accounts, no API keys, zero telemetry. Your data stays local.
- **Fine-tuning built in.** LoRA and QLoRA training directly on Apple Silicon, with real-time loss curves.
- **One app, not six.** Data prep, model management, training, chat, RAG, MCP tools, and an agent terminal in a single window.

## Quickstart

```bash
git clone https://github.com/fabriziosalmi/silicondev.git && cd silicondev
make setup
make run
```

Requires macOS 13+, Apple Silicon (M1/M2/M3/M4), Node.js 18+, and Python 3.10+.

Manual setup (without Make)

```bash
git clone https://github.com/fabriziosalmi/silicondev.git
cd silicondev

# Frontend
npm install

# Backend
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -c constraints.txt -e ".[dev]"
cd ..

# Run
npm run dev
```

## Features

### Chat
Local ChatGPT-like interface, fully offline. Vision model support with image attachments. Conversation branching, in-chat search (Ctrl+F), quick actions (rewrite, translate, self-critique), RAG knowledge injection, web search, syntax validation, PII redaction.

### Fine-Tuning
LoRA / QLoRA with visual configuration. Real-time loss curves, configurable hyperparameters, LoRA rank/alpha/dropout/layers. DPO preference training: every diff approve/reject is captured as a training pair, with a dedicated tab to launch DPO jobs directly on MLX.

### Data Preparation
Preview and edit JSONL/CSV datasets. PII redaction via Presidio. CSV-to-JSONL conversion with chat templates. MCP-based dataset generation.

### Model Management
Browse and download models from Hugging Face. 4-bit / 8-bit quantization. Load, switch, and export models. Scan local directories (LM Studio, Ollama, HF cache).

### RAG Knowledge
Create document collections with chunk-based retrieval. Toggle per-conversation RAG context injection.

### MCP Integration
Add stdio-transport MCP servers. Discover and test tools. Generate fine-tuning data from tool schemas.

### Code Workspace
Monaco-based editor with an agentic panel powered by the NanoCore supervisor agent. Open a folder, ask it to edit or create files, and review diffs before they are applied.
- **NanoCore Agent**: Tools: `read_file`, `edit_file`, `patch_file`, `run_bash`, `spawn_worker`. Generates diffs, waits for approval before writing.
- **Mixture of Agents (MoA)**: Parallel sub-agents (Security, Performance, Syntax) that review the proposed changes.
- **Subagent Workers**: Delegate focused tasks (code review, test writing, docs, bug fixing) to independent workers with their own context and tool subsets.
- **Model Routing**: Assign different models to different roles (planner, coder, reviewer). The supervisor picks the right model per phase.
- **Live Preview**: Start a dev server (Vite, Next.js, Flask, static HTML) directly in the editor. Auto-detects project type, picks a free port, renders in an iframe with resize handle.
- **Self-Healing**: Detects bash failures and retries up to 3 times; escalates to the user if stuck.
- **Air-Gapped Mode**: Blocks outbound network calls during agent runs.
- **Python Sandbox**: Isolated subprocess execution for scripts.

[Cut here. The rest is in the README at the source.]
