# metalcode

- Source: https://github.com/fabriziosalmi/metalcode
- Language: Rust
- License: Apache-2.0

  A macOS build of RSCode: Visual Studio Code 1.151.0 rebuilt in Rust

[**Download**](https://github.com/fabriziosalmi/metalcode/releases/latest)
 ·
Memory
 ·
Coverage
 ·
Build

MetalCode is a fork of [RSCode](https://github.com/rokartur/rscode) by Artur Rok, which rebuilds VS Code 1.151.0 as a native app in Rust on [GPUI](https://www.gpui.rs). The workbench, editor and services are Rust; extensions run unchanged in VS Code's own extension host, on Bun. Extensions come from Open VSX.

MetalCode follows RSCode's main branch and targets macOS on Apple silicon only. What it changes:

- Its own app: the name MetalCode, its icon, the bundle identifier `com.fabriziosalmi.metalcode`, the data folder `~/.metalcode`, and updates from this repository's releases instead of RSCode's.
- A file watch whose FSEvents stream fails to start returns an error instead of crashing the app: notify 9.0.0 freed the stream's context twice. The fixed copy is in [native/vendor/notify](https://github.com/fabriziosalmi/metalcode/blob/main/native/vendor/notify).
- A crashed extension host starts again on its own; after the third crash within 5 minutes the window asks first, as VS Code does.
- macOS tuning for several windows open at once, measured below. Cold Freeze, which stops the extension host of a window that stays unfocused or covered, is off by default: `RSCODE_COLD_FREEZE_SECS=<seconds>` turns it on.

The decisions behind each change, and what was measured, are in [port/notes.md](https://github.com/fabriziosalmi/metalcode/blob/main/port/notes.md).

## Memory

Six windows, each on a different real repository, in one MetalCode process, on a Mac mini M4 with 16 GB: `SESSIONS=6 port/tools/bench-sessions`, medians of 5 runs, against RSCode's main branch at `abd1bf2`.

[Cut here. The rest is in the README at the source.]
