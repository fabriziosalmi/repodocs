# synapseed

Pure Rust Semantic AI Middleware

- Source: https://github.com/fabriziosalmi/synapseed
- Site: https://fabriziosalmi.github.io/synapseed/
- Language: Rust
- License: Apache-2.0
- Topics: ai, code-intelligence, developer-tools, mcp, rust

**A practical code intelligence tool that helps AI assistants understand your codebase.**

## What Does It Do Today?

SYNAPSEED is a **code analysis tool** that provides AI assistants (like Claude) with deep understanding of your codebase:

- 🔍 **Find symbols instantly** - Search for functions, structs, or variables across your entire project
- 🛡️ **Catch secrets before they leak** - Scans for API keys, passwords, and sensitive data in real-time
- 📊 **Understand code evolution** - See who changed what, when, and why with git history analysis
- 🏗️ **Measure code health** - Get architecture quality scores and identify coupling issues
- 🐛 **Live error detection** - Background compilation with instant diagnostics

Think of it as giving your AI assistant X-ray vision for code. Instead of just seeing text files, it understands structure, relationships, and history.

### Real-World Examples

**Example 1: Finding Authentication Code**

```bash
$ synapseed search "authentication logic"
✓ Found in src/auth/verify.rs:45 - verify_user_credentials()
✓ Found in src/middleware/auth.rs:12 - AuthenticationMiddleware
✓ Found in tests/auth_test.rs:67 - test_invalid_credentials()
```

**Example 2: Detecting Secrets**

```bash
$ synapseed scan --text "AWS_KEY=<token>"
⚠ ALERT: AWS Access Key detected at position 8
✓ Sanitized: AWS_KEY=[REDACTED]
```

**Example 3: Understanding Code Changes**

```bash
$ synapseed ask "why is the login failing?"
🔍 Analyzing codebase...
✓ Found 3 recent changes to auth/ (last 48h)
✓ Commit abc123: "fix: handle empty password case"
✓ Possible cause: New validation in verify_credentials() may reject edge cases
```

[Cut here. The rest is in the README at the source.]
