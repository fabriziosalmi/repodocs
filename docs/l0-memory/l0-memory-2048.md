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

### From source

```sh
make build           # server/ltm
make install         # build + install ltm to ~/.local/bin
make test            # go vet + go test -race
make vsix            # cross-compile all binaries + package the extension
```

`make install` places `ltm` at `~/.local/bin/ltm`; make sure that directory is on
your `PATH` (e.g. add `export PATH="$HOME/.local/bin:$PATH"` to your shell rc),
otherwise `ltm` won't be found in a fresh shell.

The default DB path is `~/.long-term-memory/memories.db`. Override with
`LTM_DB=/path/to.db`.

## Connecting an MCP host

`ltm` is a stdio MCP process. Every host that speaks MCP can use the same
SQLite store, so a memory saved from one tool is visible from another.
The store runs in WAL mode with a busy timeout, so several `ltm` processes
(MCP hosts, the VSCode extension, hooks, the CLI) can open it at the same time.

### Claude Code

```sh
make install-mcp
# equivalent to: claude mcp add l0-memory $(pwd)/server/ltm mcp
```

For **automatic** recall, also install the optional integration — a
`SessionStart` hook that injects your persona (pinned `user` scope) and the
current project's memory (`repo:<slug>`, pinned first), plus a `/checkpoint`
skill to save state at the end of a session:

```sh
make install-claude   # see integrations/claude-code/
```

### Claude Desktop

```sh
make install-mcp-desktop
# Edits the Claude Desktop config (macOS:
# ~/Library/Application Support/Claude/claude_desktop_config.json,
# Linux: ~/.config/Claude/claude_desktop_config.json), backs up the
# previous file, and points Claude Desktop at the local ltm binary.
# Quit and reopen Claude Desktop to pick up the change.
```

### Cursor / Cline / any other MCP host

Point the host at `ltm` with args `["mcp"]`. Example config snippet:

```json
{
  "mcpServers": {
    "l0-memory": {
      "command": "/absolute/path/to/ltm",
      "args": ["mcp"]
    }
  }
}
```

## MCP tools

| Tool               | Required args                       | Optional args                                | Behaviour |
|--------------------|-------------------------------------|----------------------------------------------|-----------|
| `memory_save`      | `key`, `value`                      | `scope`, `tags`, `origin`, `origin_agent`    | Insert or update by `(scope, key)`. `origin`/`origin_agent` record provenance. |
| `memory_get`       | `key`                               | `scope`, `expand`                            | Compact descriptor by default; pass `expand:true` for the full record. |
| `memory_search`    | `query`                             | `scope`, `limit`, `expand`                   | Search over key, value, tags. FTS5 by default; hybrid (FTS5 + vector) when an embedding endpoint is configured. Compact hits with snippet and score. |
| `memory_list`      | —                                   | `scope`, `limit`                             | Most recently updated entries, pinned first, archived hidden. |
| `memory_delete`    | `key`                               | `scope`                                      | Remove an entry. Cascades to incident links. |
| `memory_query`     | `key`, `path`                       | `scope`                                      | Slice a JSON-valued memory by JSON Pointer (RFC 6901) plus `*` wildcard. |
| `memory_pin`       | `key`, `pinned`                     | `scope`                                      | Toggle the pinned flag. Pinning implies a verify. |
| `memory_link`      | `from_key`, `to_key`, `rel`         | `from_scope`, `to_scope`                     | Create a typed edge `(from, to, rel)`. Re-linking is a no-op. |
| `memory_unlink`    | `from_key`, `to_key`, `rel`         | `from_scope`, `to_scope`                     | Remove a single edge. |
| `memory_links`     | `key`                               | `scope`                                      | List every link incident to a memory, in either direction. |
| `memory_traverse`  | `key`                               | `scope`, `depth`, `rel`, `direction`         | BFS subgraph view. Depth defaults to 1; direction `out`/`in`/`both`. |
| `memory_rename`    | `old_key`, `new_key`                | `scope`                                      | Atomic rename inside one scope. Cascades through incident links. |
| `memory_verify`    | `key`                               | `scope`                                      | Set `verified_at = now`. Compact views report `staleness_days`. |
| `memory_supersede` | `old_key`, `new_key`, `value`       | `scope`, `tags`                              | Archive the old key, create the new, link new `--supersedes→` old. |

Pinned memories are also exposed as MCP **resources** at
`memory:///<scope>/<key>`, so an MCP host that supports
`resources/list` + `resources/read` can attach pinned context without
calling `memory_get`. The server emits
`notifications/resources/list_changed` whenever the pinned set changes
(pin, unpin, supersede, delete of a pinned row).

### Search semantics

`memory_search` is backed by SQLite FTS5 with the `unicode61` tokenizer.

- Each whitespace-separated token becomes a prefix match, AND'd with the
  others. `caddy waf` matches entries containing both `caddy*` and `waf*`,
  ranked by BM25.
- Tokens that contain non-alphanumeric characters are quoted as phrases, so
  queries like `100%` or `"hello` do not break the parser.
- Punctuation in the indexed data (`_`, `-`, `.`, `:`, `/`, etc.) is a
  separator at index time, so `repo:caddy-waf` is matched by `caddy`,
  `waf`, or `repo`.
- Results order: FTS5 rank, then `updated_at DESC`.
- A query that fails to parse as FTS5 falls back to a case-insensitive
  `LIKE` substring scan with `%` and `_` treated literally.

### Hybrid retrieval

FTS5 only matches literal tokens and their prefixes, so a cross-lingual or
paraphrased query that shares no token with its target returns nothing —
`idee per migliorare la memoria` finds no match for a semantically perfect
English memory. Set `LTM_EMBEDDING_URL` (and `LTM_EMBEDDING_MODEL`) to an
OpenAI-compatible `/v1/embeddings` endpoint — Ollama, LM Studio, vLLM,
llmproxy, or OpenAI itself — to turn on hybrid retrieval:

[Cut here. The rest is in the README at the source.]
