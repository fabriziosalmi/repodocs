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

> **Compatibility & Scope Disclaimer**: This toolkit and guide were developed, reverse-engineered, and 100% verified on the exact JVC / Vestel `17MB171` hardware and firmware combination listed below. Compatibility with other JVC models, different Vestel mainboards, or other Android TV firmware builds is **not guaranteed**. Before running [`scripts/debloat.sh`](https://github.com/fabriziosalmi/jvc-rebirth/blob/main/scripts/debloat.sh) on a different TV, verify your board and firmware via `adb shell getprop ro.board.platform` and `adb shell getprop ro.build.fingerprint`.

| Component | Tested Specification |
| :--- | :--- |
| **Brand / Retail Series** | **JVC 32" HD Ready Android TV** (`LT-32VAH3000` / `LT-32VAH3200` / `LT-32VAH3300` series, EDID profile `MB171VGA__JVC32_169WXGA`) |
| **OEM / Mainboard Chassis** | **Vestel `17MB171`** (`ro.product.vendor.manufacturer=Vestel`, `ro.com.google.clientidbase=android-vestel-tv`) |
| **Board / Device / Product** | `Ata` / `tokyo` (`m7332_eu`, `ro.product.board=Ata`, `ro.product.device=tokyo`) |
| **Panel** | 32" (31.5" active) WXGA 16:9 (`VES315WNGS-2D-N52` / `VESWNGBN52T`, `1280x720` @ `60 Hz` UI framebuffer, `46.0 dpi`) |
| **SoC Platform** | MediaTek / MStar `m5621` (`ro.board.platform=m5621`, 4x ARM Cortex-A53 32-bit `armeabi-v7a` @ up to 1.1 GHz) |
| **GPU** | ARM Mali-470 MP (OpenGL ES 2.0) |
| **OS / Firmware Build** | Android TV 11 (`RTOC.250820.001`, incremental `13968254`, SDK 30, security patch `2025-06-01`, `ro.config.low_ram=true`) |
| **Build Fingerprint** | `My/Ata/tokyo:11/RTOC.250820.001/13968254:user/release-keys` |
| **Memory** | `929,508 KB` (~907 MB) usable RAM + `511,996 KB` (~500 MB) ZRAM swap (`lz4`) |
| **Storage** | `4.2 GB` `/data` eMMC partition |

## 2. Measured Before vs. After Results

Every optimization in this repository was validated on the target hardware across cold reboots (`sys.boot_completed=1`) and active DVB-T2 Live TV playback.

**View Full Raw Telemetry Table (KB / % Delta)**

[Cut here. The rest is in the README at the source.]
