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

[Cut here. The rest is in the README at the source.]
