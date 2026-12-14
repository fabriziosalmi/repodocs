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
2.

[Cut here. The rest is in the README at the source.]
