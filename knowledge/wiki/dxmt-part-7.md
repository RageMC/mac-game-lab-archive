---
type: tool
title: DXMT (D3D10/11 -> Metal): Part (7)
aliases: ["dxmt-part-7"]
tools: ["d3dmetal", "dxmt"]
games: []
status: partial
updated: 2026-11-15
sources: ["knowledge/dxmt-cx-probes-pr221.md", "knowledge/dxmt-shader-ir-memory-ow2-fork.md", "knowledge/dxmt-runeon-backports-resizetarget.md", "knowledge/jdrly-dxmt-gw2-perf-fork.md", "knowledge/dxmt-probe-tests.md", "knowledge/crime-scene-cleaner-1040200.md", "knowledge/dxmt-forks-d3d12.md", "knowledge/game-lab-preflight.md", "knowledge/dxmt.md", "knowledge/mullion-and-new-wrappers-oct2026d.md", "LOCAL-INDEX.md", "bg3-launcher-bypass.md", "car-mechanic-sim-2021-runs10-16.md", "cellar-steam-launch-fixes.md", "cider-research-docs-sep2026.md", "compat-sources.md", "cs2-repro.md", "d3dmetal-sync-overhead-apple-forum.md", "dxmt-d3d9-omnitroid.md", "dxmt-gs-vertex-crash-vmpal106.md", "dxmt-init-order-macos27-crash.md", "endfield-hadron-steamwine-oct29.md", "engine-coverage-oct2026.md", "game-compat-patterns.md", "gptk4-agentic-notes.md", "hadron-findings.md", "highball-db-reports-oct29.md", "highball-maintainer-findings-oct29.md", "ios-wine-port.md", "madeira-ios-dxmt-fixes.md", "measured-results-pipelines.md", "nightforge-profiles.md", "oct29-late-dxmt-copysub-winemac-bugs.md", "oct29-late-repo-finds.md", "oct29-launcher-wave-cpuid-framegen.md", "oct30-utm-d3dmetal-findings.md", "positron-bridgeplay-presets.md", "runeon-cellar-rosetta-slowpaths-oct31.md", "scout-finds-nov03.md", "software-tso-cost-titanfall2-mac.md", "uncork-cs2-mouse-pacing.md", "underlords-1046930.md", "wine-mac.md", "winemac-bugzilla-oct2026.md", "wrapper-fixes-oct2026b.md", "lab/1040200/APPROACHES.md", "lab/1046930/APPROACHES.md", "lab/1086940/APPROACHES.md", "inbox/SPEEDUP-VERIFIED.md", "inbox/SWARM-SELF.md", "lab/2054970/APPROACHES.md", "lab/2054970/SWARM.md", "dxmt-pr255-merged-nov10.md", "watch-recheck-nov10.md", "lab/526870/SWARM.md", "soju-eval-nov11.md", "lab/1771300/SWARM.md", "lab/1771300/APPROACHES.md", "silo-eval-nov11.md", "lab/2322010/SWARM.md", "lab/2322010/APPROACHES.md"]
---
# DXMT (D3D10/11 -> Metal): Part (7)

## Current
- DXMT has been reported to let God of War Ragnarök pass the  check on Apple Silicon (ProtonDB #2024-09-12). "It has been reported to let God of War Ragnarök pass the “unsupported DX12 device” check on Apple Silicon (ProtonDB #2024‑09‑12)." (src: lab/2322010/SWARM.md)
- D3DMetal backend can be enabled by setting DXVK_USE_METAL=1 and D3DMETAL=1, and ensuring the latest D3DMetal runtime is installed. export DXVK_USE_METAL=1` `export D3DMETAL=1` Ensure the latest D3DMetal runtime is installed (CodeWeavers “D3DMetal” package)." (src: lab/2322010/SWARM.md)
- D3DMetal translates DX11/12 calls directly to Metal and is the default fallback for many UE5 titles on Apple Silicon. (src: lab/2322010/SWARM.md)
- DXVK with NVAPI spoofing can be forced by setting DXVK_NVAPI=1, DXVK_HUD=1, and native-override DXVK DLLs (dxgi=n;d3d12=n). export DXVK_NVAPI=1` `export DXVK_HUD=1` (for measurement). Ensure the DXVK DLLs are native‑override (`dxgi=n;d3d12=n`)." (src: lab/2322010/SWARM.md)
- NVAPI spoofing makes DXVK report a known-good vendor, allowing games that check for NVIDIA/AMD GPU via NVAPI to proceed. (src: lab/2322010/SWARM.md)
- DXMT translation of D3D10/11/12 to Metal has a UE5 D3D11 timestamp assert bug that requires a specific code fix. (src: LOCAL-INDEX.md)
- UE5 D3D11 timestamp assert bug requires specific code fix when using DXMT translation. (src: LOCAL-INDEX.md)
- Silo can automatically switch from D3DMetal (GPTK) to DXMT on silent failure using per‑game backend overrides. (src: inbox/SPEEDUP-VERIFIED.md)
- DXMT's built‑in nvngx.dll implements the full D3D11 NGX surface natively, returning Init OK and reporting SuperSampling.Available = 1, routing CreateFeature to MetalFX Temporal Scaler. (src: inbox/SPEEDUP-VERIFIED.md)
- DXMT reports the graphics adapter as AMD (0x1002) by default, causing the NGX SDK to abort unless the vendor ID is spoofed via dxmt.conf. (src: inbox/SPEEDUP-VERIFIED.md)
- The overpass‑runtime branch of DXMT adds optional D3D12, NVAPI and NGX support, enabling NVIDIA DLSS super‑resolution to map to Apple MetalFX upscaling for D3D12 titles and provides 36 extra NVAPI functions. (src: inbox/SPEEDUP-VERIFIED.md)
- DXMT version 0.80 improves Direct3D 10/11 support and performance  (src: https://github.com/NixOS/nixpkgs/pull/519111) (src: inbox/SWARM-SELF.md)
- Update dxmt to version 0.80 | Improves Direct3D 10/11 support and performance  (src: https://github.com/NixOS/nixpkgs/pull/519111) (src: inbox/SWARM-SELF.md)

## Superseded
- (none yet)

## Sources
- Parent: [[dxmt]]
Related: [[d3dmetal]] [[dxmt]]
