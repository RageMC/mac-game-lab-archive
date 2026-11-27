---
type: tool
title: "Archive 1 of crossover (superseded and overflow)"
aliases: []
tools: ["crossover-part", "crossover", "d3dmetal", "dxmt", "kosmickrisp", "mullion", "notproton", "rosetta"]
games: []
status: partial
updated: 2026-11-17
sources: ["knowledge/crossover27-32bit-audit.md", "knowledge/notproton.md", "knowledge/crossover26-baseline.md", "knowledge/upscaling-fsr4.md", "knowledge/crossover27-arm64-opengl-misc.md", "knowledge/d3dmetal-crossover.md", "knowledge/free-repro-candidates.md", "knowledge/d3dmetal-probes-oct29.md", "knowledge/wine-mf-video-white-screen.md", "cellar-steam-launch-fixes.md", "cider-research-docs-sep2026.md", "core-keeper-save-fix.md", "cs2-repro.md", "cx-launch-contract-decanter.md", "cx26-1-unity-mouse-and-wrappers.md", "frame-generation-mac.md", "kosmickrisp-feature-gaps-oct29.md", "lowalloc-zerobits-test-oct29.md", "macos27-steam-pcblist-transport-error.md", "new-wrappers-oct31-2026.md", "rdr2-mac-framegen.md", "steam-ui-prefix-winemac-oct29z.md", "ubisoft-connect-libcef-and-rpm-shim.md", "uncork-cs2-mouse-pacing.md", "wine-gstreamer-plugin-path-and-hotpatch.md", "wine-macos-rosetta-perf-fixes-fh2.md", "wine-vm-placement-overlay-oct29.md", "wine11-engine-reserve-loader.md", "wow64-rawinput-devicelist-bug.md", "notproton-overlay-design-nov08.md", "lab/2054970/APPROACHES.md", "lab/2054970/SWARM.md", "lab/2054970/RESEARCH.md", "inbox/SWARM-SELF.md", "mods-on-mac.md", "fex-lto-build-test-nov10.md", "dxmt.md", "oversee-sweep-starvation-nov10.md", "upscalers-on-mac.md", "lab/526870/SWARM.md", "vortex-wine-mac-leads-nov11.md", "soju-eval-nov11.md", "lab/1771300/SWARM.md", "lab/1771300/RESEARCH.md", "everything-bottle.md", "inbox/SPEEDUP-VERIFIED.md", "lab/2322010/RESEARCH.md", "lab/2322010/SWARM.md", "gowr-showeula-nolaunch-nov13.md", "lab/2322010/APPROACHES.md", "oversee-findings-nov13-0720.md", "wine-macos-ip-recvtos-steamnet.md", "anno117-ubisoft-mac-nov17.md", "mullion-wukong-nan-bridgeplay-gamemode-nov17.md", "enfusion-dxgi-fix-and-cx26-forum-nov17.md", "enfusion-dxgi-fix-nov17.md", "qpc-fex-32bit-check-nov17.md", "winegrid-eval-nov17.md", "research-round-nov17-worker.md", "mac-wine-discovery-nov17.md", "vapor-wow-darwin-check-nov17.md"]
---
# "Archive 1 of crossover (superseded and overflow)"

## Current
- MH Wilds experiences a title‑screen crash on CrossOver 26.1, as reported on the CodeWeavers forum. (src: enfusion-dxgi-fix-and-cx26-forum-nov17.md)
- 007 First Light startup crash on CrossOver 26.1 is resolved by swapping in the GPTK 4.0 beta D3DMetal via CXPatcher (unofficial). (src: enfusion-dxgi-fix-and-cx26-forum-nov17.md)
- Enfusion DXGI proxy (vec715) fixes  errors by wrapping IDXGIOutput::GetDisplayModeList() to support DXGI_FORMAT_R16G16B16A16_FLOAT. "DXGI proxy DLL wrapping D3DMetal's IDXGIOutput::GetDisplayModeList(), which returns 0 modes for DXGI_FORMAT_R16G16B16A16_FLOAT (format 11). Enfusion then fails with 'Couldn't build device list for any adapter'." (src: enfusion-dxgi-fix-nov17.md) (src: enfusion-dxgi-fix-nov17.md)
- The Enfusion DXGI proxy logs activity to a file named dxgi_hook.log in the game directory.  (src: enfusion-dxgi-fix-nov17.md) (src: enfusion-dxgi-fix-nov17.md)
- Community reports suggest the Enfusion DXGI proxy fixes enumeration, but Arma Reforger may still crash on the first render frame under D3DMetal due to a separate vertex-offset bug.  (src: enfusion-dxgi-fix-nov17.md) (src: enfusion-dxgi-fix-nov17.md)
- 32-bit games run under the NotProton FEX runner (CrossOver‑27.0.0.41073‑fex) report QueryPerformanceCounter = 0, indicating a timing bug. (src: qpc-fex-32bit-check-nov17.md)
- The QPC = 0 bug is caused by a Wine write‑protect fault (fixed in Wine PR #53) and a missing fault‑resume point in FEX (fixed in FEX PR #52). (src: qpc-fex-32bit-check-nov17.md)
- winegrid can be installed into the CrossOver bundle at  as described in the repo’s install script. "`install.sh installs into ." (winegrid-eval-nov17.md) (src: winegrid-eval-nov17.md)
- Arma Reforger on CrossOver/D3DMetal requires both a DXGI mode list fix and a vertex-offset fix to resolve rendering crashes.  (src: research-round-nov17-worker.md) (src: research-round-nov17-worker.md)
- Manual GPTK 3.0 + MetalFX DLSS swaps are obsolete in CrossOver 26.0 and later.  (src: research-round-nov17-worker.md) (src: research-round-nov17-worker.md)
- KosmicKrisp provides Vulkan 1.4 conformance via Mesa, requiring Metal 4 on Apple Silicon. (src: mac-wine-discovery-nov17.md)
- Highball engine rules: Wine 10 r30 auto‑moves, Wine 11 environments require manual selection (r33, or r32 for D3DMetal 4 on macOS 27). (src: mac-wine-discovery-nov17.md)
- [[crossover-part]] - Part
- [[crossover-part-2]] - Part (2)
- [[crossover-part-3]] - Part (3)
- [[crossover-part-4]] - Part (4)
- DXMT translation in CrossOver stops at D3D11 and cannot run DirectX 12‑only games such as Kingdom Come: Deliverance II (src: lab/1771300/RESEARCH.md)
- Vortex 1.16.7 runs in a CrossOver 26.0 bottle on Apple Silicon (macOS 26.3) (src: mods-on-mac.md)
- Blank‑window issue in Vortex under CrossOver is fixed by launching with specific flags Vortex.exe --no-sandbox --disable-gpu --in-process-gpu`." (src: mods-on-mac.md)
- Vortex requires Visual C++ redistributables and the .NET Desktop Runtime installed in the CrossOver bottle (src: mods-on-mac.md)
- CrossOver updates regenerate an app’s Info.plist, so custom nxm handler entries must be reapplied after each update (src: mods-on-mac.md)
- Vortex hardlink deployment under Wine/CrossOver can misfire due to same-drive check (Z: vs C:); staging folder must be on the same bottle drive as the game (or inside Steam library path mapped to one drive letter) and APFS hardlinks should be verified through Wine. (src: mods-on-mac.md)
- MVK_*/FEX_* do not occur in crossover-27.0.0.41073-mullion (grep -RlaF; checked 2026-11-10), only in the FEX runner; DD2 runs on notproton-mullion-rosetta-41073 (build file 27.0.0.41073-mullion, flavor rosetta). (src: oversee-sweep-starvation-nov10.md)
- CrossOver 26 patches the D3DMetal binary inside CrossOver.app, preserving the original as D3DMetal.fsr4‑original. (src: upscalers-on-mac.md)
- In CrossOver 24 and 25, FSR4‑native‑macOS is installed by redirecting to a patched D3DMetal copy via D3DMetal_FRAMEWORK_PATH. (src: upscalers-on-mac.md)
- The FSR4‑native‑macOS D3DMetal hook is not notarized. (src: upscalers-on-mac.md)
- NotProton support for the FSR4‑native‑macOS hook is pending, with an open issue #12 where the author says . "NotProton support: open request (issue #12, author \"will look into it\")." (src: upscalers-on-mac.md)
- Dragon's Dogma 2 cannot use the FSR4‑native‑macOS upscaler because it requires Mullion and the hook only exists on D3DMetal. Unsupported graphics card\"), and the hook only exists on D3DMetal." (src: upscalers-on-mac.md)
- The FSR4‑native‑macOS upscaler lowers render resolution, so it does not meet the benchmark‑settings fps requirement. same benchmark settings\" fps goal." (src: upscalers-on-mac.md)
- To enable nxm links for Mod Organizer 2, add a CFBundleURLTypes nxm entry to its .app Info.plist in ~/Applications/CrossOver and run . "nxm: add `CFBundleURLTypes` nxm entry to the MO2 .app Info.plist in ~/Applications/CrossOver, run  on it" (src: mods-on-mac.md)
- BepInEx for Unity games is installed by overriding winhttp with native,builtin in the bottle’s Libraries tab. winhttp` override native,builtin in bottle Libraries tab" (src: mods-on-mac.md)
- D3DMetal 4.0b2 from Apple’s Game Porting Toolkit 4 works with CrossOver 26.3.0.39832 when launched with , delivering perfect performance. "Renderer: D3DMetal 4.0b2 (from Apple's Game Porting Toolkit 4)" (src: lab/526870/SWARM.md)
- Continued in [[crossover-part-6]].
- Ubisoft Connect (upc.exe) white window under CX‑based engine is resolved by launching with --disable-gpu --disable-gpu-compositing --in-process-gpu flags. (src: anno117-ubisoft-mac-nov17.md)
- Crash ~3 s after black fullscreen switch in Anno 117 is caused by Ubisoft cloud saves; fixing by disabling cloud sync in Ubisoft Connect and deleting savegames folder. (src: anno117-ubisoft-mac-nov17.md)

## Superseded
- Rosetta retirement is tied to macOS 27 in CX27, though this is an unverified review claim. (src: knowledge/crossover26-baseline.md) - superseded 2026-11-08 by macos27-steam-pcblist-transport-error.md
- DXMT translates DirectX12 calls directly to Metal with far less overhead than DXVK + MoltenVK, improving UE5/CryEngine titles on Apple silicon. (src: lab/1771300/SWARM.md) - superseded 2026-11-11 by lab/1771300/RESEARCH.md
- CrossOver 27 Preview includes a D3D10/11 (and experimental D3D12)‑to‑Metal translation layer via DXMT, with FSR4 hooks in winemetal.so (src: dxmt.md) - superseded 2026-11-11 by lab/1771300/RESEARCH.md
- World of Warships on CX 26.3 + DXMT fails startup due to an explicit Darwin/macOS check (unverified by lab). (src: vapor-wow-darwin-check-nov17.md) - superseded 2026-11-17 by wows-darwin-check-blocked-nov17.md

## Sources
Related: [[crossover-part]] [[crossover]] [[d3dmetal]] [[dxmt]] [[kosmickrisp]] [[mullion]] [[notproton]] [[rosetta]]
