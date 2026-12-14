# l0-graph

Minimal zero-dependency deterministic code and schema knowledge graph (CLI + MCP)

- Source: https://github.com/fabriziosalmi/l0-graph
- Language: Rust
- License: MIT
- Topics: architecture, cli, code-graph, mcp, mcp-server, rust, static-analysis

Minimal, zero-dependency deterministic code and schema graph for AI coding agents and CI gates. Built in pure Rust (`std` only) as a single binary providing both a compact CLI and a Model Context Protocol (MCP) server over `stdio`.

## Overview

`l0-graph` parses source repositories into a directed property graph of files, types, functions, HTTP endpoints, SQL tables, and environment variables. It uses no LLM and no external parser: a character-level sanitizer blanks comments and string bodies (keeping the strings for SQL, route, and env-var inspection), then line-oriented extractors find declarations and call sites, and a resolver links call sites to definitions using imports, qualifiers, and file locality. The same input always produces the same graph.

Key properties:

- **Zero external dependencies**: `[dependencies]` in `Cargo.toml` is empty. The stripped release binary is about 870 KB (macOS arm64).
- **Cross-stack linking**: functions are linked to embedded SQL tables (`READS_TABLE`, `WRITES_TABLE`), SQL schemas to each other (`FOREIGN_KEY`), environment variables (`USES_ENV`), and Rust/Python HTTP route attributes or decorators (`Endpoint`).
- **Blast radius with test reachability**: reverse callers up to N hops, and whether any test function reaches the target (`COVERED`, `COVERED_BEYOND_DEPTH`, `UNCOVERED_HIGH_RISK`, `UNREFERENCED_OR_ENTRYPOINT`).
- **Topological diagnostics**: PageRank and degree coupling for hotspots, Tarjan SCC for file and call cycles, label propagation for communities, in-degree zero for unreferenced symbols.

[Cut here. The rest is in the README at the source.]
