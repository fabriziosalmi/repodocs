# l0-compressor

l0-comp compresses any command's output with generic, format-aware filters instead of maintaining a parser per tool.

- Source: https://github.com/fabriziosalmi/l0-compressor
- Site: https://fabriziosalmi.github.io/l0-compressor/
- Language: Rust
- License: MIT
- Topics: cli, developer-tools, llm, output-compression, rust

A CLI proxy written in Rust that reduces LLM token consumption by filtering,
truncating, and compressing command output. Prefix any command with
`l0-compressor` (or enable the transparent Claude Code / Gemini CLI hook) and
the output an AI coding agent reads shrinks by 50–80% on typical mixed
sessions (telemetry estimate) and 88–97% on noisy outputs (tokenizer-measured
— see Benchmarks), while exit codes, error tails, and output
ordering are preserved. Runs on macOS and Linux; native Windows support is
experimental (prebuilt zip from v0.3.0).

Documentation: [fabriziosalmi.github.io/l0-compressor](https://fabriziosalmi.github.io/l0-compressor/)

## Comparison

The category — compress command output before an AI coding agent reads it —
has several active implementations with different mechanisms. The tables below
cover the tools that operate at the same layer as l0-compressor (a wrapper or
hook around shell commands). Facts verified against each project's repository
on 2026-07-07; star counts are approximate and will drift. Savings figures are
each project's own claim, measured with different methodologies — they are not
directly comparable.

### Scope and mechanism

| Tool | ★ | Lang | License | Mechanism | Coverage | Unknown commands | Claimed savings |
|---|---|---|---|---|---|---|---|
| **l0-compressor** | — | Rust | MIT | generic streaming filters (head/tail, collapse, diff/JSON-aware) | any command | ✅ same behavior | 88–97% on noisy outputs (o200k-measured, [reproducible](https://github.com/fabriziosalmi/l0-compressor/blob/master/benchmarks/RESULTS.md)); 50–80% session-wide (estimate) |
| [rtk](https://github.com/rtk-ai/rtk) | ~69k | Rust | Apache-2.0 | per-command parsers, 4 strategies | 100+ commands | partial (passthrough) | 60–90% |
| [snip](https://github.com/edouard-claude/snip) | ~360 | Go | MIT | declarative YAML filters, 19 pipeline actions | 127 filters | partial | 60–90% |
| [lean-ctx](https://github.com/yvgude/lean-ctx) | ~3.1k | Rust | Apache-2.0 | shell hook + MCP server (81 tools) + wire proxy | 95+ patterns + file reads | partial | 60–90% |
| [squeez](https://github.com/claudioemmanuel/squeez) | ~160 | Rust | Apache-2.0 | hook pipeline + cross-call dedup (MinHash) + MCP | 100+ handlers | partial | 89% (own benchmark suite) |
| [sqz](https://github.com/ojuschugh1/sqz) | ~390 | Rust | ELv2¹ | per-command formatters + repeated-read dedup | 40+ formatters | partial | 24.7% avg (3k real runs) |
| [lowfat](https://github.com/zdk/lowfat) | ~550 | Rust | Apache-2.0 | pipe filter, 3 intensity levels + file-content compression | 6 curated filters + plugins | partial | 38–96% per command |
| [chop](https://github.com/AgusRdz/chop) | ~40 | Go | MIT | per-command filters | 52+ commands | partial | 50–90% |
| [omni](https://github.com/fajarhide/omni) | ~300 | Rust | MIT | noise filter + local session memory (SQLite) | generic + memory | ✅ | 70–90% |

¹ Elastic License 2.0 is not an OSI-approved open-source license.

[Cut here. The rest is in the README at the source.]
