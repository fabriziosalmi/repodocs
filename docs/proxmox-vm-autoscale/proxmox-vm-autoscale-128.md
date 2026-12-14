# proxmox-vm-autoscale

Automatically scale virtual machines resources on Proxmox hosts

- Source: https://github.com/fabriziosalmi/proxmox-vm-autoscale

Automatically adjust the CPU cores and RAM of Proxmox VE virtual machines based on how much of each they are actually using.

A systemd service that connects to your Proxmox nodes over SSH and drives the standard `qm` and `pvesh` tools. No agent inside the guests, no API token.

[Cut here. The rest is in the README at the source.]
