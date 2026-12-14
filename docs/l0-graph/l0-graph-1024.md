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
- **Says what it did not see**: unparsed languages and skipped files are counted in every answer, and the gate does not pass when they are the larger part (`INCONCLUSIVE`).
- **Incremental cache outside the repository**: per-file FNV-1a hashes and extracts are stored under `$XDG_CACHE_HOME/l0-graph` or `$HOME/.cache/l0-graph`, so target working trees stay clean. Entries written by a different build are ignored.

## Supported Languages and Entities

| Language | Extensions | Extracted Nodes | Extracted Edges |
| :--- | :--- | :--- | :--- |
| Rust | `.rs` | `file`, `fn`, `struct` (also enums), `trait`, `endpoint`, `table`, `env` | `DEFINES`, `IMPORTS`, `CALLS`, `IMPLEMENTS`, `READS_TABLE`, `WRITES_TABLE`, `USES_ENV` |
| Python | `.py` | `file`, `fn`, `class`, `endpoint`, `table`, `env` | `DEFINES`, `IMPORTS`, `CALLS`, `IMPLEMENTS`, `READS_TABLE`, `WRITES_TABLE`, `USES_ENV` |
| TypeScript / JS | `.ts`, `.tsx`, `.mts`, `.cts`, `.js`, `.jsx`, `.mjs`, `.cjs` | `file`, `fn`, `class`, `interface`, `table`, `env` | `DEFINES`, `IMPORTS`, `CALLS`, `READS_TABLE`, `WRITES_TABLE`, `USES_ENV` |
| Go | `.go` | `file`, `fn`, `struct`, `interface`, `table`, `env` | `DEFINES`, `IMPORTS`, `CALLS`, `READS_TABLE`, `WRITES_TABLE`, `USES_ENV` |
| SQL | `.sql` | `file`, `table` | `DEFINES`, `FOREIGN_KEY` |

Tests are recognised by:

- Rust attributes: `#[test]` and the attributes that end in `::test` or `_test`, `#[rstest]`, `#[test_case]`, `#[bench]`, `#[quickcheck]`, and a `#[cfg(...)]` that holds only in a test build: `test` and `all(test, unix)`, not `any(test, feature = "x")` or `not(test)`;
- Python names, in any file: `test_*` functions and `Test*` classes;
- paths: a `tests/` or `__tests__/` directory at any level, `*_test.rs`, `*_test.py`, `*_test.go`, `test_*`, `tests.rs`, and for every TS/JS extension also `*.test.*`, `*.spec.*` and a `test/` directory. Everything in such a file is test code.

In Rust, Go and TS/JS a name alone makes no test: `testConnection` in `client.ts` and `TestConnection` in `client.go` are production code.

In Jest, Vitest and similar frameworks the calls sit in callbacks with no name, so they belong to the test file.

[Cut here. The rest is in the README at the source.]
