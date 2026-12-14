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

## Install

Node 20 or later; building the VS Code extension needs Node 22, which is also what the CI runs on.

```bash
git clone https://github.com/fabriziosalmi/git-infra.git
cd git-infra
npm ci
npm run build
npm link            # optional: puts "git-infra" in the PATH
```

Without `npm link`, use `node /path/to/git-infra/dist/index.js` in place of `git-infra`.

### Where it reads and writes

| what | default | override |
|---|---|---|
| root: the folder that contains your repos | `~/Documents/git` | `GIT_INFRA_ROOT` |
| registry | `<root>/git-infra/registry.yaml` | `GIT_INFRA_REGISTRY` |

The scan looks at the repos directly under the root and one level down (`GROUP/app`). Set the same
variables for the CLI and for the MCP server, or they will use different registries. The extension
has its own settings, `gitInfra.root` and `gitInfra.registryPath`.

### Keep the registry private

**The registry describes your infrastructure**: machines, addresses, how to reach them, where the
secrets are kept. Do not publish it.

[Cut here. The rest is in the README at the source.]
