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
  Restart and Stop. Restart starts it again on the port it had; the list the next launch reads keeps it all along.
- **The header** says how many other devices of the network share a service; the number of peer addresses that
  answered in the last 2 minutes is in its tooltip. With an ipvp older than 0.10.0 it shows the peer count.
- **In this network**: the services the daemon knows (`GET /services`, ipvp 0.10.0 and later), one group per
  device (the key that publishes them), this Mac first, each with Open and Copy name. A name from the network
  reaches the page only if the Open form takes it unchanged. An older ipvp gets a line that says the list needs
  0.10.0.
- **Open a service**: opens `<name>.<zone_id>` in a window of the app that goes through the ipvp proxy
  (`127.0.0.1:7380`). No resolver, no system proxy and no admin prompt are needed. Each service window keeps its
  browsing data apart from the app and from other services, cannot call the app's commands (Tauri refuses them
  to remote pages), and follows no link or redirect out of its own `http://<name>.ipvp/`.
  Before the window opens, the app asks the proxy for a tunnel to the name and sends nothing through it. A tunnel
  the device drops at once means nothing answers behind the name, and the app says so instead of showing the
  proxy's `502`; so it does for a name nobody publishes, a device that does not answer and a device of another
  network. The check takes 104-110 ms when the service answers.
- **Add a device**: shows the pairing link of this Mac's network as a QR code, or joins the network of a link
  pasted from another device (`ipvp pair`).
- **Start at login**: off until the box is ticked. Ticked, it writes the LaunchAgent
  `~/Library/LaunchAgents/io.github.fabriziosalmi.ipvp-desktop.plist`, which starts the app with `--autostart`:
  the app then opens in the menu bar only, with its window hidden. Unticked, the file is removed.
- **Menu bar**: a black-on-transparent template icon, which macOS draws in the menu bar's own color.

[Cut here. The rest is in the README at the source.]
