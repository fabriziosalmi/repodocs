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
- **Timezone-aware** off-peak scheduling (configurable, defaults to UTC)
- Host CPU and memory reservation, subtracted from the pool the daemon considers available
- Container exclusion list (`ignore_lxc`)
- Energy efficiency mode that reduces resources during off-peak hours
- **SSH connection pool** with configurable host key verification (default: reject)
- Notifications via email (SMTP), Gotify, and Uptime Kuma (async, fire-and-forget)
- JSON metrics log with rotation (10MB limit)
- Local execution or remote execution via SSH
- Docker support with optional non-root user for API-only mode
- 445 tests, run in CI on Python 3.10 through 3.14
- **Boost/revert scaling mode** — temporary resource boosts with automatic revert after configurable duration

> [!NOTE]
> If you need to autoscale Virtual Machine resources on Proxmox hosts, you will like [this project](https://github.com/fabriziosalmi/proxmox-vm-autoscale).

## Quick Start

### Prerequisites

- **Proxmox VE 8.x or 9.x** (tested on 8.3.3 and 9.1.7)
- **Python 3.10+**. The daemon does not start on 3.9: a lock is built at import time and binds an event loop that the runtime then replaces. Proxmox VE 7 ships 3.9 and is no longer supported.
- **Root access** to the Proxmox host
- **LXC containers** already created and configured
- **Internet connection** for downloading the installation script

### Installation

```bash
curl -sSL https://raw.githubusercontent.com/fabriziosalmi/proxmox-lxc-autoscale/main/install.sh | bash
```

> [!TIP]
> Once installed, verify the service is running:
>
> ```bash
> systemctl status lxc_autoscale.service
> ```

### CPU Measurement

Starting with v1.2.0, CPU usage is measured via **host-side cgroup accounting** (cgroup v2/v1). This reads the kernel's own CPU time tracking for each container directly from the Proxmox host, without needing to execute commands inside containers. Benefits:

- Accurate measurements that match what Proxmox shows in its web UI
- No dependency on LXCFS being installed in containers
- Minimal overhead (simple file reads instead of `pct exec` per container)
- Works

[Cut here. The rest is in the README at the source.]
