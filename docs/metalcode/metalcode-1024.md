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

| | RSCode | MetalCode | MetalCode with Cold Freeze |
|---|---:|---:|---:|
| Footprint of the six windows | 691 MiB | 669 MiB | 380 MiB |
| Added by each window after the first | 108 MiB | 102 MiB | 30 MiB |
| Processes | 7 | 7 | 3 |
| Idle CPU | 2.33% | 2.26% | 0.65% |

The Cold Freeze column needs every window but one to be unfocused or covered long enough to freeze. The time a frozen window takes to come back has not been measured yet.

## Coverage

The [ledger](https://github.com/fabriziosalmi/metalcode/blob/main/port/ledger.md) tracks 442 parts and 235 milestone tasks. A part matches VS Code 1:1 when upstream tests or a named check against VS Code pass. The count excludes 156 parts left out by design.

31 parts with open gaps · Area and milestone details

Each part counts once, even when several issues describe its gaps.

- `workbench/contrib/webview` · 7 gaps · [#595](https://github.com/rokartur/rscode/issues/595), [#444](https://github.com/rokartur/rscode/issues/444), [#414](https://github.com/rokartur/rscode/issues/414), [#402](https://github.com/rokartur/rscode/issues/402), [#366](https://github.com/rokartur/rscode/issues/366), [#14](https://github.com/rokartur/rscode/issues/14)
- `editor/browser` · 5 gaps · [#526](https://github.com/rokartur/rscode/issues/526), [#477](https://github.com/rokartur/rscode/issues/477), [#455](https://github.com/rokartur/rscode/issues/455), [#421](https://github.com/rokartur/rscode/issues/421), [#420](https://github.com/rokartur/rscode/issues/420)
- `workbench/contrib/terminal` · 3 gaps · [#748](https://github.com/rokartur/rscode/issues/748), [#417](https://github.com/rokartur/rscode/issues/417), [#99](https://github.com/rokartur/rscode/issues/99)
- `platform/files` · 2 gaps · [#631](https://github.com/rokartur/rscode/issues/631), [#301](https://github.com/rokartur/rscode/issues/301)
- `platform/globalKeybindings` · 2 gaps
- `workbench/contrib/codeEditor` · 2 gaps · [#370](https://github.com/rokartur/rscode/issues/370), [#326](https://github.com/rokartur/rscode/issues/326)
- `workbench/parts/editor` · 2 gaps · [#601](https://github.com/rokartur/rscode/issues/601)

[Cut here. The rest is in the README at the source.]
