# proxmox-lxc-autoscale-ml

Automatically scale the LXC containers resources on Proxmox hosts with AI

- Source: https://github.com/fabriziosalmi/proxmox-lxc-autoscale-ml

# LXC AutoScale ML

**LXC AutoScale ML** adjusts the CPU and memory allocated to Proxmox LXC
containers. It collects per-container metrics, trains an anomaly detection model
on each container's own history, and applies changes through `pct` on the host.

[Cut here. The rest is in the README at the source.]
