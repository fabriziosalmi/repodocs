# l0-mail

Local Gmail MCP server for macOS that cannot send, delete or trash mail

- Source: https://github.com/fabriziosalmi/l0-mail
- Language: Go
- License: MIT
- Topics: ai-assistant, gmail, golang, macos, mcp, mcp-server, privacy

Local Gmail MCP server for AI assistants. Stdio, single Go binary, macOS only (secrets live in the login keychain).

Requirements: macOS, Go 1.26.12 or newer, the Xcode command line tools (`codesign`, `iconutil`), and ImageMagick (`brew install imagemagick`) for the icon of the app bundle.

An assistant can read and search mail, download attachments, label and archive in bulk with preview and undo, count exactly, create filters, write drafts, and group the inbox with a local metadata index. It cannot send, delete or trash mail: the server refuses those requests before they leave the process (see Safety model).

You use your own Google Cloud OAuth client. Mail goes from Gmail to your Mac and to the MCP client you connect

[Cut here. The rest is in the README at the source.]
