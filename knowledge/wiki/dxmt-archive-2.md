---
type: tool
title: "Archive 2 of dxmt (superseded and overflow)"
aliases: []
tools: ["crossover", "d3dmetal", "dxmt", "kosmickrisp", "moltenvk", "mullion", "rosetta"]
games: []
status: partial
updated: 2026-11-20
sources: ["mac-recompile-and-dxmt-forks-nov17.md", "satisfactory-moltenvk-porting-kit-nov17.md", "crossfree-mach9-launcher-nov17.md", "crossfree-mach9-rules-mined-nov17.md", "arclume-macrunner-nov17.md", "https://github.com/g-cqd/GameHub", "gamehub-distiller-gta4-nov17.md", "distiller-gamehub-recipes-nov17.md", "https://github.com/talhabalaj/pufflet/issues/28", "inbox/SPEEDUP-VERIFIED.md", "https://github.com/fladnaG86/FH2-Port-AppleSilicon/issues/12", "nvmac-x87sidecar-metalfx-nov20.md", "knowledge/wiki/dxmt-archive-2.md", "research-mac-repos-nov20.md"]
---
# "Archive 2 of dxmt (superseded and overflow)"

## Current
- SoulCalibur VI has a game‑specific DXMT fork based on Mullion that adds a dinput8.dll hook (sc6vrr.ini), tessellation/frame tooling, Game Mode toggles and a dxmt‑swap.sh script, targeting CrossOver Preview.  (src: mac-recompile-and-dxmt-forks-nov17.md) (src: mac-recompile-and-dxmt-forks-nov17.md)
- The SoulCalibur VI DXMT fork leaves open which of its fixes are generic DXMT improvements versus SC6‑only workarounds.  (src: mac-recompile-and-dxmt-forks-nov17.md) (src: mac-recompile-and-dxmt-forks-nov17.md)
- Satisfactory (UE5.6) on MoltenVK fails vkCreateImage due to Metal refusing BC->RGBA32Uint/RG32Uint for RVT images, resulting in a black 3D menu scene at ~8-9 fps on M4. (src: satisfactory-moltenvk-porting-kit-nov17.md)
- The Vulkan layer  (via VK_INSTANCE_LAYERS + VK_ADD_LAYER_PATH) and MVK_CONFIG_LOG_LEVEL=2 are useful for diagnosing refused image creation in MoltenVK. "Tooling worth copying: Vulkan layer  logging refused images (VK_INSTANCE_LAYERS + VK_ADD_LAYER_PATH), MVK_CONFIG_LOG_LEVEL=2." (src: satisfactory-moltenvk-porting-kit-nov17.md)
- VRChat on FX Steam Launcher works on M5/macOS 27.2 via DXMT. (src: satisfactory-moltenvk-porting-kit-nov17.md)
- crossfree (LitHaxor, MIT, macOS 26.4+) wraps athei/mach9's signed arm64 Wine; FEX does x86/x64->arm64 (no Rosetta). Graphics: DXMT (D3D10/11), vkd3d-proton (D3D12, KosmicKrisp/MoltenVK), mtld3d (D3D9->Metal; DXMT/D3DMetal have no D3D9). (src: crossfree-mach9-launcher-nov17.md)
- In crossfree, per-game rules consist of exe + d3d9 backend + dxgi + env entries; the launcher refuses env vars that duplicate settings it owns (e.g. WINEDLLOVERRIDES). (src: crossfree-mach9-launcher-nov17.md)
- mach9 compatibility database may hold additional per-game rules worth mining for DXMT configuration. (src: crossfree-mach9-launcher-nov17.md)
- mach9 sets the global default DXGI backend to DXMT, so DXMT is used unless overridden (src: crossfree-mach9-rules-mined-nov17.md)
- mach9's global default for D3D9 translation is mtld3d, not wined3d (src: crossfree-mach9-rules-mined-nov17.md)
- mach9 forces NX (non‑executable) on all 32‑bit processes to avoid W^X issues, which can affect DXMT memory handling (src: crossfree-mach9-rules-mined-nov17.md)
- "Arclume (github.com/PigeonMuyz/Arclume 2.1): launcher with per-app pinned runtime manifest (D3DMetal 4 Beta 3, DXMT 0.80, DXVK, msync, Metal HUD)." (src: arclume-macrunner-nov17.md)
- enables DXMT MetalFX spatial upscale (factor 1<f<=2) "<game> --metalfx 1.5" (src: https://github.com/g-cqd/GameHub) (src: gamehub-distiller-gta4-nov17.md)
- DXMT is used in g-cqd/GameHub unless overridden, with a Wine fork + DXMT (D3D10/11) + mtld3d (Rust D3D8/9->Metal) + x87sidecar (ARM64 x87 translation under Rosetta) + MoltenVK  (src: https://github.com/g-cqd/GameHub) (src: gamehub-distiller-gta4-nov17.md)
- Setting d3d11.sampleNaNToZero=True fixes black effects (src: distiller-gamehub-recipes-nov17.md)
- Disabling FMA with defuseFma=False is recommended (src: distiller-gamehub-recipes-nov17.md)
- Enabling preciseDivide=True resolves itrproj pixel‑shader link failures (src: distiller-gamehub-recipes-nov17.md)
- Increase DXGI device memory limit with dxgi.maxDeviceMemory=4096 (src: distiller-gamehub-recipes-nov17.md)
- DXMT cannot read a Windows‑style path in DXMT_CONFIG_FILE; use a Unix path instead (src: distiller-gamehub-recipes-nov17.md)
- Enable MetalFX spatial upscaling via DXMT_METALFX_SPATIAL_SWAPCHAIN=1 and set factor with d3d11.metalSpatialUpscaleFactor (src: distiller-gamehub-recipes-nov17.md)
- CrossOver 26 supports bottle-wide selection of Auto/DXMT/D3DMetal/DXVK/Wine and DLSS powered by MetalFX for DXMT/D3DMetal.  (src: https://github.com/talhabalaj/pufflet/issues/28) (src: inbox/SPEEDUP-VERIFIED.md)
- Reducing CPU overhead for memory synchronization under Rosetta can be achieved by replacing NtFlushProcessWriteBuffers with a page-protection-based flush.  (src: https://github.com/fladnaG86/FH2-Port-AppleSilicon/issues/12) (src: inbox/SPEEDUP-VERIFIED.md)
- DXMT runs natively on Proton 11.0 (ARM64) per a contributor who tested it locally.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- A dedicated Wine + DXMT/Metal build for EverQuest Legends runs natively on Apple Silicon via the osxeql-qol project.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- Uncork streamlines Wine/DXMT/DXVK configuration and automates Steam launch for Windows games on Apple Silicon Macs. (src: inbox/SPEEDUP-VERIFIED.md)
- exe-metal replaces the heavy D3DMetal/DXMT binaries with a lean, auto‑selected renderer, reducing GPU overhead. (src: inbox/SPEEDUP-VERIFIED.md)
- macos-wine-steam provides a one‑click automated Wine + DXMT setup for Windows Steam games on Apple Silicon Macs  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- x87sidecar can be injected without rebuilding Wine by replacing wine64 with a wrapper that launches listed exes under  "wine64 replaced by wrapper that launches listed exes under " (src: nvmac-x87sidecar-metalfx-nov20.md)
- x87sidecar hooks Rosetta's translator (athei/x87sidecar) without needing to rebuild Wine (src: nvmac-x87sidecar-metalfx-nov20.md)
- Enabling DEP at load via NtSetInformationProcess reduces menu load time from minutes to ~40 seconds for exes lacking the DEP flag (src: nvmac-x87sidecar-metalfx-nov20.md)
- Using a persistent DXMT cache can cut freezes by 94% for CS2 when DXMT is applied per‑process (src: nvmac-x87sidecar-metalfx-nov20.md)
- Older facts and superseded claims moved to [[dxmt-archive-2]] (src: knowledge/wiki/dxmt-archive-2.md)
- The x87sidecar injection replaces wine64 with a wrapper that launches listed executables under  "`wine64 replaced by wrapper that launches listed exes under ;" (src: nvmac-x87sidecar-metalfx-nov20.md)
- x87‑handshake.dylib provides the task port before Wine starts, requiring no root or SIP changes "" (src: nvmac-x87sidecar-metalfx-nov20.md)
- Patching code pages after first execution makes Rosetta ~3× slower; patch before per‑frame code runs "" (src: nvmac-x87sidecar-metalfx-nov20.md)
- Warframe achieves roughly 60 fps on Medium graphics using DXMT via the Sikarugir wrapper + CX24 Wine engine on an M4 Mac mini. (src: research-mac-repos-nov20.md)
- Fallout: New Vegas reaches 59.6‑59.9 fps at 2880×1864 high settings using x87sidecar with DXVK/MoltenVK on a MacBook Air M3. (src: research-mac-repos-nov20.md)
- Without x87sidecar, nvmac runs at about half the FPS, highlighting its importance for performance. (src: research-mac-repos-nov20.md)
- 2026‑11‑20 – Enable DXMT NVEXT () to translate NVIDIA DLSS SuperResolution to Apple MetalFX Temporal Scaler on Apple Silicon | "DLSS SuperResolution (translated to MetalFX Temporal Scaler, Apple Silicon only)" (src: inbox/SPEEDUP-VERIFIED.md)
- 2026‑11‑20 – Cellar builds per‑game bottles that select the optimal backend (D3DMetal for DX11/12, DXVK→MoltenVK for DX9/older) and Wine build via community profiles | (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- 2026‑11‑20 – Enable MetalFX via the DLSS path () to get DLSS‑G frame interpolation on Apple Silicon | "nvngx‑on‑metalfx (DLSS to MetalFX, including DLSS‑G to MetalFX frame interpolation)." (src: inbox/SPEEDUP-VERIFIED.md) - superseded 2026-11-20 by inbox/SPEEDUP-VERIFIED.md

## Sources
- Main page: [[dxmt]]
Related: [[crossover]] [[d3dmetal]] [[dxmt]] [[kosmickrisp]] [[moltenvk]] [[mullion]] [[rosetta]]
