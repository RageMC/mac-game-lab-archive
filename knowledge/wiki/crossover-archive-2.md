---
type: tool
title: "Archive 2 of crossover (superseded and overflow)"
aliases: []
tools: ["crossover", "d3dmetal", "dxmt", "moltenvk", "mullion", "notproton"]
games: []
status: partial
updated: 2026-11-20
sources: ["anno117-ubisoft-mac-nov17.md", "mullion-wukong-nan-bridgeplay-gamemode-nov17.md", "enfusion-dxgi-fix-and-cx26-forum-nov17.md", "https://www.codeweavers.com/compatibility/crossover/forum/world-of-warships?msg=358452", "wows-darwin-check-blocked-nov17.md", "vapor-wow-darwin-check-nov17.md", "swingby-patches-decanter-rules-nov17.md", "INDEX.md", "vkd3d-crossover-and-detroit-fixes-nov17.md", "https://colincornaby.me/2023/06/mac-games-at-wwdc-2023", "shader-cache-warmers.md", "https://github.com/macprotips/ori-shader-warmer", "https://www.codeweavers.com/compatibility/crossover/forum/jurassic-world-evolution-3?msg=354781", "jwe3-d3dmetal4-heap-nov17.md", "starrupture-supermarket-mac-nov17.md", "inbox/SPEEDUP-VERIFIED.md", "https://macgamingdb.app/games/supermarket-together", "mac-wine-discovery-nov17.md", "knowledge/wiki/crossover-archive-2.md"]
---
# "Archive 2 of crossover (superseded and overflow)"

## Current
- In‑game resolution change stretch in Anno 117 is mitigated by lowering macOS display resolution first, likely a Wine SwitchResX issue. (src: anno117-ubisoft-mac-nov17.md)
- CrossOver (CW HACK 22144) hard-links the loader to , so one file has many names and macOS 27 gamepolicyd cannot map it to the game bundle, breaking Game Mode; NotProton uses a per-game APFS runner clone instead. "CrossOver (CW HACK 22144) hard-links the loader to $TMPDIR/winetemp-<inode>-*/<exe>, so one file had many names and gamepolicyd could not map it to the game bundle. Fix: per-game APFS clone (`cp -c`) of the loader + ntdll.so as a HARD link... Author says NotProton does the same with a per-game APFS runner clone." (src: mullion-wukong-nan-bridgeplay-gamemode-nov17.md)
- Enfusion DXGI proxy DLL supplies fake display modes to bypass D3DMetal's lack of modes for format 11, allowing Arma Reforger to run under CrossOver. (src: enfusion-dxgi-fix-and-cx26-forum-nov17.md)
- The Enfusion DXGI proxy works only when D3DMetal is the rendering backend. (src: enfusion-dxgi-fix-and-cx26-forum-nov17.md)
- World of Warships on CX 26.3 is blocked because the client has an explicit  host check; the only known workaround is a binary patch, which is prohibited by lab rules. (src: https://www.codeweavers.com/compatibility/crossover/forum/world-of-warships?msg=358452) (src: wows-darwin-check-blocked-nov17.md)
- Diablo IV and Overwatch workaround from CrossOver 26.1 is no longer required on macOS 26.5. (src: vapor-wow-darwin-check-nov17.md)
- Shadow of War on CrossOver 26/M3 renders invisible enemy models with only particles visible and has no fix. (src: vapor-wow-darwin-check-nov17.md)
- Mewgenics requires MSYNC enabled in the CrossOver Steam bottle to achieve stable performance. (src: vapor-wow-darwin-check-nov17.md)
- The Swingby ntdll.so PROT_EXEC/mprotect patch is believed to be present in CrossOver 27.0.0.41073‑fex, though this is unverified. (src: swingby-patches-decanter-rules-nov17.md)
- vkd3d-proton and MoltenVK enable M1 D3D12 support in CrossOver, with specific fixes applied for Detroit: Become Human (src: INDEX.md)
- CrossOver's bundled MoltenVK is version 1.2, while vkd3d-crossover uses MoltenVK 1.4; SM6.6 games fail under CrossOver's D3DMetal because M1 (GPU family 7) lacks 64-bit atomics. (src: vkd3d-crossover-and-detroit-fixes-nov17.md)
- To use vkd3d-crossover's MoltenVK 1.4, Steam must be launched from its own script, not from the CrossOver app. (src: vkd3d-crossover-and-detroit-fixes-nov17.md)
- vkd3d-crossover modifies a CrossOver clone to provide an alternative D3D12 path via vkd3d-proton → MoltenVK 1.4 → Metal with DXVK for dxgi/d3d11. (src: vkd3d-crossover-and-detroit-fixes-nov17.md)
- Stutter on first visit is caused by translating shaders on the fly (D3DMetal/DXMT/Metal).  (src: https://colincornaby.me/2023/06/mac-games-at-wwdc-2023) (src: shader-cache-warmers.md)
- macprotips/ori-shader-warmer replays a recorded list of D3D11 pipeline states through D3DMetal so Metal compiles every shader ahead of time.  (src: https://github.com/macprotips/ori-shader-warmer) (src: shader-cache-warmers.md)
- The warmer writes compiled shaders to the shared Metal cache used by every CrossOver bottle at $(getconf DARWIN_USER_CACHE_DIR)/com.codeweavers.CrossOver.wineloader/com.apple.metal/... (shared by every CrossOver game, not only Ori). " (shared by every CrossOver game, not only Ori)" (src: https://github.com/macprotips/ori-shader-warmer) (src: shader-cache-warmers.md)
- The tool requires D3DMetal enabled in the bottle and a CrossOver bottle with Ori in the default Steam path.  (src: https://github.com/macprotips/ori-shader-warmer) (src: shader-cache-warmers.md)
- It overwrites the shared Metal cache, causing other games to recompile shaders on next run; should not be applied without user consent.  (src: https://github.com/macprotips/ori-shader-warmer) (src: shader-cache-warmers.md)
- The repository has no license, so code cannot be copied into the public repo; only a link may be provided.  (src: https://github.com/macprotips/ori-shader-warmer) (src: shader-cache-warmers.md)
- D3DMetal 4 (GPTK 4 beta) returns E_NOTIMPL from ID3D12Device::OpenExistingHeapFromAddress, causing Jurassic World Evolution 3 to hang; workaround is macOS 27.2 beta + CrossOver 26.3 (unverified on this Mac). (src: https://www.codeweavers.com/compatibility/crossover/forum/jurassic-world-evolution-3?msg=354781) (src: jwe3-d3dmetal4-heap-nov17.md)
- StarRupture (UE5) fails on CrossOver Preview 26 with D3DMetal: VSCP not detected, DX12 crash (D3D12RHI assert), DX11 runs at 9‑12 fps. (src: starrupture-supermarket-mac-nov17.md)
- MythicApp/Mythic is an open-source GPL-3.0 macOS launcher implementing a custom Apple Game Porting Toolkit to run Windows games without CrossOver. (src: inbox/SPEEDUP-VERIFIED.md)
- Supermarket Together runs at median 220 fps Ultra 2560×1440 on CrossOver 26.0 D3D_METAL on an M4 Max 48 GB, rated . "CrossOver 26.0, D3D_METAL, M4 Max 48 GB, ULTRA 2560x1440, median 220 fps, rated \"VERY GOOD\"." (src: https://macgamingdb.app/games/supermarket-together) (src: starrupture-supermarket-mac-nov17.md)
- CrossOver 26 (Feb 2026) includes Wine 11.0. (src: mac-wine-discovery-nov17.md)
- CrossOver 26 (Feb 2026) includes D3DMetal 3.0. (src: mac-wine-discovery-nov17.md)
- CrossOver 26 (Feb 2026) includes vkd3d 1.18. (src: mac-wine-discovery-nov17.md)
- Wine 10.14 adds experimental Metal backend and vkd3d 1.17. (src: mac-wine-discovery-nov17.md)
- Older facts and superseded claims moved to [[crossover-archive-2]] (src: knowledge/wiki/crossover-archive-2.md)
- VeRantyx (VXRuntime) replaces Wine/D3DMetal overhead with a native-to-Metal runtime, bypassing complex Wine/DXVK/MoltenVK configuration.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- VeRantyx improved Half-Life: Alyx performance from ~30 fps (Wine/DXVK/MoltenVK) to 60 fps on the same Mac.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- MacGameVideoFix provides game-folder patches that fix Windows games on macOS without modifying CrossOver.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- Pragmata-Reframework-ReShade provides Reframework/OptiScaler mods that support macOS via CrossOver.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- Anno 117 runs natively under CrossOver via a D3D12‑to‑Metal swap‑chain fix (2026‑11‑19) (src: inbox/SPEEDUP-VERIFIED.md)
- Winlator WCP Hub pre‑bundles and auto‑updates Wine/CrossOver packages, simplifying setup (2026‑11‑19) (src: inbox/SPEEDUP-VERIFIED.md)
- PipeASIO replaces Wine ASIO drivers with a native Pipewire bridge, reducing audio latency for Windows games under Wine/CrossOver (2026‑11‑19) (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- (none yet)

## Sources
- Main page: [[crossover]]
Related: [[crossover]] [[d3dmetal]] [[dxmt]] [[moltenvk]] [[mullion]] [[notproton]]
