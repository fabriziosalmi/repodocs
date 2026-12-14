# identity

One identity graph for every AI tool: local context file + static per-node API

- Source: https://github.com/fabriziosalmi/identity
- Site: https://fabriziosalmi.github.io/identity/llms.txt
- Language: Python
- License: MIT

One graph describing Fabrizio Salmi, for any AI tool: a local context file for his own agents, a static per-node API for everyone else.

Requires Python 3.9+ (standard library only).

## Files

- `graph.json`: public nodes and edges. Edit this.
- `graph.local.json`: local-only nodes and edges (clients, machines, personal). Git-ignored and never published, including its edges between public nodes. It is the only copy: keep it in your backups.
- `index.tmpl.html`: the home page template.
- `build.py`: validates the graph and writes
  - `docs/`: the static API served by GitHub Pages (commit it; CI fails if it is stale)
  - `IDENTITY.md`: public + local rendered, git-ignored, the file local agents read
- `install.sh`: builds, then links `IDENTITY.md` as the global context of Claude Code (`~/.claude/CLAUDE.md`), Gemini CLI and Antigravity (`~/.gemini/GEMINI.md`), Codex (`~/.codex/AGENTS.md`) and OpenCode (`~/.config/opencode/AGENTS.md`). Anything already at a target is moved to `<target>.bak.<timestamp>`. `./install.sh --uninstall` removes the links and restores the newest backups.

`IDENTITY.md` is generated and ends with the hash of what the build wrote. If a tool saves to its global memory, the edit lands there and the next build stops instead of overwriting it: move the change into the graph, delete `IDENTITY.md`, rebuild.

## Graph rules

- Node ids: lowercase letters, digits and hyphens. Node types: `person`, `role`, `client`, `project`, `skill`, `infra`, `preference`, `style`, `interest`, `link`. Ids are unique; edges must reference existing ids.
- An optional `ask` on a node is an object: `question`, `in_scope`, `out_of_scope`, `evidence`.

[Cut here. The rest is in the README at the source.]
