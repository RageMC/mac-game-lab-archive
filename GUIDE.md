# Running these Windows games on an Apple Silicon Mac: the short guide

This is the practical result of the lab, without the lab. You don't need any AI tools to use it.
Tested on an M1 Max (64 GB) with macOS 26/27, CrossOver Preview 27 and NotProton. Faster Macs will do better.

## 1. What you need

- **[CrossOver](https://www.codeweavers.com/crossover)** (Preview builds had the newest D3DMetal/DXMT), with Windows Steam installed in a bottle; or
- **[NotProton](https://github.com/NotProtonNot/NotProton)**: lets the Mac Steam client run Windows games through CrossOver's Wine, like Proton on Linux.
- Rosetta 2 (`softwareupdate --install-rosetta`).
- Optional, for upscaling: [fsr4-native-macos](https://github.com/UzenUPoZiTiV4ik/fsr4-native-macos) (AMD FSR 4 on Metal; replaces DLSS/MetalFX). It compiles shaders with Apple's `metal` compiler, so keep Xcode installed.

## 2. Pick a graphics backend per game

Set it in Steam → game → Properties → Launch Options, e.g. `CX_GRAPHICS_BACKEND=dxmt %command%`.

| Backend | Use for |
|---|---|
| `d3dmetal` | Apple's D3D11/D3D12 translation. Best first try for DX12 games. Not available on NotProton's FEX (ARM64) runner. |
| `dxmt` | [DXMT](https://github.com/3Shain/dxmt) D3D11 → Metal. Best for DX11 games; works on the FEX runner. Add `DXMT_ENABLE_NVEXT=1` for DLSS (→ FSR4). |
| `dxvk` | D3D9–11 via Vulkan/MoltenVK. Fallback when the others fail. |
| (Vulkan games) | Run on MoltenVK directly. The patched MoltenVK below helps a lot. |

## 3. Games that run, and how

| Game | Launch option | Result on M1 Max |
|---|---|---|
| Baldur's Gate 3 | `CX_GRAPHICS_BACKEND=dxmt /path/to/bg3-direct-dx11.sh %command%` | Runs, ~38 fps. The Larian launcher crashes under Wine (.NET culture error, then an SEH "invalid frame"). [`scripts/bg3-direct-dx11.sh`](scripts/bg3-direct-dx11.sh) makes Steam start `bin/bg3_dx11.exe` instead. Accept the in-game EULA and Explicit Content screens once. |
| Enshrouded | none (NotProton) | Runs, 28–32 fps with the patched MoltenVK. Turn HDR off (it breaks the settings menu). The Display tab crashes when the monitor reports too many modes; a 1920×1080 Wine virtual desktop fixes it. Ultra Dynamic GI needs the 3D-texture clamp in the patched MoltenVK. |
| Kingdom Come: Deliverance II | `CX_GRAPHICS_BACKEND=d3dmetal %command%` | Runs |
| Dota Underlords | `CX_GRAPHICS_BACKEND=dxmt %command%` | Runs, ~116 fps |
| Satisfactory | `CX_GRAPHICS_BACKEND=d3dmetal %command%` | Runs, ~74 fps |
| Car Mechanic Simulator 2021 | `CX_GRAPHICS_BACKEND=dxmt %command%` | Runs, ~60 fps |
| Warhammer Underworlds: Shadespire | `CX_GRAPHICS_BACKEND=dxmt %command%` | Runs, ~58 fps |
| The Witcher 3 (Remastered) | `CX_GRAPHICS_BACKEND=d3dmetal HIDE_WINE_EXPORTS=1 %command% --launcher-skip` | Runs, ~56 fps |
| Crime Scene Cleaner | `WINEMSYNC=1 CX_GRAPHICS_BACKEND=dxmt %command%` | Runs, ~51 fps |
| Dragon's Dogma 2 | `CX_GRAPHICS_BACKEND=dxmt %command%` | Runs ([benchmark](knowledge/2026-11-11-benchmark-dd2.md)) |
| God of War Ragnarök | `SteamDeck=1 CX_GRAPHICS_BACKEND=d3dmetal %command%` | Not finished. `SteamDeck=1` avoids "PlayStation PC SDK runtime is missing" (from [umu-protonfixes](https://github.com/Open-Wine-Components/umu-protonfixes)). May need a PSN sign-in. |

Every other game tried, with what failed and why, is in [RESULTS.md](RESULTS.md) and `games/<steam id>/APPROACHES.md`.
Games with kernel anti-cheat (Destiny 2, Marvel Rivals, …) don't run; see [knowledge/anticheat-matrix.md](knowledge/anticheat-matrix.md).

## 4. The patched MoltenVK (big win for Vulkan and DXVK games)

The branch [`RageMC/MoltenVK:enshrouded-fixes`](https://github.com/RageMC/MoltenVK/tree/enshrouded-fixes) is nivogli's performance work plus fixes from the lab. Upstream PRs: KhronosGroup/MoltenVK#2924, KhronosGroup/SPIRV-Cross#2768.

- Caps on indirect-count draws, so fewer empty draws get submitted. A fixed-cap test in Enshrouded cut GPU time per command buffer from 22 to 18 ms. The shipped version adapts the cap per draw site and hasn't been measured in-game.
- Clamps 3D image sizes to Metal's 2048 limit, which fixes crashes at Ultra settings.
- Tessellation fixes: scratch-buffer sizing, indirect vertex budgets, and instance-relative `gl_PrimitiveID` (that one needs the SPIRV-Cross PR).

Build it (needs Xcode):

```bash
git clone -b enshrouded-fixes https://github.com/RageMC/MoltenVK.git && cd MoltenVK
./fetchDependencies --macos && make macos
```

Then install it into every CrossOver copy and NotProton runner with [`scripts/mvk-perf-install.sh`](scripts/mvk-perf-install.sh).
Copy the built `libMoltenVK.dylib` to `~/Library/Application Support/mvk-perf/` first.
The script keeps the originals; `--restore` puts them back. Run it again after every CrossOver or NotProton update, or from a LaunchAgent at login.
It also wires FSR4 into DXMT and D3DMetal if `~/fsr4-mac` exists.

## 5. Small fixes that matter

| Problem | Fix |
|---|---|
| Controller shows up twice (double input) | `launchctl setenv SDL_JOYSTICK_MFI 0`, then restart the game (make it a LaunchAgent to keep it) |
| FSR4 doesn't kick in | Set the variables in [`scripts/game-env.sh`](scripts/game-env.sh) at login; for DXMT games also add `DXMT_ENABLE_NVEXT=1` |
| Stuck at exactly 30 fps | Vsync halving: the GPU is just over 16.7 ms per frame. Drop one setting a step |
| Game launches, then a black window | Try the other D3D backend (`dxmt` ↔ `d3dmetal`), then `dxvk` |
| Launcher (EA/Ubisoft/Larian/…) crashes | Look for a `--launcher-skip` style flag, or point Steam at the game exe as `bg3-direct-dx11.sh` does |
| Slower or crashing after a CrossOver update | The update replaced MoltenVK; run `mvk-perf-install.sh` again |

## 6. Where to dig deeper

- [`knowledge/`](knowledge/): research notes per game and per tool (DXMT, D3DMetal, FEX, anti-cheat, launchers).
- [`games/`](games/): every attempt for every game, with logs summarised.
- [CREDITS.md](CREDITS.md): the projects this builds on (CrossOver, NotProton, DXMT, MoltenVK, nivogli's MoltenVK work, FSR4 for macOS, and many more).
