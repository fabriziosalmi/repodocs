# jvc-rebirth

Step-by-step engineering guide and ADB toolkit to optimize 1 GB RAM JVC / Vestel Android TV (MediaTek m5621)

- Source: https://github.com/fabriziosalmi/jvc-rebirth
- Language: Java
- License: MIT
- Topics: hacking, jvc, reverse-engineered, smart-tv

Step-by-step engineering guide, reverse-engineering notes, and automated toolkit to recover performance, memory, and responsiveness on a 1 GB RAM JVC 32" Smart TV (Vestel `17MB171` chassis, MediaTek `m5621` / board `tokyo`) over network ADB without root.

## Quick Start

```bash
git clone https://github.com/fabriziosalmi/jvc-rebirth.git
cd jvc-rebirth
chmod +x scripts/debloat.sh scripts/restore-stock.sh

# Option A (Default - Recommended for general users):
# Installs general-purpose Projectivy Launcher (dynamic app grid for any region)
./scripts/debloat.sh 192.168.1.100:5555

# Option B (Optional --rebirth mode):
# Installs our custom 65.57 KB Rebirth Launcher (Italian DVB-T2 LCN + streaming preset)
./scripts/debloat.sh 192.168.1.100:5555 --rebirth
```

Replace `192.168.1.100` with your TV's LAN IP address (requires **Settings -> Device Preferences -> Developer options -> USB debugging** enabled on the TV). By default, [`scripts/debloat.sh`](https://github.com/fabriziosalmi/jvc-rebirth/blob/main/scripts/debloat.sh) installs **Projectivy Launcher** (`com.spocky.projengmenu`) so any user worldwide gets a configurable launcher out of the box; passing `--rebirth` instead installs **Rebirth Launcher** (`tv.rebirth.launcher`, see Section 6).

## 1. Hardware & Firmware Profile (Tested Target & Compatibility Disclaimer)

> **Compatibility & Scope Disclaimer**: This toolkit and guide were developed, reverse-engineered, and 100% verified on the exact JVC / Vestel `17MB171` hardware and firmware combination listed below. Compatibility with other JVC models, different Vestel mainboards, or other Android TV firmware builds is **not guaranteed**.

[Cut here. The rest is in the README at the source.]
