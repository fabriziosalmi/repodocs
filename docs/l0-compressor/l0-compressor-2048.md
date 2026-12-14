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

### Operational features

| Tool | Adaptive tuning | Blocks destructive cmds | Secret redaction | Full-output recovery | Local stats | Agent integrations | Native Windows |
|---|---|---|---|---|---|---|---|
| **l0-compressor** | ✅ 6 rules, persisted per `(cmd, args)` | ✅ guard, 161-case adversarial suite | ✅ telemetry args | ✅ `--recover` temp file | dashboard / JSON / `--discover` / `--doctor` | Claude Code + Gemini CLI hooks; rules files for Cursor/Cline/Copilot/Codex | experimental¹ |
| rtk | ❌ (static `discover`) | ❌ (exclusion lists) | partial (AWS) | ✅ tee on failure | ✅ + opt-in remote telemetry | 10+ agents | ✅ |
| snip | ❌ | ❌ | ❌ | ❌ | ✅ SQLite | 2 hooks + prompt injection for others | ❌ |
| lean-ctx | ✅ per-file read modes | guard layer | ✅ | ✅ 5 retrieval paths | ✅ signed ledger | 30+ agents | ✅ |
| squeez | ✅ context-pressure scaling | bypass only² | ❌ | ✅ blob store + retrieve | ✅ | 5 hosts | ✅ |
| sqz | ❌ | ❌ | ✅ entropy-based | ✅ `sqz expand` | ✅ | 7+ agents | ✅ |
| lowfat | ❌ | ❌ | ❌ | ❌ | ✅ | Claude Code, OpenCode | unverified |
| chop | ❌ | ❌ | ❌ | ❌ | ✅ `chop gain` | 4 agents | ✅ |
| omni | memory only | ❌ | ❌ | ✅ hash → store | ✅ | 6 agents | ✅ |

¹ Native Windows support is experimental: shipped as a prebuilt zip since v0.3.0, built and smoke-tested in CI, but with less field mileage than the unix builds. See Windows support.
² squeez routes risky commands around compression; it does not refuse to run them.

### Adjacent layers (different mechanism, same goal)

These compress context at the API-wire or MCP level rather than wrapping shell
commands; some bundle a command-output layer:

| Tool | ★ | Layer | Notes |
|---|---|---|---|
| [headroom](https://github.com/headroomlabs-ai/headroom) | ~57k | API proxy / library / MCP | AST-aware code compression, trained model; bundles rtk for shell output |
| [context-mode](https://github.com/mksglu/context-mode) | ~19k | MCP sandbox | output executes in a sandbox, never enters context; BM25 retrieval |
| [token-optimizer](https://github.com/alexgreensh/token-optimizer) | ~1.6k | hook archiving | outputs >4 KB archived and replaced with a retrieval pointer; PolyForm-NC license |
| [entroly](https://github.com/juyterman1000/entroly) | ~420 | API proxy / MCP | rank-select-compress with auditable "context receipts" |
| [tamp](https://github.com/sliday/tamp) | ~90 | localhost API proxy | 9-stage pipeline, default secret redaction |

Generic prompt compressors (Microsoft LLMLingua and similar) and
memory/codebase-index MCP servers solve a different problem and are omitted.

### Where l0-compressor is behind

- Per-command parsers (rtk, snip, chop) produce higher ratios and better
  semantic output on the commands they cover — e.g. grouped test failures.
  Generic filters do not match that on known commands.
- Windows support is newer and less field-tested than the others in the
  ✅ column, which have shipped Windows binaries for longer.
- No cross-call deduplication, file-read compression, MCP server, or session
  memory (squeez, sqz, lean-ctx, omni have one or more of these).
- The built-in `--stats` telemetry estimates tokens as bytes ÷ 4; only the
  offline [benchmark](https://github.com/fabriziosalmi/l0-compressor/blob/master/benchmarks/RESULTS.md) is tokenizer-measured.
- The smallest install base in the table.

### Where l0-compressor differentiates

- Identical behavior on unknown and proprietary CLIs, with no parser or filter
  set to maintain.
- Adaptive auto-tuning with persistence: six rules adjust `(head, tail,
  tail_error)` per `(cmd, args_hash)` bucket and compound across runs — see
  Adaptive auto-tuning. Only lean-ctx and squeez have
  comparable learning behavior, at other layers.
- A destructive-command guard with an adversarial regression suite; most tools
  in the table have no refusal mechanism at all.
- Documented, tested hardening: bounded memory, signal/process-group
  forwarding, symlink-safe recovery files, multibyte-safe line transforms.
- Conservative telemetry accounting: local-only, credential redaction, and a
  dashboard that discloses when a single command dominates the savings.

## How it works

AI coding agents read the full output of every shell command they run. Most of
it is noise: passing-test lines, progress bars, repeated build output. The
relevant information concentrates in the first lines (headers, command echo)
and the last lines (errors, summary, exit status).

`l0-compressor` wraps the command and applies a pipeline of generic streaming
filters:

[Cut here. The rest is in the README at the source.]
