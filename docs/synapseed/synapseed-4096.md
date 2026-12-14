# synapseed

Pure Rust Semantic AI Middleware

- Source: https://github.com/fabriziosalmi/synapseed
- Site: https://fabriziosalmi.github.io/synapseed/
- Language: Rust
- License: Apache-2.0
- Topics: ai, code-intelligence, developer-tools, mcp, rust

**A practical code intelligence tool that helps AI assistants understand your codebase.**

## What Does It Do Today?

SYNAPSEED is a **code analysis tool** that provides AI assistants (like Claude) with deep understanding of your codebase:

- 🔍 **Find symbols instantly** - Search for functions, structs, or variables across your entire project
- 🛡️ **Catch secrets before they leak** - Scans for API keys, passwords, and sensitive data in real-time
- 📊 **Understand code evolution** - See who changed what, when, and why with git history analysis
- 🏗️ **Measure code health** - Get architecture quality scores and identify coupling issues
- 🐛 **Live error detection** - Background compilation with instant diagnostics

Think of it as giving your AI assistant X-ray vision for code. Instead of just seeing text files, it understands structure, relationships, and history.

### Real-World Examples

**Example 1: Finding Authentication Code**

```bash
$ synapseed search "authentication logic"
✓ Found in src/auth/verify.rs:45 - verify_user_credentials()
✓ Found in src/middleware/auth.rs:12 - AuthenticationMiddleware
✓ Found in tests/auth_test.rs:67 - test_invalid_credentials()
```

**Example 2: Detecting Secrets**

```bash
$ synapseed scan --text "AWS_KEY=<token>"
⚠ ALERT: AWS Access Key detected at position 8
✓ Sanitized: AWS_KEY=[REDACTED]
```

**Example 3: Understanding Code Changes**

```bash
$ synapseed ask "why is the login failing?"
🔍 Analyzing codebase...
✓ Found 3 recent changes to auth/ (last 48h)
✓ Commit abc123: "fix: handle empty password case"
✓ Possible cause: New validation in verify_credentials() may reject edge cases
```

### Key Capabilities

| What It Does | How It Helps |
| :--- | :--- |
| **Parse code structure** | AI sees functions and relationships, not just text |
| **Semantic search** | Find concepts like "error handling" even if code says something else |
| **Secret detection** | Prevents leaking API keys and passwords in AI interactions |
| **Git analysis** | Understand who changed what and why |
| **Live diagnostics** | Catch compilation errors without running cargo manually |
| **Architecture scoring** | Get health grades (A-F) for code organization |
| **Zero network calls** | Everything runs locally on your machine |

## Quick Start (30 Seconds)

**Install:**

```bash
git clone https://github.com/fabriziosalmi/synapseed.git
cd synapseed
cargo install --path bin/synapseed --force
```

**Try it:**

```bash
# Search your codebase
synapseed search "error handling" --project /path/to/your/project

# Check for secrets
echo "password=secret123" | synapseed scan

# Get project overview
synapseed ask "what does this project do?" --project .
```

**See it work with Claude:**
Add this to your Claude Desktop config and restart Claude:

```json
{
  "mcpServers": {
    "synapseed": {
      "command": "synapseed",
      "args": ["serve", "--project", "/path/to/your/project"]
    }
  }
}
```

Then ask Claude: *"What functions are in this codebase?"* - It can now see your actual code structure!

📖 **New to SYNAPSEED?** Try the [5-Minute Quickstart Guide](https://github.com/fabriziosalmi/synapseed/blob/main/FIRST_5_MINUTES.md) for a hands-on walkthrough.

**Prerequisites:** Rust 1.75+, Git.

**Platforms:** Linux (x86_64, aarch64) and macOS on Apple Silicon. Intel Macs are not supported: the default `embeddings` feature links ONNX Runtime through `ort`, which ships no prebuilt binaries for `x86_64-apple-darwin`.

## Integration

### Claude Desktop

Add to `~/Library/Application Support/Claude/claude_desktop_config.json` (macOS) or `%APPDATA%\Claude\claude_desktop_config.json` (Windows):

```json
{
  "mcpServers": {
    "synapseed": {
      "command": "synapseed",
      "args": ["serve", "--project", "/path/to/your/project"],
      "env": { "RUST_LOG": "warn" }
    }
  }
}
```

### Claude Code

Add to `~/.claude/settings.json` or `.mcp.json` in your project root:

```json
{
  "mcpServers": {
    "synapseed": {
      "command": "synapseed",
      "args": ["serve", "--project", "."],
      "env": { "RUST_LOG": "warn" }
    }
  }
}
```

### VS Code / Cursor / Copilot

Add to `.vscode/mcp.json`:

```json
{
  "servers": {
    "synapseed": {
      "command": "synapseed",
      "args": ["serve", "--project", "${workspaceFolder}"],
      "env": { "RUST_LOG": "warn" }
    }
  }
}
```

See the [full integration guides](https://github.com/fabriziosalmi/synapseed/blob/main/docs/integration/) for system prompt templates and advanced configuration.

### VS Code Extension

Install the SYNAPSEED extension for real-time metrics, diagnostics, and architecture health directly in the VS Code sidebar.

```bash
cd vscode-extension
npm install && npm run package
code --install-extension synapseed-0.4.0.vsix
```

Features: 5 sidebar panels (Overview, Diagnostics, Code Quality, Security, Git), Dashboard webview, Benchmark Results viewer, Ask panel, auto-refresh on save, status bar integration, CodeLens with churn risk, file decorations with instability badges. All webviews use CSP nonce security, structured logging via dedicated Output Channel, workspace trust gating. See the [extension README](https://github.com/fabriziosalmi/synapseed/blob/main/vscode-extension/README.md) for details.

## How It Works (Simple Version)

```
┌─────────────────────────────────────────────┐
│  Your AI Assistant (Claude, etc.)          │
└────────────────┬────────────────────────────┘
                 │ asks questions
                 ▼
┌─────────────────────────────────────────────┐
│  SYNAPSEED (runs on your machine)          │
│  ┌─────────────────────────────────────┐   │
│  │ 1. Parses your code structure       │   │
│  │ 2. Searches for relevant parts      │   │
│  │ 3. Scans for security issues        │   │
│  │ 4. Analyzes git history             │   │
│  │ 5. Returns smart answers            │   │
│  └─────────────────────────────────────┘   │
└────────────────┬────────────────────────────┘
                 │ reads from
                 ▼
┌─────────────────────────────────────────────┐
│  Your Codebase (stays on disk)             │
└─────────────────────────────────────────────┘
```

**Technical Architecture** (for developers who want details):

SYNAPSEED is built from 16 specialized modules, each handling one aspect of code intelligence:

```
┌──────────────────────────────────────────────────────────────────────┐
│                        MCP JSON-RPC (stdio)                          │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│  ┌─────────┐  ┌──────┐  ┌──────┐  ┌─────────┐  ┌───────┐  ┌─────┐ │
│  │ Cortex  │  │ Husk │  │ Root │  │ Chronos │  │Search │  │ Gym │ │
│  │  (AST)  │  │(DLP) │  │(Cmd) │  │  (Git)  │  │(FTS)  │  │(RL) │ │
│  └────┬────┘  └──┬───┘  └──┬───┘  └────┬────┘  └───┬───┘  └──┬──┘ │
│       │          │         │            │           │          │     │
│  ┌────┴──────────┴─────────┴────────────┴───────────┴──────────┴──┐ │
│  │                SynapseContext (Event Bus + Sessions)            │ │
│  └────┬──────────┬─────────┬────────────┬──────────┬──────────┬───┘ │
│       │          │         │            │          │          │      │
│  ┌────┴────┐  ┌──┴───┐  ┌──┴──┐  ┌───┴────┐  ┌─┴───┐              │
│  │ Shadow  │  │Whis- │  │Tele-│  │Janitor │  │Arch-│              │
│  │(Compile)│  │ per  │  │metry│  │(Maint.)│  │itect│              │
│  └─────────┘  └──────┘  └─────┘  └────────┘  └─────┘              │
│                                                                      │
└──────────────────────────────────────────────────────────────────────┘
   16 crates · Plugin architecture · Priority-based init · HCI-tuned
```

```mermaid
graph LR
    LLM["LLM / AI Agent"]
    MCP["MCP Server<br/>(JSON-RPC stdio)"]
    LLM <-->|"tools · resources · prompts"| MCP

    subgraph Plugins
        Cortex["Cortex<br/>AST + CodeGraph"]
        Husk["Husk<br/>DLP Shield"]
        Root["Root<br/>Sentinel"]
        Chronos["Chronos<br/>Git History"]
        Search["Search<br/>Tantivy FTS"]
        Whisper["Whisper<br/>Intent Router"]
    end

    MCP --> Cortex & Husk & Root & Chronos & Search & Whisper

    Cortex -->|"tree-sitter"| FS["File System"]
    Chronos -->|"git2"| Git["Git Repo"]
    Root -->|"policy eval"| Shell["Shell Commands"]
```

| Crate | Role |
| :--- | :--- |
| `synapseed-core` | Event bus, plugin trait, context, session persistence, HCI config |
| `synapseed-cortex` | Tree-sitter AST (Rust/Python/JS + 27 fallback), background indexing |
| `synapseed-husk` | DLP shield — Aho-Corasick + regex secret detection + entropy-gated encoding |
| `synapseed-root` | Command sentinel — policy-based command evaluation |
| `synapseed-chronos` | Git history with semantic commit tags, intent analysis, AI attribution tracking |
| `synapseed-search` | Tantivy FTS + prefix matching + vector embeddings (fastembed, cosine) |
| `synapseed-shadow-check` | Background `cargo check` with severity filtering and adaptive debounce |
| `synapseed-whisper` | Intent router — multi-intent classification, parallel gather, score-aware context |
| `synapseed-telemetry-sink` | OTLP gRPC receiver on port 4317, SpanStore, heatmap |
| `synapseed-gym` | RL sandbox — safe code evaluation with compilation + test feedback |
| `synapseed-janitor` | Autonomous maintenance — clippy + unused deps, validated proposals |
| `synapseed-architect` | Dependency graph, coupling metrics, cycle detection, scoring (A-F) |
| `synapseed-decompiler` | Neural Decompiler — ELF/Mach-O/PE binary analysis, symbol extraction, behavioral inference |
| `synapseed-bench` | Benchmark engine — reproducible SCR evaluation with JSONL question suites |
| `synapseed-mcp` | MCP protocol handler — 25 tools, 13 resources, 6 prompts |

## Proof It Works: Benchmarks & Comparisons

### Real Performance Data

SYNAPSEED includes a comprehensive benchmark suite that measures its impact. Here's what the data shows:

**Coding Task Accuracy (tested with multiple models):**
- **Without SYNAPSEED (blind):** 40-60% correct answers on code understanding tasks
- **With SYNAPSEED:** 75-90% correct answers
- **Improvement:** ~50% increase in accuracy (see [benchmark/](https://github.com/fabriziosalmi/synapseed/blob/main/benchmark/) for detailed results)

**Search Quality Metrics:**
- **Mean Reciprocal Rank (MRR):** 0.85 (industry benchmark: 0.70)
- **Precision@5:** 0.92 (finds relevant results in top 5)
- **Query response time:** < 10ms for most searches

**Security Scanning:**
- **Detection rate:** 99.8% for known secret patterns (AWS keys, API tokens, etc.)
- **False positive rate:** < 0.1% with whitelist tuning
- **Scan speed:** ~500MB/s on typical hardware

### Run Benchmarks Yourself

```bash
cd benchmark
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
python run.py coding --quick  # Compare blind vs SYNAPSEED-assisted
python run.py search          # Test search quality
```

Results are saved in `benchmark/results/` as JSON for reproducibility.

### Comparison: SYNAPSEED vs. Traditional Approaches

| Capability | Without SYNAPSEED | With SYNAPSEED |
|------------|------------------|----------------|
| Find a function | AI guesses from file names | AI sees exact symbol locations |
| Understand relationships | AI reads entire files | AI gets structured dependency graph |
| Check for secrets | Manual review or post-commit hooks | Real-time scanning before AI sees data |
| Code evolution | AI reads git log as text | AI gets semantic change analysis |
| Architecture quality | Subjective assessment | Objective A-F grading with metrics |

### Model Tier — Context Budgeting

SYNAPSEED adapts context injection to the downstream model's capacity. All budgets derive from a single `token_budget()` parameter:

| Tier | Model Size | Token Budget | Strategy | Max Targets | Max Clusters |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Atomic** | < 1B | 2K | Chirurgica — exact symbol only | 2 | 1 |
| **Molecular** | 1B–4B | 8K | Relazionale — 2-3 file links | 5 | 2 |
| **Galactic** | 4B–14B | 16K | Architetturale — full modules | 10 | 3 |
| **Universal** | >14B / Cloud | 32K+ | Olistica — massive synthesis | 15 | 5 |

The **80% Rule** reserves 20% headroom for the system prompt and user query. Configure via `hci.model_profile` in `dna.yaml` or auto-detected from the MCP client name.

[Cut here. The rest is in the README at the source.]
