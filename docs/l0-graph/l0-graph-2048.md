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

In Jest, Vitest and similar frameworks the calls sit in callbacks with no name, so they belong to the test file. A test file counts as a test through what it calls; importing a symbol alone does not cover it.

### Identifiers

A symbol is `fn:src/engine.rs::cache_dir`, or `fn:src/engine.rs::ScanStats::whole` for a method. When a file declares the same name more than once, each declaration keeps its own node: one that no function, module or class encloses keeps the plain identifier, and the others add what encloses them (`fn:app.ts::onClick@Pay`), then a number when that is the same too (`open#2`). Line numbers are not part of an identifier, so a baseline survives edits elsewhere in the file. A number follows the order in the file: another declaration with the same name and the same place, written before the others, moves it.

Overloads of a TypeScript function, types with one name in one scope and, in Python, every definition of a name in one scope (a property and its setter, the branches of an `if`) are one symbol.

### What is not in the graph

Two lines close every answer when they apply, and `--json` carries the same counts:

- `NOT PARSED` (`unparsed` in JSON): source files in languages without a parser (Swift, Java, Kotlin, C and C++, C#, Ruby, PHP and the rest of `UNPARSED_SOURCE_EXTS` in `src/scanner.rs`). Shell scripts, markup and configuration are not counted.
- `SKIPPED` (`skipped` in JSON): files in a supported language that were left out, or read only in part, with the reason: `over-2MB`, `not-utf8`, `unreadable`, `over-budget`, `over-file-cap`, `dir-too-deep`. `manifest-unused` counts the `Cargo.toml` and `go.mod` files over a limit: imports through them look external.

Left out on purpose, and not counted: dot-directories, build, vendor and dependency directories (`IGNORED_DIRS`), what the root `.gitignore` names (see Known limitations), symbolic links, and generated files (`*.min.js`, `*.bundle.js`, `*.d.ts`, `*.d.mts`, `*.d.cts`).

## Installation

```bash
cargo build --release
install -m 755 target/release/l0-graph ~/.cargo/bin/l0-graph
```

The minimum supported Rust version is 1.75 (checked in CI).

## CLI Usage

```text
l0-graph [report|scan] [path] [--top N] [--json] [--no-cache]
l0-graph symbol <query> [path]
l0-graph blast <symbol|table:name|env:VAR> [path] [--depth N]
l0-graph path <from> <to> [path]
l0-graph hotspots [path] [--top N]
l0-graph cycles [path]
l0-graph communities [path] [--top N]
l0-graph dead [path]
l0-graph check [path] [--max-cycles N] [--min-in N] [--strict] [--quiet|-q]
l0-graph save-baseline [path]
l0-graph diff [path]
l0-graph mcp [path]
```

`path` can be a directory or a single source file. Every subcommand except `mcp` accepts `--no-cache`, and arguments after `--` are positional even when they start with a dash.

An unknown option, an option of another subcommand, a missing or non-numeric value, or an extra argument is named on stderr and exits `2` before anything is scanned: a typo cannot turn the gate into a pass, and `check src tests` does not answer for `src` alone.

### Examples

Generate an architectural report on a repository:

```bash
l0-graph report /path/to/repo
```

Compute the transitive blast radius and test reachability of a SQL table or a function:

```bash
l0-graph blast table:memories /path/to/repo --depth 4
l0-graph blast extract_file .
```

Find the shortest call or dependency path between two symbols. When no directed path exists, the output says so and shows the undirected connection with backward steps drawn as `<--[KIND]--`:

```bash
l0-graph path main tarjan_scc .
```

A name can belong to more than one symbol. `symbol`, `blast` and `path` answer about one of them and name the others on an `AMBIGUOUS` line; pass a full id, such as `fn:src/engine.rs::cache_dir`, to choose.

Run as an architectural gate:

```bash
l0-graph check . --strict --quiet
```

`--quiet` prints nothing when the gate passes on a graph that has every source file. When something is `NOT PARSED` or `SKIPPED` the verdict and the counts are printed, also on a pass.

`check` fails when there are more cycles than `--max-cycles` (default 0), or when a symbol is an uncovered hotspot: at least `--min-in` uses (default 3) and no test that

[Cut here. The rest is in the README at the source.]
