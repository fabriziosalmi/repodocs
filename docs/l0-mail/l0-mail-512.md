# l0-mail

Local Gmail MCP server for macOS that cannot send, delete or trash mail

- Source: https://github.com/fabriziosalmi/l0-mail
- Language: Go
- License: MIT
- Topics: ai-assistant, gmail, golang, macos, mcp, mcp-server, privacy

Local Gmail MCP server for AI assistants. Stdio, single Go binary, macOS only (secrets live in the login keychain).

Requirements: macOS, Go 1.26.12 or newer, the Xcode command line tools (`codesign`, `iconutil`), and ImageMagick (`brew install imagemagick`) for the icon of the app bundle.

An assistant can read and search mail, download attachments, label and archive in bulk with preview and undo, count exactly, create filters, write drafts, and group the inbox with a local metadata index. It cannot send, delete or trash mail: the server refuses those requests before they leave the process (see Safety model).

You use your own Google Cloud OAuth client. Mail goes from Gmail to your Mac and to the MCP client you connect: with a cloud model, what the assistant reads reaches that model's provider. Use a restricted profile to withhold mail that must not.

## How a request flows

```mermaid
flowchart LR
  LLM["MCP client<br/>(Claude Code, Codex, ...)"] -->|stdio| T["tools.go<br/>fixed tool surface"]
  T --> P["profile filter<br/>withheld()"]
  P --> G["Gmail client"]
  G --> R["retry.go<br/>429 / quota 403"]
  R --> GU["guard.go<br/>method+host+path allowlist<br/>label and filter body check"]
  GU -->|https| API["gmail.googleapis.com<br/>oauth2.googleapis.com"]
  K[("macOS keychain<br/>client + token")] -.-> G
  T -.-> L[("audit.log<br/>ops.jsonl<br/>drafts.jsonl")]
  T -.-> IX[("index-&lt;profile&gt;.db<br/>metadata only")]
```

The retry layer sits above the guard, so a retried request is checked again. Token refresh goes through the same guard.

## Safety model

- **No sending, by construction.** Gmail OAuth has no scope that allows drafts without allowing send, so the guarantee is enforced in `guard.go`: every HTTP request

[Cut here. The rest is in the README at the source.]
