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

| Metric | Stock (Before) | Tuned (After) | Measured Delta |
| :--- | ---: | ---: | :--- |
| **`MemAvailable`** (`/proc/meminfo`, Cold Boot) | `229,248 KB` (`24.7%`) | **`375,656 KB` (`40.4%`)** | **`+146,408 KB` (`+63.9%`)** |
| **`MemAvailable`** (`/proc/meminfo`, Live TV Active) | `~185,000 KB` | **`371,504 KB` (`40.0%`)** | **`+186,500 KB` (`+100.8%`)** |
| **`Used RAM`** (`dumpsys meminfo`) | `829,082 KB` | **`651,700 KB` to `673,015 KB`** | **`-156,067 KB` to `-177,382 KB` (`-21.4%`)** |
| **`Free RAM`** (`/proc/meminfo`) | `31,140 KB` | **`82,880 KB` to `97,832 KB`** | **`+166.2%` to `+214.2%`** |
| **`Swap Used`** (`/proc/meminfo`) | `393,536 KB` (`76.9%`) | **`74,720 KB` (`14.6%`)** | **`-318,816 KB` (`-81.0%`)** |
| **ZRAM Physical RAM Compressed** | `103,716 KB` | **`22,960 KB`** | **`-80,756 KB` (`-77.9%`)** |
| **CPU Idle** (out of `400%` across 4 cores) | `75%` (`81.2%` busy) | **`364%` (`394.5%` net = `98.6%` free)** | **Eliminated background CPU saturation** |
| **eMMC I/O Wait (`%iow`)** | `33%` (`kswapd0` `27.7%`) | **`0%` (`kswapd0` `0.0%`)** | **Eliminated ZRAM/eMMC swap thrashing** |
| **Home Launcher RAM (`PSS`)** | `148,389 KB` (Google TV) | **`30,739 KB` (Projectivy)** | **`-117,650 KB` (`-79.3%`)** |
| **Google Play Store (`com.android.vending`)** | `53,142 KB` PSS (`114.6 MB` RSS) | **`0 KB` (Disabled)** | **`-53,142 KB` PSS freed** |
| **Live TV HbbTV (`hbbtv_content_shell`)** | `163,284 KB` (`90%` CPU) | **`0%` CPU (HbbTV Off)** | **Eliminated DVB-T2 Chromium renderer** |
| **`BacklightService` + `mtktvapi` + `dtv_svc` CPU** | `16.8%` + `28.8%` + `12.0%` (`57.6%`) | **`0.0%` to `3.7%` (`NI 19`)** | **`-93.6%` CPU via DEX-reversed `key_picture_mode_*=0`** |
| **Live TV Stack Compilation (`dexopt`)** | `quicken` (interpreted) | **`speed` (100% ARMv7 AOT)** | **Eliminated JIT stalls on channel/input switch** |

## 3. Root-Cause Analysis (Why the Stock TV Was Unusable)

1. **Swap Death Spiral on 907 MB RAM**: The stock Google TV Launcher (`com.google.android.tvlauncher` + `tvrecommendations`, `148.4 MB PSS`), Google Assistant (`katniss`), and Google Play Store (`com.android.vending`, `53.1 MB PSS`) consumed over 350 MB of RAM at idle. With `max_cached_processes=32`, Android kept dozens of dead processes in memory, pushing ZRAM swap to `76.9%` (`393 MB`) and pinning `kswapd0` at `27.7%` CPU (`33%` I/O wait).
2. **HbbTV Chromium Spawning on Every Channel Change**: Tuning to any Italian DVB-T2 channel (Rai, Mediaset, La7) launched an embedded Chromium process (`hbbtv_content_shell --type=renderer`, `163 MB RSS`, `90% CPU`) to render interactive teletext/privacy banners, starving the DVB-T2 hardware decoder.
3. **Hidden 50 Hz JNI/Binder Polling Bug in `BacklightService.apk` (`com.vestel.tv.backlight`)**:
   - Disassembling `BacklightService.apk` (`ComaPictureSettings.getCurrentBacklightMode` at `0x10f384` and `BacklightRunnable.run` at `0xeddbc`) revealed a major OEM bug:
   - `getCurrentBacklightMode()` ignores `picture_auto_backlight` and instead queries `Settings.Global` for per-preset keys (`key_picture_mode_standard`, `key_picture_mode_energy_saving`, `key_picture_mode_game`, `key_picture_mode_movie`, `key_picture_mode_sport`, `key_picture_mode_vivid`, `key_picture_mode_user`, and `key_picture_mode_others_auto_backlight`) with a **hardcoded default of `3` (`BACKLIGHT_MODE_ECO`)** whenever the keys are unset (`null`).
   - Because those keys are unset out of the box, `BacklightRunnable` boosted its thread priority to **`NI -10` (`THREAD_PRIORITY_FOREGROUND`)** and executed a **`20 ms` (`50 Hz`) busy loop** calling `getAPL()` and `getLumaHistogram()` over HwBinder to `vendor.mediatek.tv.mtktvapi@1.0-service` and `dtv_svc`.
   - This single hidden loop burned **`57.6%` CPU continuously** (`16.8%` in `com.vestel.tv.backlight` + `28.8%` in `mtktvapi@1.0-service` + `12.0%` in `dtv_svc`) and flooded `logd` (`10.8%` CPU).
4. **Hardcoded `3000 ms` Digit Channel Switch Delay in `LiveTV.apk`**:
   - Disassembling `LiveTV.apk` (`com.mediatek.wwtv.tvcenter.nav.view.DigitTurnCHView.keyHandler` at `0x1bd588`) showed a hardcoded `3000 ms` delay (`const-wide/16 v0, 3000` -> `sendEmptyMessageDelayed(MSG_INPUT_DIGIT_NUM, 3000)`) waiting for 4-digit channel numbers.
   - Pressing **`OK` (`DPAD_CENTER`, keycode `23`)** immediately after typing the channel digits triggers `removeMessages(1)` and tunes in **`0 ms`**.
5. **Hardware Scaler Temporal Frame Buffers (`DNR` / `MPEG NR` / `MJC`)**:
   - Temporal Digital Noise Reduction (`DNR`), `MPEG NR`, and Motion Judder Cancellation (`MJC` frame interpolation) force the `m5621` video scaler (`[irq/42-scaler]`) to buffer 2 to 4 decoded frames in shared DRAM before display output, adding `40 to 100 ms` of video latency and memory bus contention during `1080i50` deinterlacing.

## 4. Step-by-Step Guide

### Step 1: Enable Network ADB on the TV
1. On the TV, open **Settings -> Device Preferences -> About** and click **Build** 7 times to unlock Developer Options.
2. Go to **Settings -> Device Preferences -> Developer options** and enable **USB debugging** (which also enables TCP/IP ADB on port `5555`).
3. Connect from your computer (replace `192.168.1.100` with your TV's LAN IP address):

   ```bash
   adb connect 192.168.1.100:5555
   ```

### Step 2: Run the Automated Optimization Script
Run [`scripts/debloat.sh`](https://github.com/fabriziosalmi/jvc-rebirth/blob/main/scripts/debloat.sh), passing your TV's IP address (add `--rebirth` if you want the custom 65.57 KB Italian DVB-T2 launcher instead of the default Projectivy Launcher):

```bash
# Default (Projectivy Launcher):
./scripts/debloat.sh 192.168.1.100:5555

# Optional (Rebirth Launcher 65.57 KB custom Italian preset):
./scripts/debloat.sh 192.168.1.100:5555 --rebirth
```

What [`scripts/debloat.sh`](https://github.com/fabriziosalmi/jvc-rebirth/blob/main/scripts/debloat.sh) performs automatically in 6 stages:
1. **Launcher & App Sideloading (No Google Account Needed)**:
   - **Default mode**: Installs **Projectivy Launcher** (`com.spocky.projengmenu`, general-purpose configurable TV launcher) and sets it as the default `HOME` activity.
   - **Optional `--rebirth` mode**: Installs **Rebirth Launcher 1.0.1** (`tv.rebirth.launcher`, `36.49 KB` zero-allocation native launcher pre-configured with Italian DVB-T2 channels and streaming apps), disables `com.spocky.projengmenu` if present, and sets `tv.rebirth.launcher/.MainActivity` as the default `HOME` activity.
   - **RaiPlay** (`it.rainet.androidtv`) and **DAZN** (`com.dazn`) are not distributed here: the script installs them from split APKs you exported yourself into the git-ignored `apks/raiplay/` and `apks/dazn/`, and otherwise only warns if they are missing. Install them from the official store on the TV before running it, because stage 2 disables the Play Store (`restore-stock.sh` re-enables it).
2. **Boot-Safe System Debloat (29 Packages Disabled/Removed)**:
   - Disables 26 memory-hogging packages for `user 0`, including the stock Google TV Launcher (`tvlauncher`, `tvrecommendations`, `partnercustomizer`), Google Assistant (`katniss`), Google Play Store (`com.android.vending`), Wi-Fi Remote (`com.google.android.tv.remote.service`), `settings.intelligence`, `vestel.tv.eib`, `disclaimercustomization`, `vestelreporter`, `cltv.fast`, `freeviewplay`, and Calendar/Contacts sync adapters.
   - Uninstalls `com.spotify.tv.android`, `com.netflix.ninja`, and `com.google.android.marvin.talkback`.
3. **Background Process & WakeLock Lockdown (`appops` + Standby Buckets)**:
   - Sets `RUN_IN_BACKGROUND ignore`, `RUN_ANY_IN_BACKGROUND ignore`, `START_FOREGROUND ignore`, and `standby-bucket rare` on all heavy streaming apps (`com.google.android.youtube.tv`, `disneyplus`, `amazonvideo`, `dazn`, `raiplay`), `com.google.android.tts`, `com.google.android.tv.remote.service`, and `com.android.vending` (plus `WAKE_LOCK ignore`) so they release 100% of their RAM as soon as you exit them.
4. **System Defaults, Kernel VM, GPU, Backlight 50 Hz Fix & Video Pipeline Tuning**:
   - Overrides default Android TV, ActivityManager, WebView, Input, Backlight, and Hardware Scaler parameters (see full table below).
5. **100% Native ARMv7 AOT Compilation (`cmd package compile -m speed`)**:
   - By default, stock firmware leaves Android System WebView in `verify` mode (0% compiled!) and the Live TV stack, TV Settings, and YouTube in `quicken` or `speed-profile` mode, causing Dalvik/ART JIT compilation stalls during channel switches, login screens, and OSD rendering.
   - Compiles all 16 critical system, WebView, and streaming packages to 100% native ARMv7 `.odex` machine code (`-m speed`):
     - **Live TV & Tuner Stack**: `com.mediatek.wwtv.tvcenter`, `com.mediatek.tvinput`, `com.mediatek.tv.service`, `com.android.providers.tv`
     - **Core System, WebView & Settings**: `com.google.android.webview`, `com.android.tv.settings`, `com.android.systemui`
     - **Vestel Hardware & Remote Services**: `com.vestel.tv.keycontroller`, `com.vestel.tv.service`, `com.vestel.tv.backlight`
     - **Launcher & Streaming Apps**: `com.spocky.projengmenu`, `com.google.android.youtube.tv`, `it.rainet.androidtv`, `com.dazn`, `com.disney.disneyplus`, `com.amazon.amazonvideo.livingroom`
   - Note: `com.google.android.gms` (`PrebuiltGmsCorePano.apk`) is intentionally kept on `quicken` / `speed-profile` because full `-m speed` compilation on `GmsCore` spawns `dex2oat32 -Xmx512m --swap-fd` on eMMC and generates a >150 MB `.odex` file that pollutes the page cache on a 907 MB RAM board.
6. **Storage Maintenance (`trim-caches` + `fstrim`)**:
   - Trims package caches (`pm trim-caches 999999999999`) and runs `sm fstrim` on `/data` and `/cache` eMMC partitions.

**View All Modified System Defaults & Kernel/TV Parameters**

[Cut here. The rest is in the README at the source.]
