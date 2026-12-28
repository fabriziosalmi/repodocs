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
- `workbench/parts/editor` · 2 gaps · [#601](https://github.com/rokartur/rscode/issues/601), [#341](https://github.com/rokartur/rscode/issues/341)
- `workbench/parts/titlebar` · 2 gaps · [#282](https://github.com/rokartur/rscode/issues/282), [#564](https://github.com/rokartur/rscode/issues/564)
- `workbench/services/themes` · 2 gaps · [#367](https://github.com/rokartur/rscode/issues/367), [#336](https://github.com/rokartur/rscode/issues/336)
- `workbench/services/views` · 2 gaps · [#464](https://github.com/rokartur/rscode/issues/464), [#634](https://github.com/rokartur/rscode/issues/634)
- `extension/typescript-language-features` · 1 gap · [#422](https://github.com/rokartur/rscode/issues/422)
- `mainthread/MainThreadTextEditors` · 1 gap · [#601](https://github.com/rokartur/rscode/issues/601)
- `mainthread/MainThreadTreeViews` · 1 gap · [#241](https://github.com/rokartur/rscode/issues/241)
- `platform/dialogs` · 1 gap · [#394](https://github.com/rokartur/rscode/issues/394)
- `platform/environment` · 1 gap · [#352](https://github.com/rokartur/rscode/issues/352)
- `platform/launch` · 1 gap · [#161](https://github.com/rokartur/rscode/issues/161)
- `platform/markdown` · 1 gap · [#454](https://github.com/rokartur/rscode/issues/454)
- `platform/window` · 1 gap · [#393](https://github.com/rokartur/rscode/issues/393)
- `platform/workspaces` · 1 gap · [#368](https://github.com/rokartur/rscode/issues/368)
- `seam/bun-runtime` · 1 gap · [#226](https://github.com/rokartur/rscode/issues/226)
- `workbench/contrib/customEditor` · 1 gap · [#172](https://github.com/rokartur/rscode/issues/172)
- `workbench/contrib/markers` · 1 gap · [#451](https://github.com/rokartur/rscode/issues/451)
- `workbench/contrib/scm` · 1 gap · [#618](https://github.com/rokartur/rscode/issues/618)
- `workbench/contrib/search` · 1 gap · [#746](https://github.com/rokartur/rscode/issues/746)
- `workbench/contrib/testing` · 1 gap · [#466](https://github.com/rokartur/rscode/issues/466)
- `workbench/parts/views` · 1 gap · [#452](https://github.com/rokartur/rscode/issues/452)
- `workbench/services/contextmenu` · 1 gap · [#716](https://github.com/rokartur/rscode/issues/716)
- `workbench/services/extensions` · 1 gap · [#573](https://github.com/rokartur/rscode/issues/573)
- `workbench/services/history` · 1 gap · [#173](https://github.com/rokartur/rscode/issues/173)
- `workbench/services/storage` · 1 gap · [#240](https://github.com/rokartur/rscode/issues/240)
- `workbench/services/textfile` · 1 gap · [#719](https://github.com/rokartur/rscode/issues/719)

**Parts by area**

- Built-in extensions: languages, themes, Git, Markdown, npm · 89 verified, 1 with gaps, 6 left out
- Workbench features: debug, Git, terminal, search, settings, extensions view · 65 verified, 8 with gaps, 34 left out
- Platform services: files, configuration, keybindings, windows, updates · 61 verified, 8 with gaps, 43 left out
- Workbench services: editors, views, layout, themes, storage · 60 verified, 7 with gaps, 30 left out
- Extension API: the calls extensions make into the editor · 57 verified, 2 with gaps, 31 left out
- Editor features: find, folding, suggest, hover, multi-cursor · 57 verified, 0 with gaps, 3 left out
- Window parts: title bar, activity bar, side bar, panel, status bar · 9 verified, 3 with gaps, 2 left out
- Extension host: runs unmodified VS Code extensions · 6 verified, 1 with gaps, 0 left out
- Whole-app checks: look, memory, no telemetry, Open VSX gallery · 5 verified, 0 with gaps, 0 left out
- Text editor core: model, view, cursor · 1 verified, 1 with gaps, 2 left out
- Port-only features: settings import from VS Code · 1 verified, 0 with gaps, 0 left out
- Base library · 0 verified, 0 with gaps, 5 left out

**Milestone tasks**

- M23 Linux · 34 of 34 done
- M24 Windows · 36 of 36 done
- M21 uplift · 54 of 54 done
- M29 uplift · 72 of 72 done
- M33 uplift · 39 of 39 done

Left out on purpose: AI features, Microsoft services, telemetry, remote and tunnels, by decision ([port/notes.md](https://github.com/fabriziosalmi/metalcode/blob/main/port/notes.md)), and upstream's test infrastructure and the Electron process, IPC and DOM layers the native app replaces.

## Translation

A command in the palette and the same command in a menu count separately. Of 5592 distinct English messages, 5379 have at least one lookup. A pack entry can keep the English wording.

Language packs and counting method

The [offline inventory](https://github.com/fabriziosalmi/metalcode/blob/main/port/tools/readme-translation.ts) compares the core UI with VS Code 1.150.0. It skips extension text and parts marked removed or inapplicable. It flags 535 possible missing lookups and excludes 2171 unmatched strings pending review. Run `bun port/tools/readme-translation.ts --inventory` to see each use.

- 中文(繁體) (`zh-tw`, v1.148.0) · 7069 of 7162 sites
- 中文(简体) (`zh-cn`, v1.148.0) · 7069 of 7162 sites
- 日本語 (`ja`, v1.148.0) · 7069 of 7162 sites
- 한국어 (`ko`, v1.148.0) · 7069 of 7162 sites
- Deutsch (`de`, v1.148.0) · 7069 of 7162 sites
- français (`fr`, v1.148.0) · 7069 of 7162 sites
- español (`es`, v1.148.0) · 7069 of 7162 sites
- русский (`ru`, v1.148.0) · 7069 of 7162 sites
- italiano (`it`, v1.148.0) · 7069 of 7162 sites
- português (Brasil) (`pt-br`, v1.148.0) · 7069 of 7162 sites
- Türkçe (`tr`, v1.148.0) · 7069 of 7162 sites
- čeština (`cs`, v1.148.0) · 7069 of 7162 sites
- polski (`pl`, v1.148.0) · 7069 of 7162 sites
- norsk bokmål (`nb`, v1.0.0) · 7162 of 7162 sites
- Tiếng Việt (`vi`, v1.0.0) · 7162 of 7162 sites

## Download

[Releases](https://github.com/fabriziosalmi/metalcode/releases): `MetalCode-<version>-darwin-arm64.dmg` for Apple silicon. The app is signed ad hoc and not notarized: the first time, open it from Finder with right-click, Open. It updates itself from this repository's releases.

## Build

Rust (stable) with [cargo-gc](https://cargo-gc.leostera.dev) 0.2.0, [Bun](https://bun.sh) 1.4.5, Node.js 24 and [Zig](https://ziglang.org) 0.17 (it builds the terminal's libghostty-vt):

```sh
git clone --branch 1.151.0 --depth 1 https://github.com/microsoft/vscode upstream
(cd upstream && npx -y pnpm@12.26.0 install && npx -y pnpm@12.26.0 run compile)
cargo install cargo-gc --version 0.2.0 --locked
bun port/tools/build-exthost
(cd native && cargo gc build --release -p app)
port/tools/package-app
```

`port/tools/package-app` writes `native/target/MetalCode.app` and the update archive next to it. Before a release: `cargo gc clippy --workspace --all-targets --locked -- -D warnings` in `native`, and `port/tools/cargo-test -p app`.

How the port is tracked and checked: [CONTRIBUTING.md](https://github.com/fabriziosalmi/metalcode/blob/main/CONTRIBUTING.md). Security issues: [SECURITY.md](https://github.com/fabriziosalmi/metalcode/blob/main/SECURITY.md).

## License

[Apache-2.0](https://github.com/fabriziosalmi/metalcode/blob/main/LICENSE.txt): the port by Artur Rok, derived from VS Code by Microsoft, whose MIT notice [NOTICE.txt](https://github.com/fabriziosalmi/metalcode/blob/main/NOTICE.txt) keeps; the MetalCode changes by Fabrizio Salmi. Third-party notices: VS Code's `ThirdPartyNotices.txt` in `upstream/`, which the packaged app ships with the licenses of the packages it adds.

Not an official RSCode build. Not affiliated with Microsoft. Visual Studio Code is a trademark of Microsoft.
