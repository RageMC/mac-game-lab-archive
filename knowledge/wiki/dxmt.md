---
type: tool
title: DXMT (D3D10/11 -> Metal)
aliases: ["dxmt"]
tools: ["crossover", "d3dmetal", "moltenvk", "rosetta"]
games: []
status: partial
updated: 2026-11-25
sources: ["knowledge/dxmt-cx-probes-pr221.md", "knowledge/dxmt-shader-ir-memory-ow2-fork.md", "knowledge/dxmt-runeon-backports-resizetarget.md", "knowledge/jdrly-dxmt-gw2-perf-fork.md", "knowledge/dxmt-probe-tests.md", "knowledge/crime-scene-cleaner-1040200.md", "knowledge/dxmt-forks-d3d12.md", "knowledge/game-lab-preflight.md", "knowledge/dxmt.md", "knowledge/mullion-and-new-wrappers-oct2026d.md", "LOCAL-INDEX.md", "bg3-launcher-bypass.md", "car-mechanic-sim-2021-runs10-16.md", "cellar-steam-launch-fixes.md", "cider-research-docs-sep2026.md", "compat-sources.md", "cs2-repro.md", "d3dmetal-sync-overhead-apple-forum.md", "dxmt-d3d9-omnitroid.md", "dxmt-gs-vertex-crash-vmpal106.md", "dxmt-init-order-macos27-crash.md", "endfield-hadron-steamwine-oct29.md", "engine-coverage-oct2026.md", "game-compat-patterns.md", "gptk4-agentic-notes.md", "hadron-findings.md", "highball-db-reports-oct29.md", "highball-maintainer-findings-oct29.md", "ios-wine-port.md", "madeira-ios-dxmt-fixes.md", "measured-results-pipelines.md", "nightforge-profiles.md", "oct29-late-dxmt-copysub-winemac-bugs.md", "oct29-late-repo-finds.md", "oct29-launcher-wave-cpuid-framegen.md", "oct30-utm-d3dmetal-findings.md", "positron-bridgeplay-presets.md", "runeon-cellar-rosetta-slowpaths-oct31.md", "scout-finds-nov03.md", "software-tso-cost-titanfall2-mac.md", "uncork-cs2-mouse-pacing.md", "underlords-1046930.md", "wine-mac.md", "winemac-bugzilla-oct2026.md", "wrapper-fixes-oct2026b.md", "lab/1040200/APPROACHES.md", "lab/1046930/APPROACHES.md", "lab/1086940/APPROACHES.md", "inbox/SPEEDUP-VERIFIED.md", "inbox/SWARM-SELF.md", "lab/2054970/APPROACHES.md", "lab/2054970/SWARM.md", "dxmt-pr255-merged-nov10.md", "watch-recheck-nov10.md", "lab/526870/SWARM.md", "soju-eval-nov11.md", "lab/1771300/SWARM.md", "lab/1771300/APPROACHES.md", "silo-eval-nov11.md", "lab/2322010/SWARM.md", "lab/2322010/APPROACHES.md", "archive/lab-junk/--help-20261115/SWARM.md", "keyless-search-probe-nov16.md", "INDEX.md", "nx-compat-large-address-aware-nov17.md", "mach9-capture-triton-dxr-nov16.md", "new-finds-nov16-night.md", "gptk4-benchmarks-and-trackers-nov16.md", "fex-smc-battlenet-hadron-nov17b.md", "mac-wine-discovery-nov17.md", "mac-recompile-and-dxmt-forks-nov17.md", "satisfactory-moltenvk-porting-kit-nov17.md", "crossfree-mach9-launcher-nov17.md", "crossfree-mach9-rules-mined-nov17.md", "arclume-macrunner-nov17.md", "gamehub-distiller-gta4-nov17.md", "distiller-gamehub-recipes-nov17.md", "nvmac-x87sidecar-metalfx-nov20.md", "research-mac-repos-nov20.md", "mac-wine-new-projects-nov20.md", "macneutron-compare-nov20.md", "mavrik-deadlock-mac-nov20.md", "kelter-layers-nov20.md", "lightscale-elite-mac-nov21.md"]
---
# DXMT (D3D10/11 -> Metal)

## Current
Subtopic pages (moved verbatim, sources unchanged):
- Older current facts and extra sources moved to [[dxmt-archive]] (src: knowledge/wiki/dxmt-archive.md)
- DXMT_METALFX=1 and DXMT_UPSCALE_FACTOR=1.5 enable MetalFX spatial upscaling in DXMT, mapping DLSS/FSR requests to MetalFX for significant FPS boost in Unreal/Unity titles D3DM_ENABLE_METALFX=1` (GPTK) or `DXMT_METALFX=1` + `DXMT_UPSCALE_FACTOR=1.5` (DXMT)" (src: inbox/SPEEDUP-VERIFIED.md)
- ROSETTA_ADVERTISE_AVX=1 must be set in launch environment to expose AVX instructions to Rosetta 2, preventing hangs in AVX-requiring games like Diablo II: Resurrected (src: inbox/SPEEDUP-VERIFIED.md)
- DXMT with d3d11.releaseShaderIR reduces shader IR heap from 9.4 GB to 0.1 GB, process footprint from 13.0 GB to 3.9 GB, and eliminates killcam/respawn stutter (22–28 fps → 59.9 fps) on a 16 GB M1 Pro. (src: inbox/SPEEDUP-VERIFIED.md)
- DXMT's d3d11.preferredMaxFrameRate enforces Metal-controlled frame pacing to eliminate stutter on ProMotion displays; value must be a factor of refresh rate (e.g., 30/60/120 for 120 Hz) (2026-11-22) (src: inbox/SPEEDUP-VERIFIED.md)
- Use DXMT for 64-bit DirectX 11 games, D3DMetal for DirectX 12, and DXVK for 32-bit DirectX 10 and 11 games.  (src: https://portnaut.com/guides/dxmt-vs-d3dmetal-vs-dxvk/) (src: inbox/SPEEDUP-VERIFIED.md)
- DXMT provides higher FPS and lower latency than D3DMetal on M1 Max, matching PC GPU performance.  (src: https://portnaut.com/guides/dxmt-vs-d3dmetal-vs-dxvk/) (src: inbox/SPEEDUP-VERIFIED.md)
- DXMT now supports native arm64ec builds, eliminating Rosetta overhead for D3D10/11 games on Apple Silicon.  (https://github.com/NixOS/nixpkgs/pull/519111) (src: inbox/SWARM-SELF.md)
- DXMT is expanding to include D3D12 support, reducing reliance on proprietary D3DMetal for modern titles.  (https://github.com/NixOS/nixpkgs/pull/519111) (src: inbox/SWARM-SELF.md)
- MetalFX upscaling can be enabled in DXMT, providing FSR/DLSS‑style performance gains without proprietary D3DMetal.  (https://appletoolbox.com/how-to-run-windows-games-on-mac-wine-crossover-and-parallels-compared/) (src: inbox/SWARM-SELF.md)
- steamplay-mac bundles CrossOver's D3DMetal and DXMT runtimes with automatic backend selection for Windows Steam games on macOS (2026-11-23) (src: inbox/SPEEDUP-VERIFIED.md)
- CrossOver translates in-game DLSS selection to MetalFX upscaling, dropping GPU load from 100% to ~69% on M1 Max with GPTK 4 (2026-11-23) (src: inbox/SPEEDUP-VERIFIED.md)
- Adopt  (namo-2938/lsfg-metal): Lossless Scaling AI frame generation (2x/3x/4x) for Wine games on macOS via a MoltenVK shim + Metal front end; hooks DXVK, vkd3d-proton, WineD3D-Vulkan, DXMT, D3DMetal and OpenGL renderers, with fixed/adaptive pacing, a performance shader set and flow scale 0.25–1.0 — directly raises effective fps for Windows games running under Wine/CrossOver on this M1 Max Mac. | Speeds THIS system because it adds AI frame generation on top of the Wine/DXMT/D3DMetal backends the lab already uses, multiplying presented fps without changing in-game settings (which the fair‑comparison rule forbids lowering); environment‑variable config (`LSFGM_MULTIPLIER`, `LSFGM_PERFORMANCE_MODE`, `LSFGM_FLOW_SCALE`, `LSFGM_PACING_MODE`) makes it tunable per bottle for unattended testing. | https://github.com/namo-2938/lsfg-metal | medium (src: inbox/SPEEDUP-VERIFIED.md)
- MagicKettle provides a per-game renderer fallback chain (DXMT → DXVK → WineD3D), trying the next backend if the first fails, letting each game use the fastest working path on Apple Silicon (2026-11-24) (src: inbox/SPEEDUP-VERIFIED.md)
- MagicKettle's osync in-process synchronization is 9–26× faster than wineserver on their benchmarks, replacing the wineserver IPC bottleneck that limits CPU-bound game performance under Rosetta 2 (2026-11-24) (src: inbox/SPEEDUP-VERIFIED.md)
- Older facts and superseded claims moved to [[dxmt-archive-4]] (src: knowledge/wiki/dxmt-archive-4.md)
- 2026-11-24 DXMT_METALFX_SPATIAL_SWAPCHAIN=1 enables MetalFX spatial upscaler on output swapchain, boosting FPS in GPU‑bound AAA titles with minimal quality loss. (src: inbox/SPEEDUP-VERIFIED.md)
- Adopt mach9's arm64-native Wine (no Rosetta) + FEX for x86 game code + mtld3d (D3D9 on Metal) + DXMT (D3D10/11) + vkd3d-proton (D3D12), with FEX reduced x87 precision on, hardware x86 memory ordering, and no AFP floating-point mode switch at x86↔native calls.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- Adopt notpop's Wine 11  rebuild | Gcenx's wine-stable 11.0 winemac.so exports 0 public symbols; DXMT's dlsym probes for get_win_data etc. return NULL and it silently returns an empty view/layer (transparent window). Rebuilding Wine 11 with CFLAGS=-fvisibility=default raises exports to ~200 symbols and unblocks DXMT. | https://raw.githubusercontent.com/notpop/steam-on-m1-wine/main/docs/building-for-games.md | medium (src: inbox/SPEEDUP-VERIFIED.md)
- 2026-11-25 22:23 verified  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- Superseded claims moved to [[dxmt-archive]] (src: knowledge/wiki/dxmt-archive.md)

## Sources
- knowledge/dxmt-cx-probes-pr221.md
- knowledge/dxmt-shader-ir-memory-ow2-fork.md
- knowledge/dxmt-runeon-backports-resizetarget.md
- knowledge/jdrly-dxmt-gw2-perf-fork.md
- knowledge/dxmt-probe-tests.md
- knowledge/crime-scene-cleaner-1040200.md
- knowledge/dxmt-forks-d3d12.md
- knowledge/game-lab-preflight.md
- knowledge/dxmt.md
- knowledge/mullion-and-new-wrappers-oct2026d.md
- LOCAL-INDEX.md
- bg3-launcher-bypass.md
- car-mechanic-sim-2021-runs10-16.md
- cellar-steam-launch-fixes.md
- cider-research-docs-sep2026.md
- compat-sources.md
- cs2-repro.md
- d3dmetal-sync-overhead-apple-forum.md
- dxmt-d3d9-omnitroid.md
- dxmt-gs-vertex-crash-vmpal106.md
- dxmt-init-order-macos27-crash.md
- endfield-hadron-steamwine-oct29.md
- engine-coverage-oct2026.md
- game-compat-patterns.md
- gptk4-agentic-notes.md
- hadron-findings.md
- highball-db-reports-oct29.md
- highball-maintainer-findings-oct29.md
- ios-wine-port.md
- madeira-ios-dxmt-fixes.md
- measured-results-pipelines.md
- nightforge-profiles.md
- oct29-late-dxmt-copysub-winemac-bugs.md
- oct29-late-repo-finds.md
- oct29-launcher-wave-cpuid-framegen.md
- oct30-utm-d3dmetal-findings.md
- positron-bridgeplay-presets.md
- runeon-cellar-rosetta-slowpaths-oct31.md
- scout-finds-nov03.md
- software-tso-cost-titanfall2-mac.md
- uncork-cs2-mouse-pacing.md
- underlords-1046930.md
- wine-mac.md
- winemac-bugzilla-oct2026.md
- wrapper-fixes-oct2026b.md
- lab/1040200/APPROACHES.md
- lab/1046930/APPROACHES.md
- lab/1086940/APPROACHES.md
- inbox/SPEEDUP-VERIFIED.md
- inbox/SWARM-SELF.md
- lab/2054970/APPROACHES.md
- lab/2054970/SWARM.md
- dxmt-pr255-merged-nov10.md
- watch-recheck-nov10.md
- lab/526870/SWARM.md
- soju-eval-nov11.md
- lab/1771300/SWARM.md
- lab/1771300/APPROACHES.md
- silo-eval-nov11.md
- lab/2322010/SWARM.md
- lab/2322010/APPROACHES.md
- archive/lab-junk/--help-20261115/SWARM.md
- keyless-search-probe-nov16.md
- INDEX.md
- nx-compat-large-address-aware-nov17.md
- mach9-capture-triton-dxr-nov16.md
- new-finds-nov16-night.md
- gptk4-benchmarks-and-trackers-nov16.md
- fex-smc-battlenet-hadron-nov17b.md
- mac-wine-discovery-nov17.md
- mac-recompile-and-dxmt-forks-nov17.md
See also: [[everything-bottle-port]]
See also: [[swarm-search-site-operator-fix-nov15]]
- satisfactory-moltenvk-porting-kit-nov17.md
- crossfree-mach9-launcher-nov17.md
- crossfree-mach9-rules-mined-nov17.md
See also: [[distiller-gamehub-recipes-vs-our-list-0x3008-status]]
- arclume-macrunner-nov17.md
- gamehub-distiller-gta4-nov17.md
- distiller-gamehub-recipes-nov17.md
- nvmac-x87sidecar-metalfx-nov20.md
- research-mac-repos-nov20.md
- mac-wine-new-projects-nov20.md
- macneutron-compare-nov20.md
- mavrik-deadlock-mac-nov20.md
- kelter-layers-nov20.md
- lightscale-elite-mac-nov21.md
See also: [[project-6]]
Related: [[crossover]] [[d3dmetal]] [[moltenvk]] [[rosetta]]
