---
type: game
title: Dragon's Dogma 2 (Steam 2054970) - lab FOCUS game: Part (7)
aliases: ["dragons-dogma-2-part-7"]
tools: ["crossover", "d3dmetal", "dxmt", "metalsharp", "mullion", "notproton"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-10
sources: ["lab/2054970/APPROACHES.md", "lab/2054970/SWARM.md", "dd2-benchmark-baseline-search-nov10.md"]
---
# Dragon's Dogma 2 (Steam 2054970) - lab FOCUS game: Part (7)

## Current
- New engine knobs in DD2's own config.ini (game-permitted, reversible; bench/ddcfg.sh KEY VALUE): ParallelBuildProcessorCount=8, RenderWorkerThreadPriorityAboveNormal=Disable, UsingIndepentRenderWorker=Enable, ParallelBuildCommandList=Enable, ForceMeshShader=Disable. The game keeps edited values when it rewrites the file (checked 01:24). (src: lab/2054970/APPROACHES.md)
- MULLION_D3D12_METAL4=1 is applicable and tested for DD2; results pending. (src: lab/2054970/APPROACHES.md)
- METALSHARP_* and MVK_* settings are not applicable to the dxmt+Mullion lane for DD2. (src: lab/2054970/APPROACHES.md)
- MetalFX/DLSS changes are dropped for fairness because they alter image and resolution. (src: lab/2054970/APPROACHES.md)
- MULLION_DIAG, MULLION_FLIGHT, and workflow are diagnostics only and not fps candidates. (src: lab/2054970/APPROACHES.md)
- Set CX_GRAPHICS_BACKEND=vkd3d and disable native d3d12 via WINEDLLOVERRIDES= to force VKD3D‑Proton backend for DD2. "export CX_GRAPHICS_BACKEND=vkd3d   # use VKD3D‑Proton path" (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- The game crashes during launch with a System.TypeLoadException because the required assembly Windows.Foundation.UniversalApiContract (Version 14.0.0.0) is missing in Wine/CrossOver. (src: lab/2054970/SWARM.md)
- Launch logs show the game exits early after 853 seconds with status 143, indicating it is terminated by an external signal. (src: lab/2054970/SWARM.md)
- The game reports termination of tracking for multiple PIDs with exit code -1, indicating repeated crashes. (src: lab/2054970/SWARM.md)
- Combined stack file replaced: stack-20261110-applicable.json replaced by stack-20261110-combo.json (base, stack-all [METAL4=0 + WINEMSYNC=1], half‑A METAL4=0, half‑B WINEMSYNC=1) (src: lab/2054970/APPROACHES.md)
- Old stack had METAL4=1 (= default) and therefore tested nothing; its queue marker renamed .superseded (src: lab/2054970/APPROACHES.md)
- MetalSharp‑Wine v6.0 arm64 A/B tarball SHA256 OK, extracted to fresh dir /tmp/ms-run-1794301167, runtime only, no MetalSharp.app used (src: lab/2054970/APPROACHES.md)
- A/B runs not executed yet; nine sweep .queue files are pending (oldest 2026‑11‑09 17:40 …) (src: lab/2054970/APPROACHES.md)
- Rule: never run while any sweep queue pending; can‑run = ok, no Wine running (src: lab/2054970/APPROACHES.md)
- After queue drains, run 3× each runner via game‑lab.py run (same scene, local AI off), record avg/min fps and GPU ms, keep faster, update notproton overlay (src: lab/2054970/APPROACHES.md)
- Zip checksum in SHA256SUMS fails only because zip not downloaded; arm64 tarball is OK (src: lab/2054970/APPROACHES.md)
- No measured RX 6800M or RTX 3080 DD2 result found. (src: dd2-benchmark-baseline-search-nov10.md)
- CheckFPS estimates (1080p Ultra): RX 6700M ~47, RX 6800 ~68, RTX 3080 10 GB ~83. (src: dd2-benchmark-baseline-search-nov10.md)
- Notebookcheck has measured laptop DD2 results (2560x1440, High preset) but the snippet did not show the 6800M/3080 rows. (src: dd2-benchmark-baseline-search-nov10.md)
- PCGH (DE) has a tech test with benchmarks. (src: dd2-benchmark-baseline-search-nov10.md)
- CodeWeavers says D3DMetal 2.0 added DD2 compatibility. (src: dd2-benchmark-baseline-search-nov10.md)

## Superseded
- (none yet)

## Sources
- Parent: [[dragons-dogma-2]]
Related: [[crossover]] [[d3dmetal]] [[dragons-dogma-2]] [[dxmt]] [[metalsharp]] [[mullion]] [[notproton]]
