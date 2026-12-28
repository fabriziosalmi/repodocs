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

[Cut here. The rest is in the README at the source.]
