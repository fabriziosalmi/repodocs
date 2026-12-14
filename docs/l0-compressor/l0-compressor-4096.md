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

```
command output
  --> line normalization (progress bars, backspace/bell, giant JSON lines)
  --> ANSI escape stripping
  --> unified-diff context collapsing (keep changes, drop unchanged runs)
  --> line collapsing (identical & prefix-based) (×N)
  --> blank line squeezing
  --> head/tail buffering (30 + 30 lines)
  --> clean-success squelch (exit 0 + no error signal: trim the tail further)
  --> metrics logging
  --> filtered output
```

**Clean-success squelch:** on a zero exit with no error/warning signal anywhere
in the output, the tail window is trimmed further — the middle of a clean
build/test/install is progress noise, and 30 tail lines are rarely needed to
confirm success. The head (command echo) is always kept, the summary line
always survives, and the moment any `error`/`warn`/`fail`/`panic`/… signal
appears — or the command exits non-zero — the full tail is restored. Disable
with `--no-squelch` or `squelch = false` in config.

## Benchmarks

Savings measured with real tokenizers (tiktoken `o200k_base` / `cl100k_base`)
on captured real command outputs, replayed through the release binary at
default settings — not the bytes÷4 estimate the built-in telemetry uses:

| Output | Lines | o200k tokens | saved |
|---|---|---|---|
| `cargo test` (354 tests) | 373 → 22 | 5360 → 189 | 96.5% |
| `cargo build --release` (clean, 33 crates) | 30 → 2 | 387 → 27 | 93.0% |
| `git log --stat -120` | 1390 → 66 | 18439 → 807 | 95.6% |
| `git show` (code diff) | 429 → 42 | 5203 → 445 | 91.4% |
| `npm ls --all` | 222 → 42 | 4388 → 536 | 87.8% |
| service log dump, 5100 lines, exit 1 | 5100 → 156 | 161759 → 4716 | 97.1% |
| **Total (weighted)** | | 195536 → 6720 | **96.6%** |

These numbers describe noisy outputs (the corpus is committed for
reproducibility); short outputs below the truncation threshold pass through
and session-wide savings depend on your command mix — the telemetry reports
50–80% on typical sessions. Reproduce with
`cargo run --release --example token_benchmark`; details in
[benchmarks/RESULTS.md](https://github.com/fabriziosalmi/l0-compressor/blob/master/benchmarks/RESULTS.md).

## Installation

### Prebuilt binary (no Rust needed)

Download a prebuilt binary for your platform (macOS arm64/x64, Linux x64) from the
latest release and install it to `~/.local/bin/` (with the `l0-comp` and `t` aliases):

```sh
curl -fsSL https://raw.githubusercontent.com/fabriziosalmi/l0-compressor/master/install-binary.sh | sh
```

### Homebrew (macOS / Linux)

```sh
brew tap fabriziosalmi/l0-compressor https://github.com/fabriziosalmi/l0-compressor
brew install l0-compressor
```

### From source (non-interactive)

Builds with Rust/Cargo and installs to `~/.local/bin/`:

```sh
curl -fsSL https://raw.githubusercontent.com/fabriziosalmi/l0-compressor/master/install.sh | bash
```

### Interactive Installer

Clone the repository and run the setup script for a guided interactive install:

```sh
git clone https://github.com/fabriziosalmi/l0-compressor.git
cd l0-compressor
./install.sh
```

### Manual Build

```sh
cargo build --release
cp target/release/l0-compressor /usr/local/bin/
```

### Verify

```sh
l0-compressor --version
# l0-compressor 0.3.0 (abc1234)
```

> **Upgrading from l0-cache:** the project was renamed in 0.2.0. On first run
> the new binary migrates the data and config directories non-destructively
> (`…/l0-cache/` → `…/l0-compressor/`); metrics, adaptive tunes, and config
> carry over. `L0_CACHE_GUARD` / `L0_CACHE_NO_TELEMETRY` are still read as
> deprecated fallbacks until the next major version.

## Usage

```sh
# Filtered output (default: 30 head + 30 tail, threshold 100 lines)
l0-compressor cargo test

# Full output, metrics still logged
l0-compressor --raw cargo test

# Interactive commands pass through unchanged
l0-compressor -i vim file.txt

# Token savings report
l0-compressor --stats
l0-compressor --stats --since 7d

# Custom head/tail
l0-compressor --head 50 --tail 50 cargo build

# More tail lines on error (default: 120)
l0-compressor --tail-error 200 cargo test

# Auto-tuning is enabled by default. To disable it:
l0-compressor --no-auto cargo test

# Diagnose system installation, shell configuration, and active LLM editors
l0-compressor --doctor

# Custom success optimization floor and failure backoff ceiling
l0-compressor --auto-floor 15 --auto-ceiling 500 cargo test

# Custom token divisor ratio (e.g. 8 bytes per token)
l0-compressor --token-factor 8 cargo test
```

## Options

```
--raw                Print output verbatim (no head/tail truncation, no collapsing
                     or JSON squashing); ANSI is still stripped and a 1 MB/line and
                     256 MB total OOM cap still apply. Metrics are still logged.
-i, --interactive    Passthrough mode (stdin/stdout/stderr inherited)
--head N             Lines to keep from start (default: 30)
--tail N             Lines to keep from end (default: 30)
--tail-error N       Tail lines on non-zero exit (default: 120)
--threshold N        Only truncate if output exceeds N lines (default: 100)
--no-squelch         Disable the clean-success squelch (keep the full tail on clean exits)
--only-errors        Keep only lines matching error/warn/fail/panic/exception/etc.
--recover            On a failing command whose output was truncated, save the full
                     output to a temp file and point to it in the banner (so the agent
                     can read the omitted lines without re-running). Off by default.
--idle-timeout N     SIGKILL the command (and its process group) after N seconds with
                     no output (prevents interactive-prompt deadlocks). 0 = off.
--no-auto            Disable adaptive auto-tuning of parameters
--quiet, -q          Suppress l0-compressor's own stderr notices (e.g. auto-tuning)
--guard              Force-enable the safety guard (see "Safety Guard" below)
--no-guard           Force-disable the safety guard
--doctor             Diagnose system installation, shell environment, and active LLM editors
--auto-floor N       Floor for success optimization decay (default: 10)
--auto-ceiling N     Ceiling for failure backoff tail expansion (default: 1000)
--token-factor N     Divisor for token estimation (default: 4)
--stats              Show token savings report
--since DURATION     Filter stats/discover (e.g. 7d, 24h, 30m)
--discover           Show an optimization advisory (keep / drop / footprint) from metrics
--json               Output --stats as JSON instead of the dashboard
--cost-per-mtok N    USD per million tokens; when > 0, show cost saved in --stats/--discover
--reset-stats        Delete ALL recorded telemetry (destructive, cannot be undone)
--completions SHELL  Generate shell completions (bash, zsh, fish, elvish, powershell)
--version            Print version with git commit hash
```

## Telemetry Dashboard

`l0-compressor --stats` renders an aggregated savings report — total runs, tokens
saved, per-command efficiency with proportional bars, and an `AUTO-TUNING`
section that reports per-event firing counts plus a `noisy` counter (failure
expansions that fired on zero-output runs — the false-positive surface):

[Cut here. The rest is in the README at the source.]
