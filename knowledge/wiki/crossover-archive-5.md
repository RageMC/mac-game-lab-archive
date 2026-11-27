---
type: tool
title: "Archive 5 of crossover (superseded and overflow)"
aliases: []
tools: ["crossover", "d3dmetal", "dxmt", "kosmickrisp", "moltenvk", "notproton", "rosetta"]
games: []
status: partial
updated: 2026-11-25
sources: ["https://www.wissenferme.com/en/notes/zero-company-crossover/", "inbox/SPEEDUP-VERIFIED.md", "https://support.codeweavers.com/en_US/troubleshooting/troubleshooting-unlisted-applications-cxmac", "https://github.com/stoicswe/Endfield_FineWine", "https://github.com/Marqasa/overwatch-crossover-patch", "https://github.com/NotProtonNot/NotProton", "https://github.com/jdrly/swgl-on-mac/issues/20", "knowledge/wiki/crossover-archive-5.md", "https://blendlogic.com/posts/crossover-arm64-fex-mac-gaming.html", "https://github.com/NotProtonNot/NotProton/issues/3", "inbox/SWARM-SELF.md", "knowledge/wiki/crossover-archive-3.md", "elite-lightscale-prep-nov24.md", "mac-wine-finds-nov24.md", "https://github.com/MathiasKowoll/MacGameFix/commit/aa64c027", "watch-recheck-nov24.md", "knowledge/wiki/crossover-archive-4.md"]
---
# "Archive 5 of crossover (superseded and overflow)"

## Current
- CrossOver Preview Build with pdh.dll implementation  (src: https://www.wissenferme.com/en/notes/zero-company-crossover/) (src: inbox/SPEEDUP-VERIFIED.md)
- The-Kitchen-Sink.cxarchive dependency archive  (src: https://support.codeweavers.com/en_US/troubleshooting/troubleshooting-unlisted-applications-cxmac) (src: inbox/SPEEDUP-VERIFIED.md)
- <2026-11-21>  (src: https://github.com/stoicswe/Endfield_FineWine) (src: inbox/SPEEDUP-VERIFIED.md)
- <2026-11-21>  (src: https://github.com/Marqasa/overwatch-crossover-patch) (src: inbox/SPEEDUP-VERIFIED.md)
- <2026-11-21>  (src: https://github.com/NotProtonNot/NotProton) (src: inbox/SPEEDUP-VERIFIED.md)
- Metal Residency Sets in GPTK samples provide significant CPU savings by simplifying Metal residency model and avoiding repeated wiring/unwiring of memory across frames (src: inbox/SPEEDUP-VERIFIED.md)
- CrossOver's win32u loads CX_LIBVULKAN when CX_ACTIVE_GRAPHICS_BACKEND=wined3d, enabling per-process driver selection via wine-kosmickrisp launcher without impacting default MoltenVK behavior (src: inbox/SPEEDUP-VERIFIED.md)
- CrossOver adds game-specific DirectX 12 support with case-by-case compatibility fixes for individual games like Diablo II Resurrected (2026-11-21 verified) (src: inbox/SPEEDUP-VERIFIED.md)
- Run CrossOver in Docker container (john-shine/crossover-vnc) to offload GUI and processing, reducing local resource load and enabling unattended testing on M1 Max (src: inbox/SPEEDUP-VERIFIED.md)
- (source: https://fex-emu.com/FEX-2406/) (src: inbox/SPEEDUP-VERIFIED.md)
- (source: https://www.v2ex.com/t/1192299) (src: inbox/SPEEDUP-VERIFIED.md)
- (source: https://sspai.com/post/102625) (src: inbox/SPEEDUP-VERIFIED.md)
- CrossOver Preview includes native ARM64 Wine with FEX backend since 2026‑07‑31, supporting WoW64 and ARM64EC and outperforming Rosetta 2 for gaming workloads.  (src: https://github.com/jdrly/swgl-on-mac/issues/20) (src: inbox/SPEEDUP-VERIFIED.md)
- DXMT with d3d11.releaseShaderIR cuts shader IR heap from 9.4 GB to 0.1 GB and process footprint from 13.0 GB to 3.9 GB, removing killcam/respawn stutter (22–28 → 59.9 fps) on a 16 GB M1 Pro (https://github.com/NerRobDog/dxmt) (src: inbox/SPEEDUP-VERIFIED.md)
- A patched Mesa OpenGL-on-D3D12 driver lets Foundation run on Apple Silicon Macs through CrossOver at 60 FPS with VSync, fixing provoking vertex convention and indirect draw splitting (https://github.com/megan-sweeting/foundation-mac-crossover) (src: inbox/SPEEDUP-VERIFIED.md)
- Older facts and superseded claims moved to [[crossover-archive-5]] (src: knowledge/wiki/crossover-archive-5.md)
- CrossOver's msync (Mach-port synchronization) with WINEMSYNC=1 cuts wineserver round trips that slow down CPU‑heavy games, giving measurable speedup on thread‑heavy titles. (src: inbox/SPEEDUP-VERIFIED.md)
- CrossOver's Wine tree does not build without Vulkan, so custom D3DMetal‑only builds require the SONAME_LIBVULKAN define to remove the MoltenVK dependency. (src: inbox/SPEEDUP-VERIFIED.md)
- CrossOver ARM64 (FEX) bottles outperform Rosetta 2 for Windows games, providing higher average FPS and significantly better 1% lows in titles like Dota 2 (src: https://blendlogic.com/posts/crossover-arm64-fex-mac-gaming.html) (src: inbox/SPEEDUP-VERIFIED.md)
- CrossOver's FEX ARM64 backend currently cannot use D3DMetal, requiring Rosetta 2 for D3DMetal support on Apple Silicon.  (src: https://github.com/NotProtonNot/NotProton/issues/3) (src: inbox/SWARM-SELF.md)
- steamplay-mac bundles CrossOver 26.3 D3DMetal/DXMT runtimes with automatic backend selection (src: inbox/SPEEDUP-VERIFIED.md)
- CrossOver routes DLSS requests to Apple’s MetalFX upscaler (src: inbox/SPEEDUP-VERIFIED.md)
- CrossOver backend can add MetalFX/FSR upscaling, FSR 3.1 frame generation, and HDR (EDR) output Natural Cinematic\") written directly in Metal Shading Language.>" (src: inbox/SPEEDUP-VERIFIED.md)
- Older facts and superseded claims moved to [[crossover-archive-3]] (src: knowledge/wiki/crossover-archive-3.md)
- Whisky is built on CrossOver 22.1.1 and Apple's Game Porting Toolkit, integrating GPTK/D3DMetal with Wine in managed bottles for unattended testing (src: inbox/SPEEDUP-VERIFIED.md)
- Lightscale v0.22 (2026-11-18, MIT, 36 stars): It works on regular CrossOver 26.2 with a D3D11 game (7 Days to Die, issue #2). It expects CrossOver bottles. (src: elite-lightscale-prep-nov24.md)
- CrossOver 25/26/Preview 27 can have its GPTK/DXMT/MoltenVK components swapped by the GPTK Patcher Tool (macprotips), a signed app that duplicates CrossOver instead of patching in place, and routes DLSS to MetalFX while enabling Doom/Wolf II via MoltenVK. (src: mac-wine-finds-nov24.md)
- CrossOver Preview 41303 (Wine 11.21) reserves ; once the low area is full, no-address allocations land at 0x7ff0.., and "F1 25 on Preview 41303 crashed 42-62 s into 11 of 11 sessions" until patch "ntdll low allocations first" moved objects to 0x4../0x5../0x6..; a crash ~1 min in with 0x7ff0..-0x7ff5.. fault addresses is probably this—try 41073 or build 0038 (src: https://github.com/MathiasKowoll/MacGameFix/commit/aa64c027) (src: watch-recheck-nov24.md)
- Older facts and superseded claims moved to [[crossover-archive-4]] (src: knowledge/wiki/crossover-archive-4.md)
- Enable a persistent Metal shader cache on macOS by setting ANYPS5_SHADER_CACHE_DIR to a real directory or pointing at the system cache at $(getconf DARWIN_USER_CACHE_DIR)/com.apple.metal; macOS has no /proc/self/exe so the default shader-cache directory resolves to empty and every launch recompiles all shaders — causing hitches and slow startup; a persistent cache stops that recompile loop (src: inbox/SPEEDUP-VERIFIED.md)
- Enable WINEMSYNC/WINEESYNC by default in launch scripts (as Vineport does) for better sync performance, reducing CPU wait overhead under Rosetta on the M1 Max (src: inbox/SPEEDUP-VERIFIED.md)
- Witcher 3 CrossOver fix (tholtman1-del/witcher3-crossover-fix) pre-configures a bottle with DLL overrides and env tweaks, reaching main menu at 60 fps on M1 Pro. (src: inbox/SPEEDUP-VERIFIED.md)
- MTL_LOG_COMPILE_STATS=2 logs per-pipeline  hit/miss counts for Metal shader cache effectiveness measurement. "MTL_LOG_COMPILE_STATS=2 makes Metal log, per pipeline build,  = 1 or 0 for each stage (the payload is private in the unified log, so it needs an in-process os_log hook to read), which gives a direct hit and miss count for a launch." (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- (none yet)

## Sources
- Main page: [[crossover]]
Related: [[crossover]] [[d3dmetal]] [[dxmt]] [[kosmickrisp]] [[moltenvk]] [[notproton]] [[rosetta]] [[shader-compile]]
