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

## What works out of the box

| You want | You need |
|---|---|
| Commands for a need, ports, CIDR, cron, `verify`, `explain` without fixes | Nothing else. A command needs its own program (`ffmpeg`, `openssl`, ...), and `fab` says when it is missing |
| Answers with an article (`ask`, `code`), fixes in `explain` | `fab --online airlock` |
| `repo`, `define` | The two other knowledge bases, below |
| `gate` | At least one of its checkers: `fab --online install l0-git` and `fab --online install def0`. [slopless](https://github.com/fabriziosalmi/slopless) is installed from its repository: the npm package with the same name is another project |
| `ship`, `guard`, `today` without `--dir` | [git-infra](https://github.com/fabriziosalmi/git-infra), the registry that knows how each of your repositories is tested. `git-infra scan` fills it |
| `eu-check` | Its three tools, from the catalog. `scanprivacy` also wants its browser (`scanprivacy install-browser`), and `certmate` asks your own [CertMate](https://github.com/fabriziosalmi/certmate) server (`CERTMATE_URL`, `CERTMATE_TOKEN`). What cannot run is left out of the verdict, and `fab` says so |

## Questions

When the first word is not a command, a tool or a value `fab` recognises, the whole line is a question. `fab` searches offline, and answers or says that it has no answer.

A question never starts a command: `fab` prints the line and you run it. `--exec`, `--yes` or `--copy` after a question do not change that: `fab` shows the answer, says that the option did nothing, gives the `fab cmd` line to type, and exits `1`. When it is not sure, it lists what comes close instead of stating one; at a terminal you pick by number, a script gets exit `1`. Words typed without the space between them are taken apart (`rinnovouncertificato`). The questions without an answer are kept in a file on your machine (`fab gaps`), which is never sent; `FAB_NO_GAPS=1` stops it.

An answer can be wrong: read the line before you run it. On 120 questions written by a model that had not seen `fab`, a third of them about things it may not cover, and judged by another that did not know which version had answered (14 December 2026):

[Cut here. The rest is in the README at the source.]
