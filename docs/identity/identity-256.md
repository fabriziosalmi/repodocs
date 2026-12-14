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

[Cut here. The rest is in the README at the source.]
