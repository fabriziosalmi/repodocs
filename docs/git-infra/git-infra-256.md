# git-infra

Registry of where each repo can be tested before a release: CLI, MCP server, HTTP API, VS Code extension

- Source: https://github.com/fabriziosalmi/git-infra
- Language: TypeScript
- License: MIT
- Topics: ci-cd, cli, devops, mcp, mcp-server, typescript, vscode-extension

A registry of **where each repo can be tested before it is released**: on which real environment
(Proxmox VM, LXC container, docker, local machine, k8s), how to reach it, its architecture and the
exact command to run there. It also records **how the CI of the repo works**, on the exact forge
instance.

The same registry, one YAML file, is served by a **CLI**, an **MCP server** for coding assistants,
a local **HTTP API** and a **VS Code extension**.

The scanner collects evidence from the disk. It never decides: an entry counts as defined only when
a human has confirmed where and how the repo is tested.

[Cut here. The rest is in the README at the source.]
