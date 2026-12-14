# l0-memory

Minimal long-term memory for AI assistants: Go MCP server + SQLite + VSCode extension

- Source: https://github.com/fabriziosalmi/l0-memory
- Site: https://fabriziosalmi.github.io/l0-memory/
- Language: Go
- License: MIT
- Topics: ai-assistant, golang, llm, mcp, mcp-server, memory, sqlite, vscode-extension

Long-term memory for AI assistants, backed by a single Go binary that speaks
the [Model Context Protocol](https://modelcontextprotocol.io/) over stdio
and exposes the same SQLite store via a CLI. Memories are partitioned by
scope, can be pinned, linked into a typed graph, and tracked for freshness.
A VSCode extension provides a sidebar UI, including a force-directed
visualisation of the graph.

The store is local and plaintext. By default there is no network listener
and no embeddings — search is pure SQLite FTS5. Point `LTM_EMBEDDING_URL`
at an OpenAI-compatible endpoint (Ollama, LM Studio, vLLM, …) to opt into
hybrid retrieval, which blends FTS5 with vector similarity. The Go side has
zero CGO dependencies; the binary cross-compiles to every supported
platform.

## Repository layout

```
server/             Go MCP server + CLI (the `ltm` binary)
extension/          VSCode extension (TreeView UI + bundled binaries)
extension-browser/  Web Clipper browser extension (Manifest V3)
integrations/       Host and shell integrations (Claude Code, Git hooks)
```

## Install

### From a release

Download from the [releases page](https://github.com/fabriziosalmi/l0-memory/releases):

- `ltm-<os>-<arch>.tar.gz` (or `.zip` on Windows). Extract and place `ltm` on
  your `PATH`.
- `l0-memory-<version>.vsix`. Install the extension with
  `code --install-extension l0-memory-<version>.vsix`.

The macOS binaries in the release archives are ad-hoc codesigned. See
[SECURITY.md](https://github.com/fabriziosalmi/l0-memory/blob/main/SECURITY.md) for the rationale (Sequoia/Tahoe provenance gate).

[Cut here. The rest is in the README at the source.]
