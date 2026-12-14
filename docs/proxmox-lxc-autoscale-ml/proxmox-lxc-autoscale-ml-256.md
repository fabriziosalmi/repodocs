# proxmox-lxc-autoscale-ml

Automatically scale the LXC containers resources on Proxmox hosts with AI

- Source: https://github.com/fabriziosalmi/proxmox-lxc-autoscale-ml
- Site: https://fabriziosalmi.github.io/proxmox-lxc-autoscale-ml/
- Language: Python
- License: MIT
- Topics: api, api-rest, automation, autoscale, autoscaler, autoscaling, containers, lxc-containers, machine-learning, model, monitor, monitoring-tool, proxmox, resource-management, scalability

# LXC AutoScale ML

**LXC AutoScale ML** adjusts the CPU and memory allocated to Proxmox LXC
containers. It collects per-container metrics, trains an anomaly detection model
on each container's own history, and applies changes through `pct` on the host.
Resizing CPU and memory with `pct set` does not restart the container.

Three systemd services, sharing nothing but a metrics file on disk.

**Developed and tested on Proxmox VE 8 (Debian 12).**

[Cut here. The rest is in the README at the source.]
