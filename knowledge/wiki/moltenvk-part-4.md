---
type: tool
title: MoltenVK (Vulkan -> Metal) (continued: moltenvk-part-4)
aliases: ["moltenvk-part-4"]
tools: ["crossover", "d3dmetal", "dxmt", "moltenvk", "mullion", "rosetta"]
games: []
status: partial
updated: 2026-11-16
sources: ["knowledge/rosetta-bound-finals-and-pacing-oct31.md", "knowledge/kosmickrisp-vs-moltenvk-perf.md", "knowledge/kk-vs-moltenvk-enshrouded-gfxr.md", "knowledge/wine-builds-kosmickrisp.md", "knowledge/varmint-vm-eso-patcher.md", "knowledge/moltenvk.md", "knowledge/enshrouded.md", "knowledge/nectarine-engine.md", "knowledge/mullion-and-new-wrappers-oct2026d.md", "oct29-late-mvk-wine-hang.md", "oct30-utm-d3dmetal-findings.md", "underlords-1046930.md", "inbox/SPEEDUP-VERIFIED.md", "lab/2054970/SWARM.md", "watch-recheck-nov10.md", "watch-recheck-nov10b.md", "lab/2054970/APPROACHES.md", "lab/526870/SWARM.md", "lab/1771300/SWARM.md", "lab/2322010/SWARM.md", "watch-recheck-nov13b.md", "mullion-fsr3-legalize-and-ipv4opts-nov15.md", "archive/lab-junk/--help-20261115/SWARM.md", "speedup-triage-nov15-1745.md"]
---
# MoltenVK (Vulkan -> Metal) (continued: moltenvk-part-4)

## Current
- Installing dxvk and vkd3d-proton with winetricks prepares Vulkan translation stack for MoltenVK. " inside prefix" (src: lab/1771300/SWARM.md)
- Using VKD3D_CONFIG=dxr11,force_host_memory_allocator enables DXR fallback and avoids unified‑memory OOM on M1. " (DXR fallback + unified-memory workaround)" (src: lab/1771300/SWARM.md)
- MoltenVK is the only Vulkan ICD available on macOS, and VKD3D‑Proton translates DirectX 12 calls to Vulkan then to Metal. (src: lab/1771300/SWARM.md)
- DXMT has lower overhead than DXVK+MoltenVK on Apple silicon (src: lab/1771300/SWARM.md)
- "**Switch the whole backend to a standard Wine/Proton (Wine‑GE or CrossOver) build and enable DXVK (Vulkan) + MoltenVK**" (src: lab/1771300/SWARM.md)
- MoltenVK ICD on macOS Homebrew installs to  with layers in `/opt/homebrew/share/vulkan/explicit_layer.d`. "Configure MoltenVK ICD explicitly: `VK_ICD_FILENAMES=/opt/homebrew/share/vulkan/icd.d/MoltenVK_icd.json` `VK_LAYER_PATH=/opt/homebrew/share/vulkan/explicit_layer.d`" (src: lab/1771300/SWARM.md)
- Run  in the bottle and set `DXVK_HUD=fps,frametime` (or `VKD3D_HUD=...`) to verify MoltenVK translation; HUD must show non‑zero FPS and the log should contain “Successfully created … device”. "The HUD must show a non‑zero FPS/frametime, and the log file (`dxvk.log` or `vkd3d.log`) should contain “Successfully created … device”." (src: lab/1771300/SWARM.md)
- The D3DM_ENABLE_METALFX flag is ignored on arm64 Wine, causing fallback to a slower software path or D3D device creation failure.  – the Direct3D-to-Metal translation flag is being dropped on Apple Silicon; without it Wine falls back to a slower software path or may refuse to create a D3D device, leading to hangs or very low performance. (src: lab/1771300/SWARM.md)
- D3DMetal translates DirectX 12 straight to Metal with far lower overhead than DXVK + MoltenVK on Apple silicon. (src: lab/1771300/SWARM.md)
- VKD3D-Proton is the most mature DirectX 12 → Vulkan translator; MoltenVK then maps Vulkan to Metal. (src: lab/1771300/SWARM.md)
- M1 GPU lacks DXR hardware support; ray tracing shaders cause MoltenVK translation hangs or crashes. (src: lab/2322010/SWARM.md)
- Setting MOLTENVK_DEVICE_SELECT=0 targets the discrete M1 Max GPU instead of integrated or software renderers. "Set  in environment variables. Ensures MoltenVK targets the discrete M1 Max GPU instead of integrated or software renderers (src: https://github.com/KhronosGroup/MoltenVK/wiki/Troubleshooting)." (src: lab/2322010/SWARM.md)
- D3DM_ENABLE_METALFX is ignored on ARM64 Wine, disabling MetalFX upscaling/frame-generation on Apple Silicon. (src: lab/2322010/SWARM.md)
Overflow moved verbatim (compaction 2026-11-15):
- [[moltenvk-part-3]] - Part (3)
- DX12 FSR 3 compute shader can cause Apple's MTLCompilerService to abort due to an illegal instruction pattern, crashing the game. unable to legalize instruction ... <2 x s1>\" (two u32 ugt 2047 compares packed as <2 x i1> -> s16)." (src: mullion-fsr3-legalize-and-ipv4opts-nov15.md) (src: mullion-fsr3-legalize-and-ipv4opts-nov15.md)
- Override d3d11.dll with MoltenVK DLLs d3d11.dll` (or `dxgi.dll`) with the latest MoltenVK‑provided DLLs – copy the files from the MoltenVK release into `~/.wine/drive_c/windows/system32` and set `WINEDLLOVERRIDES=d3d11.dll=full;dxgi.dll=full`." (src: archive/lab-junk/--help-20261115/SWARM.md)
- DXVK_DEBUG=hang helps narrow down GPU hang location in the DXVK/MoltenVK lane (D3D9/10/11 via DXVK) when a run ends with VK_ERROR_DEVICE_LOST.  (src: https://github.com/doitsujin/dxvk/releases) (src: speedup-triage-nov15-1745.md)
- MoltenVK-based DXVK builds may lag upstream DXVK releases, so the DXVK_DEBUG=hang flag requires checking the lane's dxvk version first.  (src: inbox/SPEEDUP-VERIFIED.md) (src: speedup-triage-nov15-1745.md)
- On Apple TBDR GPU (M1 Max), vertex shading in render pass N+1 can overlap fragment shading in render pass N, a critical performance win for async compute.  (src: https://docs.vulkan.org/samples/latest/samples/performance/async_compute/README.html) (src: speedup-triage-nov15-1745.md)
- On TBDR GPU, a long fragment stage of one pass stalls the next pass unless the translation layer submits on multiple queues or uses queue priorities; an fps drop with low CPU time and no FEX/Rosetta hotspot indicates this GPU bottleneck.  (src: inbox/SPEEDUP-VERIFIED.md) (src: speedup-triage-nov15-1745.md)
- Keeping Metal's system shader cache warm between test runs dramatically reduces shader compile time, cutting it from ~683 s to ~24 s. (src: inbox/SPEEDUP-VERIFIED.md)
- MoltenVK VkPipelineCache files store MSL source, not compiled code, and actually add ~1 s to loading with zero cache hits. (src: inbox/SPEEDUP-VERIFIED.md)
- Building MoltenVK with MVK_USE_METAL_PRIVATE_API=1 enables access to private Metal APIs for faster code paths. (src: inbox/SPEEDUP-VERIFIED.md)
- VK_KHR_external_semaphore_fd was reverted in MoltenVK 1.4.2‑rc1 due to measurable performance regressions from using MTLSharedEvent. (src: inbox/SPEEDUP-VERIFIED.md)
- For modern DX11/DX12 games (>2012) use the D3DMetal backend, not the DXVK→MoltenVK chain: D3DMetal translates DirectX headers directly to Metal and skips the Vulkan translation overhead. (src: inbox/SPEEDUP-VERIFIED.md)
- Upgrade the bottle's DXVK and MoltenVK to current community builds (Gcenx's mac-async DXVK + patched libMoltenVK.dylib) for dramatic performance effect on games like God of War (2018), The Witcher 3, and Star Wars: Battlefront II. (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- (none yet)

## Sources
- knowledge/rosetta-bound-finals-and-pacing-oct31.md
- knowledge/kosmickrisp-vs-moltenvk-perf.md
- knowledge/kk-vs-moltenvk-enshrouded-gfxr.md
- knowledge/wine-builds-kosmickrisp.md
- knowledge/varmint-vm-eso-patcher.md
- knowledge/moltenvk.md
- knowledge/enshrouded.md
- knowledge/nectarine-engine.md
- knowledge/mullion-and-new-wrappers-oct2026d.md
- oct29-late-mvk-wine-hang.md
- oct30-utm-d3dmetal-findings.md
- underlords-1046930.md
- inbox/SPEEDUP-VERIFIED.md
- lab/2054970/SWARM.md
- watch-recheck-nov10.md
- watch-recheck-nov10b.md
- lab/2054970/APPROACHES.md
- lab/526870/SWARM.md
- lab/1771300/SWARM.md
- lab/2322010/SWARM.md
- watch-recheck-nov13b.md
- mullion-fsr3-legalize-and-ipv4opts-nov15.md
- archive/lab-junk/--help-20261115/SWARM.md
- speedup-triage-nov15-1745.md
Related: [[crossover]] [[d3dmetal]] [[dxmt]] [[moltenvk]] [[mullion]] [[rosetta]] [[shader-compile]]
