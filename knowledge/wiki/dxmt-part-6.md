---
type: tool
title: DXMT (D3D10/11 -> Metal): Part (6)
aliases: ["dxmt-part-6"]
tools: ["crossover", "d3dmetal", "dxmt", "moltenvk", "notproton"]
games: []
status: partial
updated: 2026-11-20
sources: ["knowledge/dxmt-cx-probes-pr221.md", "knowledge/dxmt-shader-ir-memory-ow2-fork.md", "knowledge/dxmt-runeon-backports-resizetarget.md", "knowledge/jdrly-dxmt-gw2-perf-fork.md", "knowledge/dxmt-probe-tests.md", "knowledge/crime-scene-cleaner-1040200.md", "knowledge/dxmt-forks-d3d12.md", "knowledge/game-lab-preflight.md", "knowledge/dxmt.md", "knowledge/mullion-and-new-wrappers-oct2026d.md", "LOCAL-INDEX.md", "bg3-launcher-bypass.md", "car-mechanic-sim-2021-runs10-16.md", "cellar-steam-launch-fixes.md", "cider-research-docs-sep2026.md", "compat-sources.md", "cs2-repro.md", "d3dmetal-sync-overhead-apple-forum.md", "dxmt-d3d9-omnitroid.md", "dxmt-gs-vertex-crash-vmpal106.md", "dxmt-init-order-macos27-crash.md", "endfield-hadron-steamwine-oct29.md", "engine-coverage-oct2026.md", "game-compat-patterns.md", "gptk4-agentic-notes.md", "hadron-findings.md", "highball-db-reports-oct29.md", "highball-maintainer-findings-oct29.md", "ios-wine-port.md", "madeira-ios-dxmt-fixes.md", "measured-results-pipelines.md", "nightforge-profiles.md", "oct29-late-dxmt-copysub-winemac-bugs.md", "oct29-late-repo-finds.md", "oct29-launcher-wave-cpuid-framegen.md", "oct30-utm-d3dmetal-findings.md", "positron-bridgeplay-presets.md", "runeon-cellar-rosetta-slowpaths-oct31.md", "scout-finds-nov03.md", "software-tso-cost-titanfall2-mac.md", "uncork-cs2-mouse-pacing.md", "underlords-1046930.md", "wine-mac.md", "winemac-bugzilla-oct2026.md", "wrapper-fixes-oct2026b.md", "lab/1040200/APPROACHES.md", "lab/1046930/APPROACHES.md", "lab/1086940/APPROACHES.md", "inbox/SPEEDUP-VERIFIED.md", "inbox/SWARM-SELF.md", "lab/2054970/APPROACHES.md", "lab/2054970/SWARM.md", "dxmt-pr255-merged-nov10.md", "watch-recheck-nov10.md", "lab/526870/SWARM.md", "soju-eval-nov11.md", "lab/1771300/SWARM.md", "lab/1771300/APPROACHES.md", "silo-eval-nov11.md", "lab/2322010/SWARM.md", "lab/2322010/APPROACHES.md"]
---
# DXMT (D3D10/11 -> Metal): Part (6)

## Current
- Documentation lists MetalFX-powered DLSS for DXMT and D3DMetal in CrossOver 26. Treat the archived ARM64 launch reports as configuration-specific observations. Their proposed mechanism is unverified. (src: https://support.codeweavers.com/en_US/advanced-settings-in-crossover-mac-26)
- Set VK_ICD_FILENAMES to MoltenVK ICD to ensure Vulkan uses MoltenVK when DXMT is enabled " so MoltenVK is the Vulkan ICD." (src: lab/1771300/SWARM.md)
- DXMT window detection can fail with  indicating frames are presented but no game window is tracked. (src: lab/1771300/SWARM.md)
- DXMT/D3D12 may show COM class registration error for {870af99c-171d-4f9e-af0d-e63df40c2bc9} not registered. (src: lab/1771300/SWARM.md)
- Wine prefix termination signal  indicates forced shutdown. (src: lab/1771300/SWARM.md)
- Enable the D3DMetal backend by setting  (or `PROTON_USE_D3DMetal=1` for Proton) and keep DXVK disabled with `PROTON_NO_DXVK=1`. " (or `PROTON_USE_D3DMetal=1` if using Proton) and keep DXVK disabled (`PROTON_NO_DXVK=1`)." (src: lab/1771300/SWARM.md)
- D3DMetal provides a direct DirectX 12 → Metal translation with lower overhead than the Vulkan route, often the fastest on M‑series chips. (src: lab/1771300/SWARM.md)
- Spoof a known Windows GPU vendor/device by adding registry keys =0x10DE and `AdapterDeviceID`=0x1B80 (RTX 3080) to bypass UE5 GPU checks. "Some UE5 games abort when they see an “Apple” GPU or low VRAM. Spoofing a supported NVIDIA GPU bypasses those checks." (src: lab/1771300/SWARM.md)
- DXMT_METALFX_SPATIAL_SWAPCHAIN=1 is an optional but often recommended environment variable when enabling DXMT backend. (src: lab/1771300/SWARM.md)
- Successful DXMT backend activation shows  in console, no VK_ERROR messages, game window appears with FPS > 0. "Console shows “**DXMT enabled**”. <br>• No “VK_ERROR_…​” messages. <br>• Game window appears and runs (FPS > 0)." (src: lab/1771300/SWARM.md)
- Community reports confirm DXMT works for other UE5 games on M1/M2 Macs. (src: lab/1771300/SWARM.md)
- DLL override  disables Wine menu-builder hangs on Apple Silicon when using DXMT. "Forces Wine's built-in D3D12/DXGI (VKD3D path) and disables menu-builder hangs on Apple Silicon" (src: lab/1771300/SWARM.md)
- forces DX11 fallback path for D3D12 games running under DXMT translation. "VKD3D_CONFIG=dx11" (src: lab/1771300/SWARM.md)
- spoofs GPU vendor to hide NVIDIA GPU for better compatibility on Apple Silicon. "PROTON_HIDE_NVIDIA_GPU=1" (src: lab/1771300/SWARM.md)
- DXMT success criterion includes reaching main menu past launcher EULA with measurable frame rate. (src: lab/1771300/SWARM.md)
- Install the DXMT runtime version 2.2 or later via the provided installer script. "." (src: lab/2322010/SWARM.md)
- DXMT is the only native DX12‑to‑Metal translator that works without a Vulkan‑MoltenVK hop, letting the game pass the  check on Apple Silicon. "DXMT is the only native DX12‑to‑Metal translator that works without a Vulkan‑MoltenVK hop. It has been reported to let the game pass the  check on Apple Silicon." (src: lab/2322010/SWARM.md)
- Successful DXMT initialization confirmed by DXMT logs showing Metal backend active.  (src: lab/2322010/SWARM.md) (src: lab/2322010/SWARM.md)
- God of War Ragnarök, a DX12‑only title, passes the  check on Apple Silicon when using the DXMT backend. "ProtonDB reports (2024-09-12) it gets past the  check." (src: lab/2322010/SWARM.md)
- ProtonDB report (2024-09-12) confirms DXMT works for God of War Ragnarök, bypassing Vulkan layer entirely. (src: lab/2322010/SWARM.md)
- DXMT can be enabled via the NotProton overlay for the CrossOver  bottle by adding entry #1 (DXMT) to `knowledge/notproton-overlay.json` (src: lab/2322010/SWARM.md) "Apply **#1 (DXMT)** + **#2 (GPU spoof)** + **#4 (DLL overrides)** + **#8 (fsync)** in `knowledge/notproton-overlay.json` for scope `cxp-everything` (or game-specific bottle)." (src: lab/2322010/SWARM.md)
- DXMT can be enabled with NV extensions and spatial swapchain via DXMT_ENABLE_NVEXT=1 and DXMT_METALFX_SPATIAL_SWAPCHAIN=1. (src: lab/2322010/APPROACHES.md)
- DXMT fork adds shader IR release, reducing memory usage from 13 GB to 4 GB and removing stutter on 16 GB Macs. (src: LOCAL-INDEX.md)
- Successful DXMT initialization in CrossOver is confirmed when  logs show `dxmt` initialization. "CX_DEBUG=1 logs show dxmt initialization" (src: lab/2322010/SWARM.md)
- DXMT on M1 Max achieves ~30–40 FPS at 1440p Medium in God of War Ragnarök, comparable to an RTX 3070. (src: lab/2322010/SWARM.md)
- Fair-comparison benchmark target for DX12 games on Apple Silicon via DXMT is RTX 3070/3080 or RX 6800 XT at 1440p Medium same upscaler/preset yielding 30–40 FPS. (src: lab/2322010/SWARM.md)
- DXMT runtime v2.2+ can be installed in a bottle via . "Install the DXMT runtime (v2.2 or later) inside the bottle ()." (src: lab/2322010/SWARM.md) (src: lab/2322010/SWARM.md)
- Successful DXMT initialization can be verified by enabling  and checking for `dxmt` init messages in the log. "Enable  and look for `dxmt` init messages in the log." (src: lab/2322010/SWARM.md) (src: lab/2322010/SWARM.md)
- If a game launches but crashes at the GPU check, applying the DXMT backend via overlay and re-running can resolve the crash. (src: lab/2322010/SWARM.md)

## Superseded
- On Apple Silicon (arm64) Wine, the D3DM_ENABLE_METALFX flag is ignored, dropping Direct3D‑to‑Metal translation and causing hangs or very low performance. (src: lab/1771300/SWARM.md)
- MetalFX upscaling is ignored on ARM64 Wine, dropping Direct3D-to-Metal translation and causing hangs or very low performance. (src: lab/2322010/SWARM.md)
- MetalFX upscaling is explicitly disabled on ARM64 Wine via the  environment variable. "MetalFX upscaling is ignored on ARM64 Wine: D3DM_ENABLE_METALFX" (src: lab/2322010/SWARM.md)
- 2026-11-20 oversee: removed swarm claims that DXMT is a DX12 translator and that `DXVK_USE_METAL=1` / `CX_DX12_BACKEND=dxmt` select a backend. DXMT translates D3D10/11 only (page title, dxmt.md); the lab selects backends with `CX_GRAPHICS_BACKEND=dxmt|d3dmetal` (41/25 uses in knowledge/ and lab APPROACHES), and DX12 games (DD2) needed D3DMetal. Neither invented variable appears in any lab run. Removed lines: Set CX_DX12_BACKEND=dxmt and CX_DX12_USE_METAL=1 to switch the graphics backend to DXMT for DirectX 12 games. " and `C | Enable DXMT for DX12 games in CrossOver by setting CX_DX12_BACKEND=dxmt and CX_DX12_USE_METAL=1 and installing DXMT ru | DXMT is reported as the only mature DX12-to-Metal translator that avoids a Vulkan→MoltenVK hop and lets God of War Rag | Set CX_DX12_BACKEND=dxmt to select the DXMT backend for DX12 games. "set " (src: lab/2322010/SWARM.md) | Set DXVK_USE_METAL=1 to enable the D3DMetal backend for DX12 translation. (src: lab/2322010/SWARM.md) | DXMT is the only mature DX12-to-Metal translator that runs without a Vulkan → MoltenVK hop. (src: lab/2322010/SWARM.md (src: lab/2322010/SWARM.md, knowledge/wiki/dxmt.md)
- (none yet)

## Sources
- Parent: [[dxmt]]
Related: [[crossover]] [[d3dmetal]] [[dxmt]] [[moltenvk]] [[notproton]]
