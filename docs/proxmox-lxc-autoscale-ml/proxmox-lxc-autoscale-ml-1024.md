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

With `scaling.dry_run: true`, the action line reads instead:

```
2026-08-18 13:07:56,600 [INFO] [dry_run] Would scale container 104: CPU - Scale Up (-> 4), RAM - No Scaling (-> None) | Confidence: 87.41%
```

## Table of Contents

- Overview
- Key Features
- System Requirements
- Installation
- Components Overview
- Usage and Control
- Monitoring and Alerts
- Documentation
- Uninstallation
- Contributing
- License

## Overview

A monitor writes container metrics to a JSON file, a model reads that file and
decides whether anything should change, and an API carries the decision out by
running `pct`. Each runs as its own systemd service.

### What it does

- **Learns per container.** An IsolationForest is trained on each container's
  own history, so "unusual" is relative to that container rather than a fixed
  rule.
- **Moves in steps, within limits.** Scaling adds or removes one configured
  step at a time, between a floor and a ceiling you set.
- **Fetches configurations concurrently**, with a bounded concurrency limit, so
  a cycle does not grow linearly with the number of containers.
- **Backs off from a failing API.** After repeated failures a circuit breaker
  stops calling it for that container until a timeout expires.
- **Can rehearse.** `dry_run: true` logs the decision it would have taken and
  calls nothing.
- **Exports Prometheus metrics** at `/metrics` — request, scaling and container
  allocation series.
- **Optional API authentication**: API keys, per-IP rate limiting and input
  validation on every endpoint. Authentication is off by default.

### What it does not do

- It does not resize disks automatically; `/scale/storage/increase` exists but
  nothing calls it on its own.
- It does not migrate containers between nodes.
- Per-container I/O statistics come from `/proc/diskstats`, which is not
  namespaced, so they reflect the host's disks rather than the container's.

## System Requirements

- **Proxmox host**: VE 8 (Debian 12). Developed and tested there.
- **Operating system**: Debian-based Linux
- **Python**: 3.11 to 3.13

[Cut here. The rest is in the README at the source.]
