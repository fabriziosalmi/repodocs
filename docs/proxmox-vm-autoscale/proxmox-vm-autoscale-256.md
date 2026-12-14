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

Every `check_interval` seconds, for each VM you list: confirm the guest is running, check that the **host** still has

[Cut here. The rest is in the README at the source.]
