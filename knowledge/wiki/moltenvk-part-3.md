---
type: tool
title: MoltenVK (Vulkan -> Metal): Part (3)
aliases: ["moltenvk-part-3"]
tools: ["dxmt", "moltenvk"]
games: []
status: partial
updated: 2026-11-13
sources: ["knowledge/rosetta-bound-finals-and-pacing-oct31.md", "knowledge/kosmickrisp-vs-moltenvk-perf.md", "knowledge/kk-vs-moltenvk-enshrouded-gfxr.md", "knowledge/wine-builds-kosmickrisp.md", "knowledge/varmint-vm-eso-patcher.md", "knowledge/moltenvk.md", "knowledge/enshrouded.md", "knowledge/nectarine-engine.md", "knowledge/mullion-and-new-wrappers-oct2026d.md", "oct29-late-mvk-wine-hang.md", "oct30-utm-d3dmetal-findings.md", "underlords-1046930.md", "inbox/SPEEDUP-VERIFIED.md", "lab/2054970/SWARM.md", "watch-recheck-nov10.md", "watch-recheck-nov10b.md", "lab/2054970/APPROACHES.md", "lab/526870/SWARM.md", "lab/1771300/SWARM.md", "lab/2322010/SWARM.md", "watch-recheck-nov13b.md"]
---
# MoltenVK (Vulkan -> Metal): Part (3)

## Current
- MoltenVK tuning using MOLTENVK_DEVICE_SELECT=0 and MOLTENVK_LOG_LEVEL=info isolates translation failures and targets the primary GPU. "" (src: lab/2322010/SWARM.md)
- MoltenVK is the underlying Vulkan-to-Metal layer required for DXVK/DXMT fallbacks. (src: lab/2322010/SWARM.md)
- Setting  enables MoltenVK debug logging to surface translation errors. "Env: `MOLTENVK_DEVICE_SELECT=0`, , `VKD3D_DEBUG=1`. Measure: log shows `GPU: Apple M1 Max`; no `VK_ERROR_FEATURE_NOT_PRESENT`." (src: lab/2322010/SWARM.md)
- Setting  enables VKD3D-Proton debug logging for diagnosing MoltenVK translation issues. "Env: `MOLTENVK_DEVICE_SELECT=0`, `MOLTENVK_LOG_LEVEL=info`, . Measure: log shows `GPU: Apple M1 Max`; no `VK_ERROR_FEATURE_NOT_PRESENT`." (src: lab/2322010/SWARM.md)
- MoltenVK wiki documents  environment variable for frame latency control alongside `MOLTENVK_DEVICE_SELECT`. "MoltenVK wiki — `MOLTENVK_DEVICE_SELECT`, " (src: lab/2322010/SWARM.md)
- Enabling DXVK async shader cache with  reduces shader compile stutter when using MoltenVK. "Env: `VKD3D_CONFIG=dxr11` (or `dxr=0`), `DXVK_STATE_CACHE_PATH=/tmp/dxvk-cache`,  in config. Measure: time-to-menu < 60s; no shader-compile freezes in log." (src: lab/2322010/SWARM.md)
- Setting  defines async shader cache location for MoltenVK translation layer. "Env: `VKD3D_CONFIG=dxr11` (or `dxr=0`), , `dxvk.async=1` in config. Measure: time-to-menu < 60s; no shader-compile freezes in log." (src: lab/2322010/SWARM.md)
- Successful MoltenVK device selection logs  with no `VK_ERROR_FEATURE_NOT_PRESENT` errors. "Measure: log shows `GPU: Apple M1 Max`; no `VK_ERROR_FEATURE_NOT_PRESENT`." (src: lab/2322010/SWARM.md)
- Setting MOLTENVK_DEVICE_SELECT=0 forces MoltenVK to select the native M1 Max GPU instead of a virtual device; setting MOLTENVK_LOG_LEVEL=info enables debug logging. (src: lab/2322010/SWARM.md)
- Setting MOLTENVK_LOG_LEVEL=info enables MoltenVK debug logging to diagnose translation failures. (src: lab/2322010/SWARM.md)
- Ray tracing causes MoltenVK hangs on macOS; using VKD3D_CONFIG=dxr11 with async shader cache avoids compilation freezes. (src: lab/2322010/SWARM.md)
- MoltenVK PR #2753 'WIP: VK_KHR_cooperative_matrix' remains unmerged as of 2026-11-13. (src: watch-recheck-nov13b.md)
- PRs #2891 and #2892 for barrier TOP/BOTTOM_OF_PIPE and tessellation scratch sizing remain open as of 2026-11-13. (src: watch-recheck-nov13b.md)
- Enabling MVK_USE_METAL_PRIVATE_API=1 when building MoltenVK unlocks private Metal APIs (wideLines, logicOp, sampleMask) that improve rendering performance on Apple Silicon. MVK_USE_METAL_PRIVATE_API=1`." (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- (none yet)

## Sources
- Parent: [[moltenvk]]
Related: [[dxmt]] [[moltenvk]] [[shader-compile]]
