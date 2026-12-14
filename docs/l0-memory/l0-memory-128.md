# l0-memory

Minimal long-term memory for AI assistants: Go MCP server + SQLite + VSCode extension

- Source: https://github.com/fabriziosalmi/l0-memory

Long-term memory for AI assistants, backed by a single Go binary that speaks
the [Model Context Protocol](https://modelcontextprotocol.io/) over stdio
and exposes the same SQLite store via a CLI. Memories are partitioned by
scope, can be pinned, linked into a typed graph, and tracked for freshness.

[Cut here. The rest is in the README at the source.]
