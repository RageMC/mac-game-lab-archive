---
type: tool
title: CrossOver / CrossOver Preview
aliases: ["crossover", "cx 2", "cxpreview"]
tools: ["d3dmetal", "dxmt", "kosmickrisp", "moltenvk", "mullion", "notproton", "rosetta"]
games: []
status: partial
updated: 2026-11-26
sources: ["knowledge/crossover27-32bit-audit.md", "knowledge/notproton.md", "knowledge/crossover26-baseline.md", "knowledge/upscaling-fsr4.md", "knowledge/crossover27-arm64-opengl-misc.md", "knowledge/d3dmetal-crossover.md", "knowledge/free-repro-candidates.md", "knowledge/d3dmetal-probes-oct29.md", "knowledge/wine-mf-video-white-screen.md", "cellar-steam-launch-fixes.md", "cider-research-docs-sep2026.md", "core-keeper-save-fix.md", "cs2-repro.md", "cx-launch-contract-decanter.md", "cx26-1-unity-mouse-and-wrappers.md", "frame-generation-mac.md", "kosmickrisp-feature-gaps-oct29.md", "lowalloc-zerobits-test-oct29.md", "macos27-steam-pcblist-transport-error.md", "new-wrappers-oct31-2026.md", "rdr2-mac-framegen.md", "steam-ui-prefix-winemac-oct29z.md", "ubisoft-connect-libcef-and-rpm-shim.md", "uncork-cs2-mouse-pacing.md", "wine-gstreamer-plugin-path-and-hotpatch.md", "wine-macos-rosetta-perf-fixes-fh2.md", "wine-vm-placement-overlay-oct29.md", "wine11-engine-reserve-loader.md", "wow64-rawinput-devicelist-bug.md", "notproton-overlay-design-nov08.md", "lab/2054970/APPROACHES.md", "lab/2054970/SWARM.md", "lab/2054970/RESEARCH.md", "inbox/SWARM-SELF.md", "mods-on-mac.md", "fex-lto-build-test-nov10.md", "dxmt.md", "oversee-sweep-starvation-nov10.md", "upscalers-on-mac.md", "lab/526870/SWARM.md", "vortex-wine-mac-leads-nov11.md", "soju-eval-nov11.md", "lab/1771300/SWARM.md", "lab/1771300/RESEARCH.md", "everything-bottle.md", "inbox/SPEEDUP-VERIFIED.md", "lab/2322010/RESEARCH.md", "lab/2322010/SWARM.md", "gowr-showeula-nolaunch-nov13.md", "lab/2322010/APPROACHES.md", "oversee-findings-nov13-0720.md", "wine-macos-ip-recvtos-steamnet.md", "anno117-ubisoft-mac-nov17.md", "mullion-wukong-nan-bridgeplay-gamemode-nov17.md", "enfusion-dxgi-fix-and-cx26-forum-nov17.md", "enfusion-dxgi-fix-nov17.md", "qpc-fex-32bit-check-nov17.md", "winegrid-eval-nov17.md", "research-round-nov17-worker.md", "mac-wine-discovery-nov17.md", "vapor-wow-darwin-check-nov17.md", "wows-darwin-check-blocked-nov17.md", "swingby-patches-decanter-rules-nov17.md", "INDEX.md", "vkd3d-crossover-and-detroit-fixes-nov17.md", "shader-cache-warmers.md", "jwe3-d3dmetal4-heap-nov17.md", "starrupture-supermarket-mac-nov17.md", "mac-wine-new-projects-nov20.md", "rosetta-timeline-cx-arm64-nov20.md", "gptk4-mac-benchmarks-nov20.md", "watch-macgamefix-gow-nov20.md", "wrapper-runtime-pins-nov20.md", "m1max-comparison-class-nov20.md", "wine-mr6866-check-nov20.md", "gptk4-graft-and-winemac-mrs-nov21.md", "lightscale-elite-mac-nov21.md", "elite-lightscale-prep-nov24.md", "mac-wine-finds-nov24.md", "watch-recheck-nov24.md"]
---
# CrossOver / CrossOver Preview

## Current
Subtopic pages (moved verbatim, sources unchanged):
- Older current facts and extra sources moved to [[crossover-archive]] (src: knowledge/wiki/crossover-archive.md)
- Mullion compiles shaders in background workers, skipping pending draws to prevent frame drops during compilation. (src: inbox/SPEEDUP-VERIFIED.md)
- Profile M1 Max with Apple PMU counters pinned to core type (perf stat -e apple_firestorm_pmu/... on big cores) for meaningful IPC numbers; Firestorm ~1.6 IPC vs Icestorm ~1 IPC. (src: inbox/SPEEDUP-VERIFIED.md)
- AGX GPU exposes separate TA (vertex), 3D (fragment), and CP (compute) firmware queues; submitting independent work to different queues enables true concurrent execution. (src: inbox/SPEEDUP-VERIFIED.md)
- Older facts and superseded claims moved to [[crossover-archive-5]] (src: knowledge/wiki/crossover-archive-5.md)
- M2 Pro + CrossOver + GPTK 2.0 beta + D3DMetal + MSync runs Black Myth Wukong at low quality through chapter 1 on an M-series Mac; D3DMetal + MSync are the key settings for this demanding UE5 game (src: inbox/SPEEDUP-VERIFIED.md)
- Non-AAA Windows titles run well on M1 Max via CrossOver or Parallels per anecdotal HN report 2026-11-24 (src: inbox/SPEEDUP-VERIFIED.md)
- ARC Raiders CrossOver installer from https://github.com/zzoko/arc-raiders-macos-compatibility  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- Enable  in CrossOver advanced settings via the CX_GRAPHICS_BACKEND environment variable to activate the DLSS-to-MetalFX injector without manual DLL swaps. "DLSS - Enable DLSS powered by MetalFX." (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- Spoof GPU identity in D3DMetal by setting D3DM_VENDOR_ID, D3DM_DEVICE_ID, and D3DM_DEVICE_DESCRIPTION environment variables at bottle launch to ensure games receive consistent hardware reporting.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- Record MTLDevice information (name, registryID, and unified-memory status) in the Metal renderer to resolve  diagnostic errors and improve CI self-test accuracy. "Fix: macOS: record the MTLDevice in use (name, whether it's low-power/integrated or discrete, unified memory or Apple silicon, registryID as the id) and MTLCopyAllDevices for 'GPUs found'." (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- Enable async DXVK and esync in Wine/CrossOver (verified 2026-11-25 05:01); async DXVK improves command buffer handling for Apple Silicon, esync reduces threading overhead, together improving fps in many Windows games under Wine/CrossOver on M1 Max (src: inbox/SPEEDUP-VERIFIED.md)
- ESync is an advanced setting in CrossOver (Eventfd-based synchronization) that can reduce synchronization overhead in many Windows games, leading to smoother performance; some applications run better with it, some show no difference, and some are broken by it — in which case MSync (Mach semaphore-based) should be tried as fallback (verified 2026-11-25 08:33) (src: inbox/SPEEDUP-VERIFIED.md)
- Adopt KosmicKrisp (Mesa's conformant Vulkan 1.4 driver on Metal) alongside DXMT and D3DMetal to address D3D9/D3D10 performance penalties and compatibility gaps.  (src: inbox/SWARM-SELF.md) (src: inbox/SWARM-SELF.md)
- In NotProton/CrossOver, use the Rosetta version for games requiring D3DMetal, and use the FEX (Apple Silicon) version for games using DXMT.  (src: inbox/SWARM-SELF.md) (src: inbox/SWARM-SELF.md)
- DXMT 0.80 is the preferred D3D11 backend when it outperforms D3DMetal.  (src: inbox/SWARM-SELF.md) (src: inbox/SWARM-SELF.md)
- D3DMetal.framework must be sourced from the Game Porting Toolkit and not redistributed.  (src: inbox/SWARM-SELF.md) (src: inbox/SWARM-SELF.md)
- MoltenVK 1.4.2 with MVK_CONFIG_VK_SEMAPHORE_SUPPORT_STYLE=2 fixes DX12 freezes in Wine games by enabling proper cross-queue semaphore support (src: inbox/SPEEDUP-VERIFIED.md)
- Yxanu's black-flag-resynced-crossover launcher script configures CrossOver to use D3DMetal with Rosetta AVX, disables MetalFX path, and advertises Rosetta AVX for the process, leveraging Apple GPTK 4.0 beta 3 on M1 Max (src: inbox/SPEEDUP-VERIFIED.md)
- DXVK over MoltenVK via CrossOver runs Witcher 3, Sekiro and Dark Souls solidly on an M1 MacBook Air. (src: inbox/SPEEDUP-VERIFIED.md)
- Geometry shaders break on MoltenVK, causing issues in Outer Wilds. (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- Superseded claims moved to [[crossover-archive]] (src: knowledge/wiki/crossover-archive.md)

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
- anno117-ubisoft-mac-nov17.md
- mullion-wukong-nan-bridgeplay-gamemode-nov17.md
- enfusion-dxgi-fix-and-cx26-forum-nov17.md
- enfusion-dxgi-fix-nov17.md
- qpc-fex-32bit-check-nov17.md
- winegrid-eval-nov17.md
- research-round-nov17-worker.md
- mac-wine-discovery-nov17.md
See also: [[everything-bottle-port]]
See also: [[god-of-war-ragnarok-no-launch-root-cause-steam-showeula]]
See also: [[macos-26-27-prefix-init-hang-and-d3dmetal-occlusion-lab-stat]]
See also: [[oversee-2026-11-13-lane-order-and-idle-local-hunt]]
- vapor-wow-darwin-check-nov17.md
- wows-darwin-check-blocked-nov17.md
- swingby-patches-decanter-rules-nov17.md
- INDEX.md
- vkd3d-crossover-and-detroit-fixes-nov17.md
- shader-cache-warmers.md
- jwe3-d3dmetal4-heap-nov17.md
- starrupture-supermarket-mac-nov17.md
See also: [[distiller-gamehub-recipes-vs-our-list-0x3008-status]]
See also: [[nvmac-review-fallout-nv-on-mac]]
- mac-wine-new-projects-nov20.md
- rosetta-timeline-cx-arm64-nov20.md
- gptk4-mac-benchmarks-nov20.md
- watch-macgamefix-gow-nov20.md
- wrapper-runtime-pins-nov20.md
- m1max-comparison-class-nov20.md
- wine-mr6866-check-nov20.md
- gptk4-graft-and-winemac-mrs-nov21.md
- lightscale-elite-mac-nov21.md
See also: [[crossover-backend-and-fex-memory-ordering-verification]]
- elite-lightscale-prep-nov24.md
- mac-wine-finds-nov24.md
- watch-recheck-nov24.md
Related: [[d3dmetal]] [[dxmt]] [[kosmickrisp]] [[moltenvk]] [[mullion]] [[notproton]] [[rosetta]]
