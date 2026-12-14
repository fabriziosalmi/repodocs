# proxmox-vm-autoscale

Automatically scale virtual machines resources on Proxmox hosts

- Source: https://github.com/fabriziosalmi/proxmox-vm-autoscale
- Site: https://fabriziosalmi.github.io/proxmox-vm-autoscale/
- Language: Python
- License: MIT
- Topics: autoscale, autoscaling, proxmox, proxmox-infrastructure, resource-manager, scaling, threshold, virtual-machine

Automatically adjust the CPU cores and RAM of Proxmox VE virtual machines based on how much of each they are actually using.

A systemd service that connects to your Proxmox nodes over SSH and drives the standard `qm` and `pvesh` tools. No agent inside the guests, no API token.

📖 **[Documentation](https://fabriziosalmi.github.io/proxmox-vm-autoscale/)** — installation, configuration reference, troubleshooting, security model and known limitations.

## How it works

Every `check_interval` seconds, for each VM you list: confirm the guest is running, check that the **host** still has headroom, read the guest's CPU and RAM usage, and compare it against your thresholds. Above the high mark it adds one core or 512 MB; below the low mark it removes one. Limits and a per-resource cooldown bound how far and how fast.

With hotplug and NUMA enabled on a guest, vCPU and balloon memory changes apply live. Where they cannot, the service says so in the log rather than pretending.

→ [How scaling decisions are made](https://fabriziosalmi.github.io/proxmox-vm-autoscale/guide/how-it-works.html)

## What it does not do

- **No horizontal scaling** — it never creates, clones, destroys or migrates a VM
- **No LXC containers** — see [proxmox-lxc-autoscale](https://github.com/fabriziosalmi/proxmox-lxc-autoscale)
- **No disk, network or GPU scaling** — CPU cores, vCPUs and memory only
- **No prediction** — one instantaneous sample per cycle, no smoothing or trend analysis

## Requirements

- Proxmox VE 6.0 or newer on the target nodes
- Python 3.10 or newer (CI tests 3.10 – 3.12)
- SSH access to

[Cut here. The rest is in the README at the source.]
