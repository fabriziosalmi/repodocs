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

| | Answers stated | Right | Near | Wrong | Listed or no answer |
|---|---|---|---|---|---|
| With the articles of fabgpt-faq | 51 | 37 | 10 | 4 | 69 |
| Commands only | 20 | 13 | 5 | 2 | 100 |

"Near" is the right subject and not exactly what was asked.

## Knowledge

The binary contains the dictionary of commands. The three knowledge bases are separate, public, and synced by you. `fab` records their digests and refuses a file that changed afterwards.

| Base | Used by | Language | Sync |
|---|---|---|---|
| [fabgpt-faq](https://github.com/fabriziosalmi/fabgpt-faq): articles and command cards on security, infrastructure and AI | `ask`, `code`, questions, `explain` | Italian, some in English | `fab --online airlock` |
| [repodocs](https://github.com/fabriziosalmi/repodocs): short documents of the author's public repositories | `repo` | English | clone it, then `fab airlock --repodocs <dir>` |
| [small-worlds](https://github.com/fabriziosalmi/small-worlds): 1,380 short definitions | `define` | Italian | clone it, then `fab airlock --small-worlds <dir>` |

A remote sync is protected by TLS only: there is no signature of the publisher.

## Network and isolation

- **No network by default.** Without `--online` or `FAB_ONLINE=1`, `fab` makes no request. On macOS the kernel also denies outbound connections to every tool that `fab` starts, through a Seatbelt profile. On Linux that second limit is declared and not enforced, and `fab posture` says so.
- **Exceptions.** The test command that `fab ship` runs, and local daemons reached through loopback, are outside the limit. [CONTRACT.md](https://github.com/fabriziosalmi/fab-cli/blob/main/CONTRACT.md#4-network-posture-contract) has the full list.
- **On request.** `--sandbox` gives the tool a clean environment, and `--jail` (macOS) confines the files it reads and writes.

## Commands

`fab <command> --help` has the options and the examples of each one.

[Cut here. The rest is in the README at the source.]
