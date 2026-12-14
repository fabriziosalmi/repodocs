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

[Cut here. The rest is in the README at the source.]
