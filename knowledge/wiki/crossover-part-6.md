---
type: tool
title: CrossOver / CrossOver Preview (continued: crossover-part-6)
aliases: ["crossover-part-6"]
tools: ["crossover", "d3dmetal", "dxmt", "moltenvk", "notproton"]
games: []
status: partial
updated: 2026-11-16
sources: ["knowledge/crossover27-32bit-audit.md", "knowledge/notproton.md", "knowledge/crossover26-baseline.md", "knowledge/upscaling-fsr4.md", "knowledge/crossover27-arm64-opengl-misc.md", "knowledge/d3dmetal-crossover.md", "knowledge/free-repro-candidates.md", "knowledge/d3dmetal-probes-oct29.md", "knowledge/wine-mf-video-white-screen.md", "cellar-steam-launch-fixes.md", "cider-research-docs-sep2026.md", "core-keeper-save-fix.md", "cs2-repro.md", "cx-launch-contract-decanter.md", "cx26-1-unity-mouse-and-wrappers.md", "frame-generation-mac.md", "kosmickrisp-feature-gaps-oct29.md", "lowalloc-zerobits-test-oct29.md", "macos27-steam-pcblist-transport-error.md", "new-wrappers-oct31-2026.md", "rdr2-mac-framegen.md", "steam-ui-prefix-winemac-oct29z.md", "ubisoft-connect-libcef-and-rpm-shim.md", "uncork-cs2-mouse-pacing.md", "wine-gstreamer-plugin-path-and-hotpatch.md", "wine-macos-rosetta-perf-fixes-fh2.md", "wine-vm-placement-overlay-oct29.md", "wine11-engine-reserve-loader.md", "wow64-rawinput-devicelist-bug.md", "notproton-overlay-design-nov08.md", "lab/2054970/APPROACHES.md", "lab/2054970/SWARM.md", "lab/2054970/RESEARCH.md", "inbox/SWARM-SELF.md", "mods-on-mac.md", "fex-lto-build-test-nov10.md", "dxmt.md", "oversee-sweep-starvation-nov10.md", "upscalers-on-mac.md", "lab/526870/SWARM.md", "vortex-wine-mac-leads-nov11.md", "soju-eval-nov11.md", "lab/1771300/SWARM.md", "lab/1771300/RESEARCH.md", "everything-bottle.md", "inbox/SPEEDUP-VERIFIED.md", "lab/2322010/RESEARCH.md", "lab/2322010/SWARM.md", "gowr-showeula-nolaunch-nov13.md", "lab/2322010/APPROACHES.md", "oversee-findings-nov13-0720.md", "wine-macos-ip-recvtos-steamnet.md"]
---
# CrossOver / CrossOver Preview (continued: crossover-part-6)

## Current
- CrossOver 26 documents separate DXMT (D3D11), DXVK (D3D10/11) and D3DMetal (D3D11/12) backends. Auto selects by game. Performance comparisons require a matched game, settings and hardware. (src: https://support.codeweavers.com/en_US/advanced-settings-in-crossover-mac-26)
- Rebuilding Vortex shortcut to run via cscript (adds nxm://) and setting bottle Graphics to Wine MSYNC resolves blank UI on CrossOver 26.0/macOS 26.3. (src: vortex-wine-mac-leads-nov11.md)
- Vortex on CrossOver does not require WebView2. (src: mods-on-mac.md)
- CrossOver listed as an alternative in Soju's README (2026-11-11) (src: soju-eval-nov11.md)
- CrossOver 26.1 receives a  rating for Kingdom Come: Deliverance II "Runs Great" rating for KCD2 (src: lab/1771300/RESEARCH.md)
- Switch to a DXVK‑based Vulkan backend on M1 by setting PROTON_NO_DXMT=1 PROTON_USE_DXVK=1 (and optionally DXVK_HUD) and exporting MoltenVK’s ICD JSON. (src: lab/1771300/SWARM.md)
- Use CrossOver 24+ (or the latest Wine‑GE) instead of the notproton‑fex wrapper; it bundles D3DMetal/DXMT and proven DXVK/VKD3D paths for macOS. (src: lab/1771300/SWARM.md)
- CrossOver 26.3 (engine x64‑crossover26.3‑r29) with D3DMetal 4 provides a DX12 renderer path on Apple Silicon.  (src: lab/1771300/SWARM.md) (src: lab/1771300/SWARM.md)
- Using DXVK backend (mode dxvk) with CrossOver 26.3 engine x64‑crossover26.3‑r29 (D3DMetal 4) yields perfect performance (rating 5) for Kingdom Come: Deliverance II.  (src: lab/1771300/SWARM.md) (src: lab/1771300/SWARM.md)
- M1 Max (64 GB) should perform at least as well as the M2 (D3DMetal 3, grass flicker) and likely approaches M2 Ultra performance (D3DMetal 4, perfect).  (src: lab/1771300/SWARM.md) (src: lab/1771300/SWARM.md)
- Set env vars sync=msync, winver=win10, dpi=96, dxvkAsync=true, frameGen=off for optimal performance. (src: lab/1771300/RESEARCH.md)
- For M2 reports, use env vars mode d3dmetal, sync msync, win10, scale 96 dpi, and dxvk.conf settings as listed. (src: lab/1771300/RESEARCH.md)
Overflow moved verbatim (compaction 2026-11-15):
- [[crossover-part-5]] - Part (5)
- CrossOver 27 launched on 2026-06-11 and dropped support for Intel and 32-bit bottles (src: wine-macos-ip-recvtos-steamnet.md)
- OpenGL games under CrossOver require FORWARD_COMPATIBLE flag for GL 3.2+ core contexts on macOS (src: wine-macos-ip-recvtos-steamnet.md)
- Apple GLSL rejects texture2D in GLSL 3.30 code and crashes on global-scope function-call initialisers (src: wine-macos-ip-recvtos-steamnet.md)
- RDR2 on M4 Pro 24GB via DXMT/MoltenVK suffers memory growth from 11 to 20 GB causing severe stutter (src: wine-macos-ip-recvtos-steamnet.md)
- Upgrading a bottle’s DXVK and MoltenVK to the latest community builds (Gcenx’s mac‑async DXVK and patched libMoltenVK.dylib) dramatically improves performance in titles such as God of War (2018), The Witcher 3, and Star Wars: Battlefront II. (src: inbox/SPEEDUP-VERIFIED.md)
- Enabling a DLSS→MetalFX bridge by adding  and `WINEMSYNC=1` to cxbottle.conf and placing the MetalFX‑bridged `nvngx.dll`/`nvapi64.dll` in the bottle’s windows/system32 provides a DLSS‑class upscaler on D3DMetal at no cost. "which emulates NVIDIA DLSS with MetalFX" (src: inbox/SPEEDUP-VERIFIED.md)
- Replacing CrossOver’s bundled D3DMetal 3.0 with D3DMetal 4 (GPTK 4) by swapping the  and `apple_gptk/wine` directories fixes UE 5.6 DX12 crashes and unlocks feature level 12_2, shader model 6.6, and binding tier 3. "Verified 2026-08-23 on an M5 Max — multiple clean sessions, D3D12 feature level 12_2, shader model 6.6, resource binding tier 3." (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- Enable DXMT backend by setting DXMT_ENABLE=1 and DXMT_BACKEND=d3dmetal (or PROTON_USE_DXMT=1 PROTON_NO_DXVK=1) in launch options. DXMT_ENABLE=1` and `DXMT_BACKEND=d3dmetal` (or set `PROTON_USE_DXMT=1 PROTON_NO_DXVK=1` in the launch options)." (src: lab/1771300/SWARM.md)
- For modern DX11/DX12 games (>2012) use the D3DMetal backend instead of the DXVK→MoltenVK chain, as it removes the DX→Vulkan→Metal translation layer and cuts CPU/GPU overhead. (src: inbox/SPEEDUP-VERIFIED.md)
- (none yet)

## Sources
- knowledge/crossover27-32bit-audit.md
- knowledge/notproton.md
- knowledge/crossover26-baseline.md
- knowledge/upscaling-fsr4.md
- knowledge/crossover27-arm64-opengl-misc.md
- knowledge/d3dmetal-crossover.md
- knowledge/free-repro-candidates.md
- knowledge/d3dmetal-probes-oct29.md
- knowledge/wine-mf-video-white-screen.md
- cellar-steam-launch-fixes.md
- cider-research-docs-sep2026.md
- core-keeper-save-fix.md
- cs2-repro.md
- cx-launch-contract-decanter.md
- cx26-1-unity-mouse-and-wrappers.md
- frame-generation-mac.md
- kosmickrisp-feature-gaps-oct29.md
- lowalloc-zerobits-test-oct29.md
- macos27-steam-pcblist-transport-error.md
- new-wrappers-oct31-2026.md
- rdr2-mac-framegen.md
- steam-ui-prefix-winemac-oct29z.md
- ubisoft-connect-libcef-and-rpm-shim.md
- uncork-cs2-mouse-pacing.md
- wine-gstreamer-plugin-path-and-hotpatch.md
- wine-macos-rosetta-perf-fixes-fh2.md
- wine-vm-placement-overlay-oct29.md
- wine11-engine-reserve-loader.md
- wow64-rawinput-devicelist-bug.md
- notproton-overlay-design-nov08.md
- lab/2054970/APPROACHES.md
- lab/2054970/SWARM.md
- lab/2054970/RESEARCH.md
- inbox/SWARM-SELF.md
- mods-on-mac.md
- fex-lto-build-test-nov10.md
- dxmt.md
- oversee-sweep-starvation-nov10.md
- upscalers-on-mac.md
- lab/526870/SWARM.md
- vortex-wine-mac-leads-nov11.md
- soju-eval-nov11.md
- lab/1771300/SWARM.md
- lab/1771300/RESEARCH.md
- everything-bottle.md
- inbox/SPEEDUP-VERIFIED.md
- lab/2322010/RESEARCH.md
- lab/2322010/SWARM.md
- gowr-showeula-nolaunch-nov13.md
- lab/2322010/APPROACHES.md
- oversee-findings-nov13-0720.md
- wine-macos-ip-recvtos-steamnet.md
Related: [[crossover]] [[d3dmetal]] [[dxmt]] [[moltenvk]] [[notproton]]
