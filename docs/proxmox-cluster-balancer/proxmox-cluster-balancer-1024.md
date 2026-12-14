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

- **🔒 Secure SSH Connectivity:** Establishes secure connections to Proxmox hosts using `paramiko` to collect real-time metrics and execute commands.
- **📊 Comprehensive Metrics Collection:** Gathers host and container-level metrics, including CPU load, memory usage, disk usage, and network activity, using Linux system commands.
- **📈 Dynamic Load Monitoring:** Continuously monitors system loads, identifies potential performance bottlenecks, and stores the results for better decision-making.
- **🚨 Configurable Alerts:** Triggers alerts when critical metrics exceed predefined safety thresholds. The tool provides a flexible structure, so it can be extended to support multiple notification channels like email, Slack, or SMS.
- **🔄 Intelligent Migration Suggestions:** Analyzes collected data, identifies overloaded hosts, evaluates potential target hosts, and recommends container migrations to optimize load distribution across the cluster.
- **🧰 Extensible and Modular:** The code is designed with a modular approach, which allows for easy extension of functionality.

## 🔍 **Modules Details**

### `config.py`
This module is responsible for loading the configuration from the `config.yaml` file, validating the structure using the `schema` library, and applying defaults and environment variable overrides. This module is used for setting up the base configuration of the whole tool.

### `functions.py`
This module handles SSH connections to Proxmox hosts using the `paramiko` library. It also includes functions for collecting host and container-level metrics via SSH and Linux system commands, also provides an `SSHClient` class to encapsulate SSH connection related logic.

### `logger.py`
This module sets up the logging system for the application, using Python's `logging` module. It provides console and file logging with configurable log levels and formats.

### `main.py`
This module is the main entry point for the application. It orchestrates the different modules, connecting to Proxmox hosts, collecting metrics, checking thresholds, and generating migration suggestions, it uses

[Cut here. The rest is in the README at the source.]
