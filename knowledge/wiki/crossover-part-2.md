---
type: tool
title: CrossOver / CrossOver Preview: Part (2)
aliases: ["crossover-part-2"]
tools: ["crossover", "d3dmetal", "dxmt", "kosmickrisp", "moltenvk", "notproton", "rosetta"]
games: []
status: partial
updated: 2026-11-10
sources: ["knowledge/crossover27-arm64-opengl-misc.md", "cellar-steam-launch-fixes.md", "cider-research-docs-sep2026.md", "core-keeper-save-fix.md", "cs2-repro.md", "cx-launch-contract-decanter.md", "cx26-1-unity-mouse-and-wrappers.md", "frame-generation-mac.md", "kosmickrisp-feature-gaps-oct29.md", "lowalloc-zerobits-test-oct29.md", "macos27-steam-pcblist-transport-error.md"]
---
# CrossOver / CrossOver Preview: Part (2)

## Current
- The gilnoh probe on NotProton fex-41073 showed that the wine-0008 (gs:0x68 last-error mirror) bug is present. (src: knowledge/crossover27-arm64-opengl-misc.md)
- The wine-0007 (msync node-pool leak) bug was not reproduced in tests with CX27. (src: knowledge/crossover27-arm64-opengl-misc.md)
- CrossOver bottles already disable proxy auto‑detection (ProxyEnable=0) and have no AutoDetect set, matching Cellar’s required Steam fix. Everything` ... already have `ProxyEnable=dword:0` in HKCU Internet Settings; `AutoDetect` is not set in any (Wine has no WPAD auto-detect on by default, so low value)." (src: cellar-steam-launch-fixes.md)
- CX 26.3 public winemac has no CAContext/CALayerHost; how CX draws Steam CEF is unknown (maybe closed cxcompatdb.so, CW Hack 24067) (src: cider-research-docs-sep2026.md)
- CX applies binary patches to libcef/Qt5WebEngine (gs:[8] -> gs:[0x30] TEB); upstream Wine >=10.5 swaps GSBASE so not needed upstream (src: cider-research-docs-sep2026.md)
- CX Preview 20261006 (27.0.0.41069, Wine 11.17, FEX) fixes Core Keeper save bug (Mono GetLastError issue) present in CX 26.3 Rosetta; requires bottle graphics = DXVK (wined3d crashes on new character) (src: core-keeper-save-fix.md)
- Mono/.NET GetLastError via Rosetta thread state can return 0 () incorrectly, causing silent save failures in Unity games; check Player.log for "Write failed: Success" "General pattern: Mono/.NET last-error (GetLastError) via Rosetta thread state can be wrong → silent save failures in Unity games; check Player.log for  error text." (src: core-keeper-save-fix.md)
- CX 26.3 Rosetta with Unity 6000.0.59f2 exhibits save failure: new characters/worlds vanish after quit with Player.log  and "Init failed for Save Manager" "Symptom (CX 26.3, Rosetta, Unity 6000.0.59f2): new characters/worlds vanish after quit; Player.log , "Failed to upload saves to Steam Cloud", startup "Init failed for Save Manager" with cloud saves." (src: core-keeper-save-fix.md)
- CrossOver 24.0.7 (Wine 9.0) fails for Steam/DXMT according to upstream testing. (src: cs2-repro.md)
- Per-bottle graphics backend and WINEMSYNC toggles live in  `[EnvironmentVariables]` with `CX_GRAPHICS_BACKEND=d3dmetal|dxmt|dxvk|wined3d` and `WINEMSYNC=1` "Per-bottle toggles live in  `[EnvironmentVariables]`: `CX_GRAPHICS_BACKEND=d3dmetal|dxmt|dxvk|wined3d`, `WINEMSYNC=1`." (src: cx-launch-contract-decanter.md)
- Backend switching does not involve copying DLLs; bottle d3d11.dll remains stock builtin and wine binaries route internally relative to CX_ROOT (src: cx-launch-contract-decanter.md)
- (perl) sets WINEDLLPATH, WINELOADER/WINESERVER/WINEWRAPPER, `CX_APPLEGPTK_LIBD3DSHARED_PATH`, `DOTNET_EnableWriteXorExecute=0`, `ROSETTA_ADVERTISE_AVX=1` (any value enables; unset to disable) " (perl) sets WINEDLLPATH, WINELOADER/WINESERVER/WINEWRAPPER, `CX_APPLEGPTK_LIBD3DSHARED_PATH` (lib64/apple_gptk/external/libd3dshared.dylib), `DOTNET_EnableWriteXorExecute=0`, `ROSETTA_ADVERTISE_AVX=1` (any value = on; unset to disable)." (src: cx-launch-contract-decanter.md)
- wineloader and wineserver are x86_64 binaries running under Rosetta; CX_ROOT layout includes lib/dxmt, lib/dxvk, lib64/apple_gptk, lib64/libMoltenVK.dylib (src: cx-launch-contract-decanter.md)
- CrossOver Preview  (20261014) contains only Linux distro package fixes and no macOS game fixes "Verified locally: CrossOver Preview  (20261014) holds only Linux distro package fixes; no macOS game fixes there." (src: cx-launch-contract-decanter.md)
- (24 MB, signed) is the install-recipe database and is unreadable " (24 MB, signed) = install-recipe DB, unread." (src: cx-launch-contract-decanter.md)
- Decanter-style per-game configuration (backend, msync, AVX) can be tested by editing only  "Use: a decanter-style per-game config (backend + msync + AVX) can be tested with our bottles by editing cxbottle.conf only." (src: cx-launch-contract-decanter.md)
- CrossOver 26.1.0 (2026-04-09) fixes mouse input in many Unity games, replacing earlier forum advice to  "CodeWeavers changelog: 26.1.0 (2026-04-09) fixes mouse input in many Unity games. Earlier CX26 forum advice was  until a Preview shipped it." (src: cx26-1-unity-mouse-and-wrappers.md)
- As of 2026-10-31, the PEAK patch README has no 26.1+ payload and should be treated as superseded unless a stock 26.x test shows EnableMouseInPointer error (src: cx26-1-unity-mouse-and-wrappers.md)
- CrossOver with D3DMetal 3 and GPTK 3 on macOS 27 runs the RDR2 DLSS‑G to MetalFX frame‑generation mod (version.dll) on M4 MacBook Air. (src: frame-generation-mac.md)
- CrossOver does not use KosmicKrisp; only Wine launchers can select it via env vars (src: kosmickrisp-feature-gaps-oct29.md)
- CrossOver Preview.app wine and NotProton runner pass low-address alloc tests after top-down reservations (2026-10-29) (src: lowalloc-zerobits-test-oct29.md)
- hadron PR #108 patch not applied/needed on this evidence regarding low-address allocs (2026-10-29) (src: lowalloc-zerobits-test-oct29.md)
- Underlords vaalloc-fail probes are informational, not a blocker, as game stayed alive (2026-10-29) (src: lowalloc-zerobits-test-oct29.md)
- CrossOver Preview on macOS 27.2 does not reproduce the Steam  that blocks Steam on CX24; test showed 0 `err:nsi` lines and WebUITransport websocket connected after ~14 s. "Outcome: NOT reproduced. 0 `err:nsi` lines, no 0x3008/0x3016 anywhere in Steam logs; steamwebhelper up, WebUITransport websocket connected from 127.0.0.1 after ~14 s (transport_client.txt)." (src: macos27-steam-pcblist-transport-error.md)
- CrossOver Preview's wine loader is unsigned (), so DYLD_INSERT_LIBRARIES would not be stripped if a fix dylib were needed. "Wine loader in CX Preview is unsigned (), so DYLD_INSERT_LIBRARIES would not be stripped here if it were needed." (src: macos27-steam-pcblist-transport-error.md)
- NotProton.app has no embedded Wine; it uses the CrossOver Preview runner. (src: macos27-steam-pcblist-transport-error.md)
- The CX Preview build's nsiproxy differs from the CX24 engine (likely does not call sysctlnametomib with size 0 / resolves owner differently), avoiding the macOS 27 pcblist regression. (src: macos27-steam-pcblist-transport-error.md)

## Superseded
- (none yet)

## Sources
- Parent: [[crossover]]
Related: [[crossover]] [[d3dmetal]] [[dxmt]] [[kosmickrisp]] [[moltenvk]] [[notproton]] [[rosetta]]
