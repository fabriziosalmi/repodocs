# proxmox-lxc-autoscale

Automatically scale LXC containers resources on Proxmox hosts

- Source: https://github.com/fabriziosalmi/proxmox-lxc-autoscale
- Site: https://fabriziosalmi.github.io/proxmox-lxc-autoscale/
- Language: Python
- License: MIT
- Topics: autoscaler, autoscaling, autoscaling-groups, containers, lxc, lxc-containers, proxmox, proxmox-infrastructure, proxmox-tools, scalability

# LXC AutoScale

**LXC AutoScale** is an async resource management daemon for Proxmox environments. It automatically adjusts CPU and memory allocations for LXC containers based on real-time usage metrics and predefined thresholds. It runs on the Proxmox node or drives one over SSH. Container cloning (horizontal scaling) exists but is experimental and has known defects; see [Feature status](https://github.com/fabriziosalmi/proxmox-lxc-autoscale/wiki/Feature-Status) before enabling it.

- **v2.0** — async architecture, Pydantic config, security hardening
- **Tested on Proxmox VE 8.x (8.3.3) and 9.1**, Python 3.10 to 3.14

**Quick Start**

| Method    | Instructions |
|-----------|--------------|
| Docker    | [Docker](https://github.com/fabriziosalmi/proxmox-lxc-autoscale/blob/main/docs/guide/docker.md) |
| No Docker | [Install script](https://github.com/fabriziosalmi/proxmox-lxc-autoscale/blob/main/README.md#quick-start) |

## Features

- **Async architecture** — fully non-blocking event loop using `asyncio`
- **Pydantic configuration** with type validation and `${ENV_VAR}` expansion for secrets
- Automatic vertical scaling of CPU cores and memory based on usage thresholds
- Horizontal scaling via container cloning (experimental)
- Per-container or per-group threshold configuration using tiers
- **CPU core pinning** to an L3 cache domain (`l3:N`, a CCD on AMD), a NUMA node (`numa:N`), or to P-cores and E-cores on hybrid Intel
- **Cgroup-based metrics** for both CPU and memory (no `pct exec` needed)
- **Timezone-aware** off-peak scheduling (configurable, defaults

[Cut here. The rest is in the README at the source.]
