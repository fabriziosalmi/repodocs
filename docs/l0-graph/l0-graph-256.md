# l0-graph

Minimal zero-dependency deterministic code and schema knowledge graph (CLI + MCP)

- Source: https://github.com/fabriziosalmi/l0-graph
- Language: Rust
- License: MIT
- Topics: architecture, cli, code-graph, mcp, mcp-server, rust, static-analysis

Minimal, zero-dependency deterministic code and schema graph for AI coding agents and CI gates. Built in pure Rust (`std` only) as a single binary providing both a compact CLI and a Model Context Protocol (MCP) server over `stdio`.

## Overview

`l0-graph` parses source repositories into a directed property graph of files, types, functions, HTTP endpoints, SQL tables, and environment variables. It uses no LLM and no external parser: a character-level sanitizer blanks comments and string bodies (keeping the strings for SQL, route, and env-var inspection), then line-oriented extractors find declarations and call sites, and a resolver links call sites to definitions using imports, qualifiers, and file

[Cut here. The rest is in the README at the source.]
