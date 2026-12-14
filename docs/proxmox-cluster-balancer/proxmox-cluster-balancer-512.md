# proxmox-cluster-balancer

Balance, scale, migrate your LXC fleet across your Proxmox nodes

- Source: https://github.com/fabriziosalmi/proxmox-cluster-balancer
- Language: Python
- License: MIT
- Topics: autoscale, balancer, cluster, proxmox, proxmox-cluster

## 📝 **Summary**

**Proxmox Cluster Balancer** is a Python-based tool designed to optimize resource utilization and maintain balance within your Proxmox virtual environment. It connects to multiple Proxmox hosts via SSH, monitors system and container load, gathers performance metrics, and suggests container migrations to ensure efficient resource allocation and optimal performance.

> [!IMPORTANT]
> This is a **Proof of Concept (PoC)** tool. It is intended solely for **reference purposes**, demonstration and as a starting point to compare or customize existing Proxmox scaling methods. The tool provides **suggestions only** and does **not automatically perform migrations** or enforce load balancing. Always validate its recommendations before making any changes to your production environment. It is crucial to understand the impacts of your configuration before implementing any change.

## 📂 **Project Structure**

```
.
├── config.py          # ⚙️ Loads and validates configuration from YAML
├── config.yaml        # 📝 YAML configuration file for the system
├── functions.py       # 🔗 Handles SSH connections and retrieves system/container metrics
├── logger.py          # 📋 Configures and provides logging capabilities
├── main.py            # 🚀 Main application script for balancing the proxmox cluster
├── sensors.py         # 📊 Monitors system/container metrics, checks against thresholds
├── triggers.py        # ⚡ Handles actions for alerts and container migrations
└── utils.py           # 🛠️ Contains general utility functions
```

## ✨ **Key Features**

- **🔒 Secure SSH Connectivity:** Establishes secure connections to

[Cut here. The rest is in the README at the source.]
