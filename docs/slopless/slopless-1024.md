# slopless

Static analysis for AI-slop patterns. Regex, AST and type checks, auto-fix, SARIF output.

- Source: https://github.com/fabriziosalmi/slopless
- Site: https://fabriziosalmi.github.io/slopless/
- Language: TypeScript
- License: MIT
- Topics: ast, code-quality, developer-tools, github-actions, linter, llm-security, sarif, security, static-analysis, typescript

Slopless is a static analysis tool designed to identify and mitigate unstructured coding patterns, undocumented assumptions, and heuristic-driven development practices (colloquially termed "vibecoding"). It employs a multi-tiered analysis engine combining deterministic regular expressions, Abstract Syntax Tree (AST) inspection, and structural semantic heuristics.

## Architecture and Capabilities

- **Rule Engine**: 152 rigorous rules spanning security, maintainability, accessibility, and documentation integrity. Every rule ships executable examples — a snippet it must flag and one it must leave alone — run on every commit.
- **AST Inspection**: Deep structural validation to identify excessive cyclomatic complexity, parameter limits, and empty control flow blocks.
- **Deep Semantic Validation**: Opt-in TypeScript TypeChecker (`--type-check`) for resolving inherited types, identifying floating promises, and validating structural intent beyond AST boundaries.
- **Heuristic Auto-Fixes**: Autonomous modification of known anti-patterns (e.g., `var` to `let`) using `--fix`.
- **Concurrency Pooling**: Fault-tolerant AST parsing distributed across CPU-bound boundaries to guarantee stability on massive monorepos without OOM crashes.
- **Lexical Scoping**: Every string, comment and regular expression literal is mapped before a rule reads a byte — with the TypeScript scanner where it can, and a declarative tokeniser for Python, Go, Rust, shell, Java, C, C++, C#, Kotlin, Swift and Ruby. Each rule declares what it looks at (`code`, `strings`, `comments`, `regex`, `all`). A rule about `eval()` stays quiet inside a comment; a rule about insecure URLs does not read the pattern that validates them; a Python docstring is documentation rather than a string value.
- **Exceptions That Say Why**: A rule can skip test code that lives inside the file it tests (`#[cfg(test)] mod tests`), skip documentation comments in languages that mandate them, and be excused by name on one line with `// slopless-disable-next-line VBC-001 -- reason`. A project can claim its own vocabulary, so `blacklist` in a firewall is the domain rather than a finding — and the run reports how many findings that excused.
- **Rule Precedence**: A specific rule declares the general ones it `supersedes`, so a single `// TODO: implement this` produces one finding, not four.
- **In the editor, and while writing** ([how](https://fabriziosalmi.github.io/slopless/editor)): [`packages/vscode-slopless`](https://github.com/fabriziosalmi/slopless/blob/main/packages/vscode-slopless) is a language server and a Slopless panel — diagnostics as you type, and a list of what the rules found across the workspace, errors first, clicking one goes to the line. Build the `.vsix` and install it; it is not on the Marketplace. [`packages/mcp-slopless`](https://github.com/fabriziosalmi/slopless/blob/main/packages/mcp-slopless) is an MCP server, so a coding agent can check a buffer *before* it writes the file: `lint_text` takes the text and the path it will have, and the path is what decides whether it counts as test code. Both run the same engine and the same rules as the CLI.

## GitHub Action

```yaml
- uses: fabriziosalmi/slopless@v1
  with:
    patterns: "src/**/*.ts"      # optional; add format: sarif, type-check: "true", args: ...
```

Runs the bundled CLI directly — no npm install in your job. Exit code 1 on errors (warnings pass).

`@v1` is a moving tag: it follows every 1.x release, which is convenient and means
you are trusting this repository not to change under you. To remove that trust,
pin to the commit instead — Dependabot will keep it current:

[Cut here. The rest is in the README at the source.]
