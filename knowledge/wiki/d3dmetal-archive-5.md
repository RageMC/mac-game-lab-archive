---
type: tool
title: "Archive 5 of d3dmetal (superseded and overflow)"
aliases: []
tools: ["crossover", "d3dmetal", "dxmt", "moltenvk", "rosetta"]
games: []
status: partial
updated: 2026-11-22
sources: ["https://github.com/carlelieser/vkd3d-crossover", "inbox/SPEEDUP-VERIFIED.md", "USER-CONTEXT.md", "https://github.com/moreaki/dxmtbench", "https://github.com/Broyojo/hadron/blob/main/docs/roadmap.md", "https://github.com/deruta74/MacGacha", "knowledge/wiki/d3dmetal-archive-4.md", "gptk4-graft-and-winemac-mrs-nov21.md", "https://github.com/DrewHoo/battle-for-middle-earth-apple-silicon", "https://github.com/MaximKotliar/lightscale", "lightscale-elite-mac-nov21.md", "knowledge/wiki/d3dmetal-archive-5.md"]
---
# "Archive 5 of d3dmetal (superseded and overflow)"

## Current
- On M1-family GPUs, D3D12 games that need Shader Model 6.6 64-bit atomics (RE Requiem, PRAGMATA) fail under D3DMetal; vkd3d-crossover emulates those atomics on 32-bit halves and runs them via vkd3d-proton + MoltenVK 1.4. Other D3D12 games do run on D3DMetal on M1 Max (DD2 reached its menu at 27.4 fps on this Mac), so this is a per-game limit, not "D3DMetal = DX11 only on M1" (supervisor decision 2026-11-21 on REVIEW.md) (src: https://github.com/carlelieser/vkd3d-crossover) (src: inbox/SPEEDUP-VERIFIED.md) (src: USER-CONTEXT.md)
- dxmtbench provides 15+ WebGL2 workload families (shader-heavy, vertex-heavy, stencil, state-churn, dynamic buffer) for automated DXMT→Metal regression testing with JSON/TSV artifacts  (src: https://github.com/moreaki/dxmtbench) (src: inbox/SPEEDUP-VERIFIED.md)
- mtld3d's 32-bit i686 DLLs require Microsoft MSVC CRT/Windows SDK downloaded via xwin when MTLD3D_ACCEPT_MSVC_LICENSE=1  (src: https://github.com/Broyojo/hadron/blob/main/docs/roadmap.md) (src: inbox/SPEEDUP-VERIFIED.md)
- MacGacha manages Wine/DXMT/D3DMetal runtimes with automatic background updates, switching after a successful 2-min game session, and rollback on failure  (src: https://github.com/deruta74/MacGacha) (src: inbox/SPEEDUP-VERIFIED.md)
- Older facts and superseded claims moved to [[d3dmetal-archive-4]] (src: knowledge/wiki/d3dmetal-archive-4.md)
- Metal Performance HUD (MTL_HUD_ENABLED=1 MTL_HUD_LOG_ENABLED=1 MTL_HUD_HIDDEN=1) provides non-invasive frame-time measurement for DXMT, DXVK, wined3d, and D3DMetal alike; ossover bench harness uses this. (src: inbox/SPEEDUP-VERIFIED.md)
- DXVK+MoltenVK cannot compile D3D9FixedFunctionPS shaders → black screen; wined3d (OpenGL-based, no MoltenVK) handles fixed-function natively; set CX_GRAPHICS_BACKEND= in cxbottle.conf (src: https://github.com/DrewHoo/battle-for-middle-earth-apple-silicon) (src: inbox/SPEEDUP-VERIFIED.md)
- "It is a developer evaluation tool, not a product; setup still means CrossOver, Steam, copying the toolkit's libraries into a container, and macOS 27, though Apple's WWDC26 games guide says CrossOver support is coming." (src: inbox/SPEEDUP-VERIFIED.md)
- Apple forum 842758 reports D3DMetal Cmd+Tab out of fullscreen D3D11 crashes (FindClosestMatchingMode modes[count-1]); workaround noted there. (src: gptk4-graft-and-winemac-mrs-nov21.md)
- Wine MR9049 (winemac: GL window minimized Metal assertion) approved, merge unconfirmed; MR9579 (macOS main thread as Wine system thread) draft as of Aug 2026; MR10419 reports Steam crash-restart on macOS (Apr 2026). (src: gptk4-graft-and-winemac-mrs-nov21.md)
- <Lightscale>  (src: https://github.com/MaximKotliar/lightscale) (src: lightscale-elite-mac-nov21.md)
- iogpu.wired_limit_mb` | On 64GB M1 Max, default GPU limit is ~73% (~48GB). Raising to the safe max of 57344 MB (~56GB) gives the Wine/D3DMetal/MoltenVK translation layers more unified memory headroom, reducing swap to SSD and improving frame consistency in Windows games." "For 64 GB+ systems, you can raise the limit:" (https://j3n0v4.github.io/apple-silicon-llm-guide/guides/memory-management/) (src: inbox/SPEEDUP-VERIFIED.md)
- "For a new Mac bought with gaming in mind, 16GB of unified memory is the practical minimum, 24GB is the best balance for most people, and 32GB is the safer choice for demanding Windows games, large mods or years of headroom." (https://ignitex-app.com/blog/how-much-ram-mac-gaming) (src: inbox/SPEEDUP-VERIFIED.md)
- "Set  to enable AMD FSR upscaling | Enables resolution scaling, reducing GPU load and increasing FPS on M1 Max." "- AMD FSR patches added directly to fullscreen hack that can be toggled with WINE_FULLSCREEN_FSR=1" (https://raw.githubusercontent.com/GloriousEggroll/wine-ge-custom/master/README.md) (src: inbox/SPEEDUP-VERIFIED.md)
- Older facts and superseded claims moved to [[d3dmetal-archive-5]] (src: knowledge/wiki/d3dmetal-archive-5.md)
- Use Rosetta 2 for x86_64 Wine compatibility | Enables x86_64 Wine applications to run on Apple Silicon with minimal performance penalty, essential for Windows game compatibility | softwareupdate --install-rosetta` Now your Mac is able to execute x86_64 code." (https://github.com/domschl/WinSteamOnMac) (src: inbox/SPEEDUP-VERIFIED.md)
- Tracy provides real-time telemetry and frame-by-frame analysis to identify bottlenecks in Wine/D3DMetal translation, reducing trial-and-error cycles and LLM prompt iterations |  (https://github.com/wolfpld/tracy) (src: inbox/SPEEDUP-VERIFIED.md)
- Crossover 23.0.0+ includes D3DMetal support that eliminates 5-6 second stutter present with DXVK for AoE2:DE, achieving ~120 FPS on M1 Max (src: inbox/SPEEDUP-VERIFIED.md)
- Game Porting Toolkit 4 beta for D3DMetal translation gives 66% FPS increase in GTA V (106→176 fps) and 25% in RDR2 (60→75 fps) on M4 Pro under identical settings, directly replacing older D3DMetal with lower overhead (src: inbox/SPEEDUP-VERIFIED.md)
- Older facts and superseded claims moved to [[d3dmetal-archive-4]] (src: knowledge/wiki/d3dmetal-archive-4.md)
- Sikarugir is a free, open‑source tool that wraps Windows apps into macOS app bundles using WINE, successor of Wineskin. (src: inbox/SPEEDUP-VERIFIED.md)
- D3DMetal is Apple's technology that translates DirectX to Metal — it's generally the best choice on Apple Silicon. (src: inbox/SPEEDUP-VERIFIED.md)
- In Eden, go to Settings → Graphics → Advanced and enable Asynchronous GPU Emulation (also called Async Shaders). (src: inbox/SPEEDUP-VERIFIED.md)
- Native ARM64 builds should always be prioritised on Apple Silicon, regardless of chip generation. (src: inbox/SPEEDUP-VERIFIED.md)
- Warm caches with repeatable routes to stabilize early frame time spikes. (src: inbox/SPEEDUP-VERIFIED.md)
- Separate emulated‑GPU shader generation from RetroArch post‑processing, then test caches, official drivers, backend, and documented precompile modes. (src: inbox/SPEEDUP-VERIFIED.md)
- D3DMetal is the sole working DX12→Metal translator on macOS; DXMT's DX12 backend is unfinished and DXVK adds MoltenVK overhead, so prefer D3DMetal for all DX12 games and only fall back to DXMT/DXVK for DX11 titles with glitches (src: inbox/SPEEDUP-VERIFIED.md)
- Use macgamingdb.app as a compatibility database for per-game FPS, settings, and M-chip tier performance data to avoid trial-and-error. (src: inbox/SPEEDUP-VERIFIED.md)
- Use CrossOver Preview for the latest Wine, GPTK, and D3DMetal updates before they reach stable releases. (src: inbox/SPEEDUP-VERIFIED.md)
- Prefer CrossOver over Parallels/VMware for gaming to avoid VM overhead and achieve better performance. (src: inbox/SPEEDUP-VERIFIED.md)
- Rosetta 2 is automatically utilized by Wine/CrossOver on Apple Silicon for x86 to ARM translation without extra configuration. (src: inbox/SPEEDUP-VERIFIED.md)
- Use Insomnia to prevent the MacBook from sleeping during long-running translation or compilation tasks. (src: inbox/SPEEDUP-VERIFIED.md)
- A ready D3DMetal (DX12→Metal 4) Wine wrapper with shim, UnityPlayer patch and cs2ctl for Cities: Skylines II exists at https://github.com/sembsa/cs2-macos-d3dmetal (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- CodeWeavers forum reports (unofficial, CXPatcher-style): GPTK 4.0 beta 1/2 D3DMetal grafted into CrossOver 26.2/26.3 fixes 007 First Light startup crash (missing D3DMetal function, E_NOTIMPL) and Jurassic World Evolution 3 (aborts ~2 s under stock D3DMetal 3.0). CX26 baseline: D3DMetal 3.0, DXMT 0.72, vkd3d 1.18. (src: gptk4-graft-and-winemac-mrs-nov21.md) - superseded 2026-11-21 by inbox/SPEEDUP-VERIFIED.md

## Sources
- Main page: [[d3dmetal]]
Related: [[crossover]] [[d3dmetal]] [[dxmt]] [[moltenvk]] [[rosetta]]
