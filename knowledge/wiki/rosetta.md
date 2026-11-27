---
type: tool
title: Rosetta 2 (x86_64 on Apple Silicon)
aliases: ["rosetta"]
tools: ["crossover", "d3dmetal", "dxmt", "metalsharp", "moltenvk"]
games: []
status: partial
updated: 2026-11-25
sources: ["knowledge/rosetta-macos27-game-subset.md", "knowledge/rosetta-bound-finals-and-pacing-oct31.md", "knowledge/rosetta-x87-opengl-batching.md", "knowledge/arc-raiders-finals-zzoko.md", "knowledge/ffxi-32bit-rosetta-x87-notes.md", "knowledge/satoru-packs-aoe4-rosetta-anticheat.md", "knowledge/macos28-rosetta-arm64-wine.md", "knowledge/rosetta-x87-hwbreakpoints.md", "knowledge/rosetta-macos28-and-scotch-oct2026.md", "core-keeper-save-fix.md", "escapp-wine-patches.md", "hadron-findings.md", "macos-wine-sync-and-rosetta-traps.md", "oct29-launcher-wave-cpuid-framegen.md", "positron-bridgeplay-presets.md", "rosetta-lane-cxcompatdb-gnutls.md", "runeon-cellar-rosetta-slowpaths-oct31.md", "varco-vellblue-settings-compare.md", "wine-macos-rosetta-perf-fixes-fh2.md", "witcher3-lab-292030.md", "lab/1022310/APPROACHES.md", "lab/1040200/APPROACHES.md", "lab/1046930/APPROACHES.md", "lab/292030/APPROACHES.md", "inbox/SWARM-SELF.md", "inbox/SPEEDUP-VERIFIED.md", "lab/2054970/SWARM.md", "lab/2054970/APPROACHES.md", "oversee-sweep-starvation-nov10.md", "lab/1771300/APPROACHES.md", "lab/2322010/APPROACHES.md", "lab/2322010/SWARM.md", "gowr-showeula-nolaunch-nov13.md", "watch-recheck-nov16.md", "memory-fixes-sc-offline-carx-nov17.md", "new-finds-nov16-night.md", "ffxi-32bit-rosetta-x87-notes.md", "decanter-swingby-nov17.md", "swingby-patches-decanter-rules-nov17.md", "satisfactory-imagelog-layer-built-nov17.md", "crossfree-mach9-launcher-nov17.md", "watch-recheck-nov17.md", "nvmac-x87sidecar-metalfx-nov20.md", "x87sidecar-rosetta-test-nov20.md", "INDEX.md", "x87sidecar-32bit-profile-nov20.md", "mac-wine-new-projects-nov20.md", "rosetta-timeline-cx-arm64-nov20.md"]
---
# Rosetta 2 (x86_64 on Apple Silicon)

## Current
Subtopic pages (moved verbatim, sources unchanged):
- Older facts and superseded claims moved to [[rosetta-archive]] (src: knowledge/wiki/rosetta-archive.md)
- CrossOver 26 ships with D3DMetal 3.0 optimized for M1/M2/M3/M4/M5; D3DMetal translates DirectX to Metal and is generally the best choice on Apple Silicon.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- Rosetta translation of Wine provides smoother initial performance than ARM64 Wine + FEX: higher frame rates, no hitching phase at start, and remains smoother even after ARM64's code cache warms up. (src: inbox/SPEEDUP-VERIFIED.md)
- On macOS < 26.5, Rosetta 2 deadlocks cause mid‑game freezes that destroy sustained performance; upgrading to macOS 26.5 Tahoe or later eliminates these stalls, letting the M1 Max GPU run at full throughput without pauses. (src: inbox/SPEEDUP-VERIFIED.md)
- Setting WINE_NX_COMPAT=1 for 32-bit games on macOS 26 (Tahoe) prevents Wine from forcing executable memory pages on 32-bit processes, fixing slideshow performance (5 fps → 30 fps) in Unity 32-bit titles on M1 Max. (src: inbox/SPEEDUP-VERIFIED.md)
- Rosetta 2 is automatically utilized by Wine on Apple Silicon to execute x86 binaries, requiring no additional configuration for the M1 Max.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- winerosetta fast x87 hooks are integrated into ntdll.so in wow-launcher's Wine build, giving ~120 FPS at native Retina on M4 Max for 32-bit games (2026-11-22) (src: inbox/SPEEDUP-VERIFIED.md)
- MetalSharp translates DirectX and OpenGL to Metal, selects a graphics route per title, and runs on MetalSharp Wine 8.0 (2026-11-22) (src: inbox/SPEEDUP-VERIFIED.md)
- Setting VECLIB_MAXIMUM_THREADS and worker pool sizing to 3 × 2 (processes × threads) reduces Rosetta 2 slowdown by ~20% versus the best hybrid configuration. (src: inbox/SPEEDUP-VERIFIED.md)
- Rosetta 2 does not advertise AVX by default; setting ROSETTA_ADVERTISE_AVX=1 enables AVX for games such as Cyberpunk 2077, preventing launch crashes. (src: inbox/SPEEDUP-VERIFIED.md)
- 2026-11-22 mac-windows-bridge (2 stars) orchestrates diagnostics across Wine/Rosetta/DXVK-MoltenVK for Apple Silicon game setup, providing playable/blocked verdicts without sudo (src: inbox/SPEEDUP-VERIFIED.md)
- CrossOver ARM64 (FEX) bottles outperform Rosetta 2-based Intel bottles in Dota 2 (59.1 vs 30.4 FPS) and provide superior 1% lows (29.0 vs 8.7) with reduced stuttering.  (src: https://blendlogic.com/posts/crossover-arm64-fex-mac-gaming.html) (src: inbox/SPEEDUP-VERIFIED.md)
- Rosetta 2 handles x87 ~40× slower than FEX, leading to a ~16× speedup when using FEX for x86 Windows code on Apple Silicon. (src: inbox/SPEEDUP-VERIFIED.md)
- Rosetta 2 translation overhead is eliminated for Windows games running via the SRP client with native macOS support, improving speed and stability on Apple Silicon.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- The vkd3d selection parser bug causes vkd3d to fail unless dxvk is present, preventing successful DXVK-based rendering. (src: inbox/SPEEDUP-VERIFIED.md)
- WoWSilicon provides Rosetta 2 x87 acceleration tools (rosettax87_jit, x87sidecar) and D3D9→Metal backends (MTLd3D, D9VK) to improve FPS for older Direct3D 9 Windows games on M1 Max. (src: inbox/SPEEDUP-VERIFIED.md)
- The Whisky fork of Wine (EricSpencer00/Whisky) builds Wine 11 with DXMT + MoltenVK and includes a d3d11-probe that quickly reports feature levels, enabling rapid backend/config verification without full game installs. (src: inbox/SPEEDUP-VERIFIED.md)
- x87sidecar (Rosetta 2 x87 JIT translator) | Provides 20–138x speedup on x87 floating-point loops (geometric mean 61x) that dominate many Windows games under Rosetta 2 + Wine; translates x86 x87 instructions to native ARM64 inline with fusions and transcendentals, eliminating the stock Rosetta bottleneck for x87-heavy code paths. Directly speeds Windows games running via Wine on M1 Max by replacing slow stock x87 translation.  (https://github.com/kyrios/x87sidecar) (src: inbox/SPEEDUP-VERIFIED.md)
- <Bridgeplay per-game graphics/performance presets>  (https://raw.githubusercontent.com/raymondchins/Bridgeplay/main/README.md) (src: inbox/SPEEDUP-VERIFIED.md)
- <1launcher Cities: Skylines II daily-driver settings>  (https://raw.githubusercontent.com/macgameport/1launcher/main/cities-skylines-2/README.md) (src: inbox/SPEEDUP-VERIFIED.md)
- <mach9 arm64-native Wine + FEX configuration>  (https://raw.githubusercontent.com/athei/mach9/main/README.md) (src: inbox/SPEEDUP-VERIFIED.md)
- Rosetta 2 AVX Relinker | A custom real‑time binary relinker that patches 1,092 unmapped AVX/AVX2 instructions on the fly, bypassing EmulateForward crashes and enabling 3D world loading at 27 FPS on an M4 Mac.  (https://github.com/pragyaangaur/VIctory-macOS/issues/102) (src: inbox/SPEEDUP-VERIFIED.md)
- Older facts and superseded claims moved to [[rosetta-archive-2]] (src: knowledge/wiki/rosetta-archive-2.md)
- (2026-11-25) Rosetta 2 provides efficient x86_64 code translation for Windows games running on M1 Mac. (src: inbox/SPEEDUP-VERIFIED.md)
- CrossMac26 combines D3DMetal 4.0, DXMT, MSync, and Rosetta 2 AVX2 to run Windows Steam and DirectX 12/11 games (e.g., Age of Empires IV) seamlessly on Apple Silicon, including an out-of-the-box fix for the macOS 27 Steam black screen (2026-11-25) (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- (none yet)

## Sources
- knowledge/rosetta-macos27-game-subset.md
- knowledge/rosetta-bound-finals-and-pacing-oct31.md
- knowledge/rosetta-x87-opengl-batching.md
- knowledge/arc-raiders-finals-zzoko.md
- knowledge/ffxi-32bit-rosetta-x87-notes.md
- knowledge/satoru-packs-aoe4-rosetta-anticheat.md
- knowledge/macos28-rosetta-arm64-wine.md
- knowledge/rosetta-x87-hwbreakpoints.md
- knowledge/rosetta-macos28-and-scotch-oct2026.md
- core-keeper-save-fix.md
- escapp-wine-patches.md
- hadron-findings.md
- macos-wine-sync-and-rosetta-traps.md
- oct29-launcher-wave-cpuid-framegen.md
- positron-bridgeplay-presets.md
- rosetta-lane-cxcompatdb-gnutls.md
- runeon-cellar-rosetta-slowpaths-oct31.md
- varco-vellblue-settings-compare.md
- wine-macos-rosetta-perf-fixes-fh2.md
- witcher3-lab-292030.md
- lab/1022310/APPROACHES.md
- lab/1040200/APPROACHES.md
- lab/1046930/APPROACHES.md
- lab/292030/APPROACHES.md
- inbox/SWARM-SELF.md
- inbox/SPEEDUP-VERIFIED.md
- lab/2054970/SWARM.md
- lab/2054970/APPROACHES.md
- oversee-sweep-starvation-nov10.md
- lab/1771300/APPROACHES.md
- lab/2322010/APPROACHES.md
- lab/2322010/SWARM.md
- gowr-showeula-nolaunch-nov13.md
- watch-recheck-nov16.md
- memory-fixes-sc-offline-carx-nov17.md
- new-finds-nov16-night.md
- ffxi-32bit-rosetta-x87-notes.md
See also: [[god-of-war-ragnarok-no-launch-root-cause-steam-showeula]]
See also: [[macos-26-27-prefix-init-hang-and-d3dmetal-occlusion-lab-stat]]
- decanter-swingby-nov17.md
- swingby-patches-decanter-rules-nov17.md
- satisfactory-imagelog-layer-built-nov17.md
- crossfree-mach9-launcher-nov17.md
- watch-recheck-nov17.md
- nvmac-x87sidecar-metalfx-nov20.md
See also: [[x87sidecar-on-notproton-fex-runner-nov-20]]
- x87sidecar-rosetta-test-nov20.md
- INDEX.md
- x87sidecar-32bit-profile-nov20.md
See also: [[nvmac-review-fallout-nv-on-mac]]
- mac-wine-new-projects-nov20.md
- rosetta-timeline-cx-arm64-nov20.md
Related: [[crossover]] [[d3dmetal]] [[dxmt]] [[metalsharp]] [[moltenvk]]
