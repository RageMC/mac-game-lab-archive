
## Lab fps rows
| AppID | Game | Run | Stage | fps avg | fps min | frame ms p99 | Tool | Notes |
|---|---|---|---|---|---|---|---|---|
| 1022310 | Warhammer Underworlds - Shadespire (Classic) | 2026-11-03 17:16:51, 300 s | gameplay | 50.4 | 0.4 | 51.8 | notproton-fex-41073, dxmt v0.80 | Latest lab run. An earlier run (lab/state.json) reported 55.5 avg. No EULA gate per lab/1022310/APPROACHES.md. Launches; not parked. |
| 292030 | The Witcher 3: Wild Hunt — Remastered | 2026-11-05 11:08:29, 900 s | intro/account screen (not gameplay yet) | 56.1 | 0.4 | 33.7 | notproton-fex-rosetta-41073, D3DMetal 4.0b3 (DX12) | Needs `%command% --launcher-skip`; Rosetta lane D3DMetal fixed by lib/x86_64 dylib symlinks (see lab/292030/APPROACHES.md). |

## GTA IV (AppID 12210)
- Status: not owned/not installed on this Mac (2026-11-01). atiadlxx override from Calebe-Dev/gtaiv-apple-silicon (value empty, AppDefaults\GTAIV.exe) untested. See knowledge/scout-wrappers-nov01.md.

## Imported compat data (2026-11-03)
- Sources, rules and the lab hook: [knowledge/compat-sources.md](knowledge/compat-sources.md). Machine-readable: `lab/compat-db.json` (794 appids; `game-lab.py compat APPID` shows the plan).

## Mewgenics (AppID 686060)
- Status: not owned on this Mac (2026-11-16): 686060 absent from Steam userdata/*/localconfig.vdf, appcache/packageinfo.vdf and lab/*.json. Not installed. Cannot test; buying is outside lab limits.
- Known: OpenGL game (not D3D), so DXVK/D3DMetal/DXMT switches don't matter. Whisky issue 314 ("Could not create GL context") was closed 2026-11-16 as fixed by Whisky 3.10.0 / WhiskyWine 4.8.3 (core-profile GL up to 4.1 without CX_FWD_COMPAT_GL_CTX). Caveat: possible further M1 Max issue on CrossOver 26; fails if the game needs GL >4.1. If the user owns it later: WINEDEBUG=+wgl,+opengl on NotProton and CX Preview, no CX_FWD_COMPAT_GL_CTX. (src: https://github.com/frankea/Whisky/issues/314, https://store.steampowered.com/api/storesearch/?term=mewgenics)

## Engine -> renderer rules (Decanter, 2026-11-17)
- Source rules, details and caveats: [knowledge/swingby-patches-decanter-rules-nov17.md](knowledge/swingby-patches-decanter-rules-nov17.md). Measured by Decanter on M2/macOS 26, not yet on our lanes.
| Engine / trait | Renderer rule | Notes |
|---|---|---|
| Unity 6 (6000.x) | DXMT only | D3DMetal lacks ID3D11Fence/Multithread/D3D11On12; DXVK+MoltenVK and WineD3D cannot create a device; needs Wine with dylib winemac exporting macdrv_functions. Unity 2022 and older: any backend. |
| Unity/Unreal/Godot 64-bit | D3DMetal | D3D12 real only if D3D12/D3D12Core.dll ships beside exe |
| Plays video (FMV) | WineD3D, not D3DMetal | D3DMetal has no ID3D11Multithread (E_NOINTERFACE) |
| 32-bit | mainline Wine 11 + DXVK 1.10.3 | GPTK Wine is 2022-era; no video on GPTK 32-bit |
| Ren'Py / RPG Maker NW.js | WineD3D | 2D; avoids Vulkan surface bugs |
| Default | DXVK 1.10.3 | DXVK 2.x/3.x need Vulkan 1.3 features MoltenVK lacks |
| EAC / BattlEye | not runnable | kernel driver |
(src: https://github.com/ricardothesillyllama/Decanter Sources/DecanterKit/Detection.swift, docs/TROUBLESHOOTING.md)
