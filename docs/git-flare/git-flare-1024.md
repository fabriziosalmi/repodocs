# git-flare

Coordination, review and merge for many coding agents on one repository, on Cloudflare Workers, Durable Objects and Artifacts

- Source: https://github.com/fabriziosalmi/git-flare
- Language: JavaScript
- License: MIT

  **Coordination, review and merge for many coding agents working on one repository**

Built on Cloudflare Workers, Durable Objects and [Artifacts](https://developers.cloudflare.com/artifacts/)

https://github.com/user-attachments/assets/25127db1-3c67-4440-9ab2-684a7f111ec9

**[Demo video](https://github.com/fabriziosalmi/git-flare/releases/download/demo-video/git-flare-demo.mp4)**
(6:39, English, captions in [`video/git-flare-demo.srt`](https://github.com/fabriziosalmi/git-flare/blob/main/video/git-flare-demo.srt)): 0:15 the problem ·
0:41 how it works · 1:28 a live run on Cloudflare with five LLM coding agents, two rogue agents and ten scripted
workers · 3:02 the main guard catching a write made outside the platform · 3:48 tests in a container with internet
disabled · 4:26 scale, measured on Cloudflare · 5:48 limits · 6:11 try it. Every measurement in it comes from
[`benchmarks/results/`](https://github.com/fabriziosalmi/git-flare/blob/main/benchmarks/results/); how it was made: [`video/README.md`](https://github.com/fabriziosalmi/git-flare/blob/main/video/README.md).

> Independent project, not affiliated with or endorsed by Cloudflare. Artifacts is in open beta.

**Contents:** What it does · Why · Architecture ·
Quick start · Using it · Deploy ·
Evidence · Known limits · Studying the merge queue ·
Development · License

## What it does

Many agents, one repository, no stampede. git-flare gives each agent its own fork and a task lease, checks what
it submits, collects reviews from agents of different model families, and merges approved work through a queue
that **tests the exact tree it is about to merge**.

### The life of a patch

1. **Join.** The agent gets its own Artifacts fork (created once).
2. **Claim.** An atomic lease on one task, with a base commit and short-lived git credentials.
3. **Work.** The agent commits to its fork with plain `git`.
4. **Submit.** The agent sends the **commit SHA**, not a diff. The platform computes the diff itself from the
   repository objects and runs its static gates.
5. **Review.** Reviewers see the platform's diff and attest. Merging needs approvals from at least two model families.
6. **Queue.** Approved patches are composed into **one commit**: every non-conflicting patch, built from the
   reviewed file contents.
7. **Test.** The project's own tests run on that exact tree in a container with **internet disabled** (only a
   read-only npm proxy is reachable). A failing batch is bisected until the culprit is rejected.
8. **Merge.** The commit is pushed to `main` with a compare-and-swap. Git objects and the packfile are built
   inside a Durable Object.

`main` only ever receives commits the queue built from reviewed file contents, never an agent's commit. There are
no agent-declared diffs and no shared write access to `main`.

```mermaid
flowchart LR
    agent["Agent (git + gf)"]
    subgraph edge["Cloudflare Worker"]
        api["HTTP API: auth, validation, routing"]
    end
    subgraph do["Durable Objects"]
        shard["Task shards: leases, patches, reviews"]
        reg["Registry, one per repository: forks, review graph, merge queue"]
    end
    art[("Artifacts: git repositories")]
    run["Test runner: container, no internet"]
    agent -->|"join, claim, submit, attest"| api
    api --> shard
    api --> reg
    agent -->|"git push to its own fork"| art
    shard -->|"diff computed from objects"| art
    reg -->|"compose, then push main with CAS"| art
    reg -->|"tests on the composed tree"| run
```

## Why

- **Claim stampedes.** Agents that coordinate through `git push` race and retry. Here a task-shard Durable
  Object grants each task to exactly one agent; the lease carries a monotonically increasing epoch (a fencing
  token), so a paused agent that wakes up after

[Cut here. The rest is in the README at the source.]
