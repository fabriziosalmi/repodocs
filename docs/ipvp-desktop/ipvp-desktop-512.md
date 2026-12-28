# ipvp-desktop

macOS menu-bar client for ipvp

- Source: https://github.com/fabriziosalmi/ipvp-desktop
- Language: Rust
- License: MIT

A macOS menu-bar app for [ipvp](https://github.com/fabriziosalmi/ipvp). It runs the ipvp binary it ships with; the
daemon stays the same headless `ipvp up` that runs without the app.

Status: development, version 0.2.2, with ipvp 0.11.0. `scripts/release-macos.sh` builds a DMG signed with a
Developer ID and notarized by Apple; each release's DMG is on the GitHub Releases page.

## What it does

- **First launch**: creates a private identity (`ipvp init --private`) and starts `ipvp up --mcast`. If an
  `ipvp up` already answers on `127.0.0.1:7358`, the app uses it and starts nothing. The zone_id and net_id it shows
  are the ones the bundled ipvp reports (`ipvp id --json`, 3.7 ms median over 20 calls); the app derives neither.
- **Share a service**: a name and a port of this Mac; the app runs `ipvp expose --service <name> --to
  127.0.0.1:<port>`. Only devices in the same private network reach it. When nothing answers on the port at
  share time, or when Open later finds nothing behind it, the list says so next to the name until the port
  answers again; only such a port is looked at on each poll, so a live service is not connected to.
- **Shared services come back**: what is shared when the app quits is shared again at the next launch, under the
  same name. The list is `~/.ipvp/desktop-shares.json` (0600), written for one zone_id: Stop takes a service off
  it, joining another network empties it, and a list written for another identity is not shared. A service that
  cannot start again is taken off the list and named once in the window.
- **A share that stops on its own**: when its `ipvp expose` ends, the share stays in the list, marked stopped
  with the reason (the exit code or the signal, and ipvp's last error line when it exited with an error), next to
  Restart and Stop.

[Cut here. The rest is in the README at the source.]
