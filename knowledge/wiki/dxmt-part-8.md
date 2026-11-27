---
type: tool
title: DXMT (D3D10/11 -> Metal) (continued: dxmt-part-8)
aliases: ["dxmt-part-8"]
tools: ["crossover", "d3dmetal", "dxmt-part", "dxmt", "moltenvk"]
games: []
status: partial
updated: 2026-11-16
sources: ["knowledge/dxmt-cx-probes-pr221.md", "knowledge/dxmt-shader-ir-memory-ow2-fork.md", "knowledge/dxmt-runeon-backports-resizetarget.md", "knowledge/jdrly-dxmt-gw2-perf-fork.md", "knowledge/dxmt-probe-tests.md", "knowledge/crime-scene-cleaner-1040200.md", "knowledge/dxmt-forks-d3d12.md", "knowledge/game-lab-preflight.md", "knowledge/dxmt.md", "knowledge/mullion-and-new-wrappers-oct2026d.md", "LOCAL-INDEX.md", "bg3-launcher-bypass.md", "car-mechanic-sim-2021-runs10-16.md", "cellar-steam-launch-fixes.md", "cider-research-docs-sep2026.md", "compat-sources.md", "cs2-repro.md", "d3dmetal-sync-overhead-apple-forum.md", "dxmt-d3d9-omnitroid.md", "dxmt-gs-vertex-crash-vmpal106.md", "dxmt-init-order-macos27-crash.md", "endfield-hadron-steamwine-oct29.md", "engine-coverage-oct2026.md", "game-compat-patterns.md", "gptk4-agentic-notes.md", "hadron-findings.md", "highball-db-reports-oct29.md", "highball-maintainer-findings-oct29.md", "ios-wine-port.md", "madeira-ios-dxmt-fixes.md", "measured-results-pipelines.md", "nightforge-profiles.md", "oct29-late-dxmt-copysub-winemac-bugs.md", "oct29-late-repo-finds.md", "oct29-launcher-wave-cpuid-framegen.md", "oct30-utm-d3dmetal-findings.md", "positron-bridgeplay-presets.md", "runeon-cellar-rosetta-slowpaths-oct31.md", "scout-finds-nov03.md", "software-tso-cost-titanfall2-mac.md", "uncork-cs2-mouse-pacing.md", "underlords-1046930.md", "wine-mac.md", "winemac-bugzilla-oct2026.md", "wrapper-fixes-oct2026b.md", "lab/1040200/APPROACHES.md", "lab/1046930/APPROACHES.md", "lab/1086940/APPROACHES.md", "inbox/SPEEDUP-VERIFIED.md", "inbox/SWARM-SELF.md", "lab/2054970/APPROACHES.md", "lab/2054970/SWARM.md", "dxmt-pr255-merged-nov10.md", "watch-recheck-nov10.md", "lab/526870/SWARM.md", "soju-eval-nov11.md", "lab/1771300/SWARM.md", "lab/1771300/APPROACHES.md", "silo-eval-nov11.md", "lab/2322010/SWARM.md", "lab/2322010/APPROACHES.md", "archive/lab-junk/--help-20261115/SWARM.md", "keyless-search-probe-nov16.md"]
---
# DXMT (D3D10/11 -> Metal) (continued: dxmt-part-8)

## Current
- Enable DXMT backend by setting DXMT_ENABLE=1 and DXMT_BACKEND=d3dmetal (or PROTON_USE_DXMT=1 PROTON_NO_DXVK=1) DXMT_ENABLE=1` and `DXMT_BACKEND=d3dmetal` (or set `PROTON_USE_DXMT=1 PROTON_NO_DXVK=1` in the launch options)." (src: lab/1771300/SWARM.md)
- 2026-11-11 20:50 auto‑sweep queued test disables DXMT shader cache and Wine sync (src: lab/1771300/APPROACHES.md)
- 2026-11-11 20:52 auto‑sweep queued test enables DXMT shader cache, NV extensions, MetalFX, sets vendor/device IDs, and enables Wine sync (src: lab/1771300/APPROACHES.md)
- DXMT provides a direct Metal translation for D3D12, cutting the Vulkan‑MoltenVK round‑trip and often giving lower overhead on M‑series GPUs. (src: lab/1771300/SWARM.md)
- Successful DXMT initialization is indicated by the DXMT log containing . "Success = the game reaches the main menu (no early crash) and the DXMT log shows a created D3D12 device." (src: lab/1771300/SWARM.md)
- Forcing native DirectX DLL overrides can improve DXMT stability by using Wine’s built‑in implementations. d3d12=n,b;dxgi=n,b;d3d11=n,b;d3dcompiler_47=n,b\"" (src: lab/1771300/SWARM.md)
- D3DMetal GPTK 4.0b2 has no Direct3D 10: dxgi.DXGID3D10CreateDevice / d3d10.D3D10CreateDevice are stubs returning E_FAIL, so D3D10-only games or launchers (wine d2d1 HWND target) fail under D3DMetal; route D3D10-only titles to DXMT/DXVK.  (src: https://github.com/mikaelhug/Silo/blob/main/STATUS.md) (src: silo-eval-nov11.md)
- Per-exe backend routing: Wine AppDefaults\<exe>\DllOverrides loses to WINEDLLOVERRIDES per name form (plain name beats AppDefaults, *name loses to it); lets a launcher exe use DXVK while Game.exe uses D3DMetal.  (src: https://github.com/mikaelhug/Silo/blob/main/STATUS.md) (src: silo-eval-nov11.md)
- DXMT translates D3D12→Metal with lower overhead than VKD3D→MoltenVK and is Valve-developed for Apple Silicon. (src: lab/1771300/SWARM.md)
- DXMT merged in Wine 9.0+ and included in Proton‑GE 9‑20; enable via . "DXMT status: Merged in Wine 9.0+; Proton-GE 9-20 includes it. Enable via ." (src: lab/1771300/SWARM.md) (src: lab/1771300/SWARM.md)
- confirms Metal calls when DXMT is active. " confirms Metal calls." (src: lab/1771300/SWARM.md) (src: lab/1771300/SWARM.md)
- "Kingdom Come: Deliverance II is a DirectX 12 game. On Apple Silicon, the most reliable path for DX12 games in Wine/CrossOver is **DXMT** (DirectX to Metal) or **VKD3D‑Proton** (DX12 to Vulkan to MoltenVK)." (src: lab/1771300/SWARM.md) (src: lab/1771300/SWARM.md)
Overflow moved verbatim (compaction 2026-11-15):
- [[dxmt-part-6]] - Part (6)
- [[dxmt-part-7]] - Part (7)
- CrossOver 22+ with DXMT enabled (src: archive/lab-junk/--help-20261115/SWARM.md)
- DXMT supports MetalFX spatial upscaling on the output swapchain via  and `d3d11.metalSpatialUpscaleFactor` (1.0–2.0), lowering GPU load per frame to raise fps toward comparison-GPU targets without changing visible game settings. "Set environment variable DXMT_METALFX_SPATIAL_SWAPCHAIN=1 to enable MetalFX spatial upscaler on output swapchain." (src: inbox/SPEEDUP-VERIFIED.md)
- When a game ships both DX11 and DX12 renderers, test the DX11 route (DXMT/DXVK) first because DX11→Metal via DXMT/DXVK is the mature, well-understood path while DX12→VKD3D→MoltenVK fails on unimplemented features. (src: inbox/SPEEDUP-VERIFIED.md)
- DXMT shader compilation can cause stutter on Apple Silicon M1 Pro devices. " DXMT shader-compile stutter thread on M1 Pro" (src: keyless-search-probe-nov16.md)
- Persistent shader caching is a known issue discussed for DXMT. " on persistent shader caching" (src: keyless-search-probe-nov16.md)
- DXMT utilizes Metal's MTLBinaryArchive for shader caching. " DXMT shader cache/`MTLBinaryArchive`" (src: keyless-search-probe-nov16.md)
- CrossOver users report shader stutter when using DXMT backend. " CrossOver shader stutter" (src: keyless-search-probe-nov16.md)

## Superseded
- (none yet)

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
Related: [[crossover]] [[d3dmetal]] [[dxmt-part]] [[dxmt]] [[moltenvk]] [[shader-compile]]
