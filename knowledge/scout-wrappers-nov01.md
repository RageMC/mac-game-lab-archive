# Scout wrappers and fixes (2026-11-01)

## Facts with dates
- **DXVK-MacOS fork (metalsharp)**: DXVK 3.1.1 base with Gcenx's MoltenVK fixes. Builds ARM64X DLLs for MetalSharp Wine (arm64 Wine + FEX). Pushed 2026-10-29. Source: https://github.com/metalsharp/DXVK-MacOS
- **Prototype 2 (appid 115320)**: crash 1–2 s after launch is `binkw32Hooked.dll` / `MSVCR90.dll+0xC590`; the guide calls the access violation a red herring and says the 2012 downgrade fails. Fix is a resolution-only config. Source: https://github.com/yigit353/prototype2-crossover-macos (2026-07-25)
- **GTA IV (appid 12210)**: instant crash (exitCode 9) caused by Wine's incomplete `atiadlxx.dll` stub; a one-line DLL override fixes startup. The guide claims DXVK/MoltenVK cannot run it (no transform feedback, Vulkan capped at 1.1 in MoltenVK 1.4.2). Only tested on M1 Air, macOS 26.5.2. Source: https://github.com/Calebe-Dev/gtaiv-apple-silicon (2026-07-16)
- **fsr4-native-macos crossover-v2.5 (2026-10-31)**: D3DMetal on CrossOver 26 lives in `lib64/apple_gptk/external`; the installer patches the CX-internal `D3DMetal.framework` (original kept as `D3DMetal.fsr4-original`). M5-only INT8 gains; M1–M4 not measured. Source: release page.
- **TF2 on Mac (tf2mt)**: own D3D9-to-Metal renderer plus a 120 Hz mouse fix. Source: https://github.com/HorrorPills/tf2mt (2026-10-14)

## Open questions
- Does the GTA IV DLL override still work under CrossOver 26.3 (it was tested with GameHub + wine-proton 11.0)?
- Does metalsharp's ARM64X DXVK work with FEX-backed Wine, and at what speed vs D3DMetal?
- Does the Prototype 2 resolution-only config still help under CX 26.3?

## GTA IV atiadlxx.dll override (Calebe-Dev/gtaiv-apple-silicon) — 2026-11-01
- Guide: DLL `atiadlxx`, value empty (disabled) → `"atiadlxx"=""` under `[Software\\Wine\\AppDefaults\\GTAIV.exe\\DllOverrides]` in user.reg; or winecfg → Libraries → atiadlxx → Disable. Stop the prefix before editing (Wine rewrites user.reg on exit). Do not use "builtin".
- Result: NOT TESTED. GTA IV not installed on this Mac (no GTAIV.exe via mdfind or in any CrossOver bottle; no Steam appmanifest_12210). Per task, stopped before launch.
- Source: https://github.com/Calebe-Dev/gtaiv-apple-silicon

## MetalSharp DXVK-MacOS arm64x on M1 Max, Megabonk (DX11) — decision 2026-11-01
- **Verdict: can run a DX11 game in principle; NOT tested this run.** Only the arm64x DLLs (d3d8/9/10core/11, dxgi) need MetalSharp Wine 4.0 (wine-11.20-87, native arm64 with FEX). x86_64 games load them as ARM64EC. Opt-in via `GRAPHICS_BACKEND=dxvk`; the default for D3D10/11/12 stays Mullion.
- **Same-game baseline:** Megabonk (3405340, Unity D3D11, `-force-d3d11`) in scratch bottle `~/dxmt230/scratch/mb`. Mullion and bundled DXMT (CX Preview 20261015) both stayed alive 60–75 s, no crash. Rendering and fps were never confirmed (`screencapture` fails here), so there is no measured DXVK-vs-DXMT comparison to make.
- **Why not tested:** MetalSharp Wine 4.0 is not installed (no local copy found). A test needs a ~910 MB Wine download, a separate `WINEARCH=wow64` prefix, and the DXVK arm64x tarball (`dxvk-macos-v3.1.1-macos.1-arm64x.tar.zst`, release 2026-10-29) copied into it. The Steam library was not touched and nothing was launched.
- **Known risk:** DXVK 3.1 fullscreen with DX11 titles is on the MetalSharp 5.0 focus list. Vulkan 1.3 plus extensions required. Upstream MoltenVK can render parts of games incorrectly; use the bundled MoltenVK.
- **Next step if wanted:** install MetalSharp Wine 4.0 in a separate prefix; copy the Megabonk folder (not the Steam one); run with `GRAPHICS_BACKEND=dxvk` and check on screen, since headless capture cannot show rendering.
- Sources: https://github.com/metalsharp/MetalSharp-Wine ; https://github.com/metalsharp/DXVK-MacOS ; https://github.com/metalsharp/DXVK-MacOS/releases/tag/v3.1.1-macos.1 ; local: knowledge/metalsharp-wine-4-gptk4b3-oct2026.md, ~/src/GAME-COMPAT.md (Megabonk rows)
