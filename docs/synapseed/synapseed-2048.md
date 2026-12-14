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

[Cut here. The rest is in the README at the source.]
