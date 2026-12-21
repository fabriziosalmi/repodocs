# fab-cli

One cli, one world.

- Source: https://github.com/fabriziosalmi/fab-cli
- Language: Go
- License: MIT
- Topics: ai-agents, cli, command-line, developer-tools, devops, go, mcp, mcp-server, offline, security

# fab

One command in front of many: ask for a command in plain words, check a repository before a push, and run your tools without network unless you say so. It is a single Go binary with no dependencies, for macOS and Linux, and an MCP server for AI agents. The commands answer in English and in Italian; most of the articles that you can add are in Italian.

```sh
fab who uses port 8006             # the command to type, with the port filled in
fab comprimi ferie.mp4             # questions work in English and in Italian
fab cmd sys.disk.usage --exec      # run a command of the dictionary
fab gate                           # check this repository
fab 10.0.0.0/24                    # a value: port, CIDR, cron expression
```

`fab` uses no model. The answers come from a dictionary of commands built into the binary and from a knowledge base that you sync once and then read offline.

## Install

It needs Go 1.25 or later. Build it with a Go release that still gets security fixes, 1.26.12 or 1.27.5 and later: `net/http` and `encoding/json` in older releases have known vulnerabilities that fab reaches.

```sh
git clone https://github.com/fabriziosalmi/fab-cli.git
cd fab-cli
make install                       # builds, and installs to ~/.local/bin/fab (it must be on your PATH)
fab --online airlock               # optional: the articles behind "fab ask"
eval "$(fab completion zsh)"       # in ~/.zshrc; also bash and fish
```

The zsh completion also lets you type `?` and apostrophes in a question as they are. Without it, quote the question, or run `fab ask` alone and type it at the prompt.

[Cut here. The rest is in the README at the source.]
