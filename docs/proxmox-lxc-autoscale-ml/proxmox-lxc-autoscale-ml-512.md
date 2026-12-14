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

**Example output** (a scaling cycle, from the actual log format strings):

```
2026-08-18 13:07:56,393 [INFO] Data loaded successfully from /var/log/lxc_metrics.json.
2026-08-18 13:07:56,399 [INFO] Data preprocessed successfully.
2026-08-18 13:07:56,416 [INFO] Feature engineering, spike detection, and trend detection completed.
2026-08-18 13:07:56,549 [INFO] IsolationForest model training completed.
2026-08-18 13:07:56,549 [INFO] Processing containers for scaling decisions...
2026-08-18 13:07:56,551 [INFO] Batch fetching configs for 12 containers...
2026-08-18 13:07:56,974 [INFO] Batch fetch completed in 0.42s: 12/12 successful (28.6 containers/sec)
2026-08-18 13:07:56,600 [INFO] Applying scaling actions for container 104: CPU - Scale Up, RAM - No Scaling | Confidence: 87.41%
2026-08-18 13:07:57,257 [INFO] Successfully scaled CPU for LXC ID 104 to 4 CPU units.
2026-08-18 13:07:57,300 [INFO] No scaling needed for container 105. | Confidence: 12.80%
2026-08-18 13:07:57,916 [INFO] Sleeping for 600 seconds before the next run.
```

[Cut here. The rest is in the README at the source.]
