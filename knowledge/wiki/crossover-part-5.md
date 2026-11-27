---
type: tool
title: CrossOver / CrossOver Preview: Part (5)
aliases: ["crossover-part-5"]
tools: ["crossover", "d3dmetal", "dxmt", "moltenvk", "mullion", "notproton"]
games: []
status: partial
updated: 2026-11-13
sources: ["knowledge/crossover27-32bit-audit.md", "knowledge/notproton.md", "knowledge/crossover26-baseline.md", "knowledge/upscaling-fsr4.md", "knowledge/crossover27-arm64-opengl-misc.md", "knowledge/d3dmetal-crossover.md", "knowledge/free-repro-candidates.md", "knowledge/d3dmetal-probes-oct29.md", "knowledge/wine-mf-video-white-screen.md", "cellar-steam-launch-fixes.md", "cider-research-docs-sep2026.md", "core-keeper-save-fix.md", "cs2-repro.md", "cx-launch-contract-decanter.md", "cx26-1-unity-mouse-and-wrappers.md", "frame-generation-mac.md", "kosmickrisp-feature-gaps-oct29.md", "lowalloc-zerobits-test-oct29.md", "macos27-steam-pcblist-transport-error.md", "new-wrappers-oct31-2026.md", "rdr2-mac-framegen.md", "steam-ui-prefix-winemac-oct29z.md", "ubisoft-connect-libcef-and-rpm-shim.md", "uncork-cs2-mouse-pacing.md", "wine-gstreamer-plugin-path-and-hotpatch.md", "wine-macos-rosetta-perf-fixes-fh2.md", "wine-vm-placement-overlay-oct29.md", "wine11-engine-reserve-loader.md", "wow64-rawinput-devicelist-bug.md", "notproton-overlay-design-nov08.md", "lab/2054970/APPROACHES.md", "lab/2054970/SWARM.md", "lab/2054970/RESEARCH.md", "inbox/SWARM-SELF.md", "mods-on-mac.md", "fex-lto-build-test-nov10.md", "dxmt.md", "oversee-sweep-starvation-nov10.md", "upscalers-on-mac.md", "lab/526870/SWARM.md", "vortex-wine-mac-leads-nov11.md", "soju-eval-nov11.md", "lab/1771300/SWARM.md", "lab/1771300/RESEARCH.md", "everything-bottle.md", "inbox/SPEEDUP-VERIFIED.md", "lab/2322010/RESEARCH.md", "lab/2322010/SWARM.md", "gowr-showeula-nolaunch-nov13.md", "lab/2322010/APPROACHES.md", "oversee-findings-nov13-0720.md"]
---
# CrossOver / CrossOver Preview: Part (5)

## Current
- KCD2 achieved 15–35 FPS on M1 Max with CrossOver 21 (pre‑D3DMetal), showing D3DMetal improves performance. (src: lab/1771300/RESEARCH.md)
- Vortex.app nxm:// URL type (CFBundleURLTypes + lsregister) APPLIED 2026-11-12 to ~/Applications/CrossOver/Vortex.app/Contents/Info.plist; rollback: copy Info.plist.lab-bak-20261112-015341 back + lsregister -f. (src: everything-bottle.md)
- Vortex Electron flags in nxm registry command tried, NOT durable; Vortex rewrites that key to its plain command on every start. (src: everything-bottle.md)
- Mishap: pkill -f Vortex.exe hit parallel lab Vortex task; Do not pkill by name; use the bottle's own wineserver. pkill -f Vortex.exe` also hit the parallel lab Vortex task's lab-prefix Vortex (NotProton runner); that task relaunched it. Do not pkill by name; use the bottle's own wineserver." (src: everything-bottle.md)
- Mullion runner lane, compat tool, archive-off, atomic64, dispatch-parts, ac4b287 runner skipped; Preview's winemetal.so is in CrossOver.app and using them needs patching CrossOver.app / copying CodeWeavers binaries (forbidden). (src: everything-bottle.md)
- cursor-unhide (nocursorhide.dylib) skipped; DYLD_INSERT_LIBRARIES may be stripped by hardened Preview binaries; unverified injection into the user's Steam/Vortex is a risk. (src: everything-bottle.md)
- CX_GRAPHICS_BACKEND (dxmt / d3dmetal) skipped; user's bottle default is empty; backend is a per-game choice, changing it bottle-wide would alter the user's games. (src: everything-bottle.md)
- D3DM_ENABLE_METALFX=1 already set by user; detect-only now. (src: everything-bottle.md)
- WINEMSYNC=1 already set by user; detect-only now. (src: everything-bottle.md)
- Vortex 2.10.1 runs on NotProton (fex) and CrossOver Preview ( bottle) with UI rendering via flags `--no-sandbox --disable-gpu --disable-gpu-compositing --in-process-gpu --use-angle=swiftshader --disable-software-rasterizer` and env `WINEMSYNC=1` (src: mods-on-mac.md) (src: mods-on-mac.md)
- CrossOver 24+  bottle includes built-in EAC, DXMT, and D3DMetal; may "just work" for Steam titles. "CrossOver packages tested Wine+DXMT+EAC support; may \"just work\" for Steam titles." (src: lab/1771300/SWARM.md)
- CrossOver anti-cheat compatibility documented at https://www.codeweavers.com/compatibility/anti-cheat (src: lab/1771300/SWARM.md)
- DXVK 3.1 requires specific Metal‑related fixes (workgroup sizes from LocalSizeId, runtime‑sized descriptor arrays, compute shaders with groupshared memory, geometry pipelines without multisample state, and geometry shader limits). (src: inbox/SPEEDUP-VERIFIED.md)
- Reducing vegetation quality to medium and setting shadows to high yields the largest FPS gains in Kingdom Come: Deliverance II on M1 Max. (src: inbox/SPEEDUP-VERIFIED.md)
- CrossOver 26.0 (not 25.x) is the recommended version for running Kingdom Come: Deliverance II on Apple Silicon, delivering  to “Excellent” ratings with 60‑75 FPS on M1‑M5 chips. "Kingdom Come: Deliverance II runs excellently through CrossOver at a median 68 fps (6 reports) on M1 to M5 ." (src: inbox/SPEEDUP-VERIFIED.md)
- Kingdom Come: Deliverance (KCD1) runs excellently through CrossOver on Apple Silicon, achieving a median 58 FPS across multiple reports, confirming CryEngine games work on M1/M2 hardware. (src: inbox/SPEEDUP-VERIFIED.md)
- Enabling MVK_CONFIG_PERFORMANCE_TRACKING=1 allows MoltenVK to collect detailed frame statistics via vkGetPerformanceStatisticsMVK(). (src: inbox/SPEEDUP-VERIFIED.md)
- "God of War Ragnarök runs on Apple Silicon Macs with CrossOver (source https://www.protondb.com/api/v1/reports/summaries/2322010.json, worked yes)" (src: lab/2322010/RESEARCH.md)
- CrossOver-specific DXMT environment variables are  and `CX_DX12_USE_METAL=1` (run DXMT installer v2.2+ in bottle). ", `CX_DX12_USE_METAL=1`. Run DXMT installer v2.2+ in bottle." (src: lab/2322010/SWARM.md)
- CrossOver Preview  bottle enables DXVK & DXVK_NVAPI in Wine tab for Steam+game installs. "Create new  bottle in CrossOver Preview, install Steam+game there. Enable DXVK & DXVK_NVAPI in Wine tab." (src: lab/2322010/SWARM.md)
- CrossOver 27.0.0.41073 ships builtin gameinput.dll exporting GameInputCreate (checked with llvm-objdump). (src: gowr-showeula-nolaunch-nov13.md)
- CrossOver 24.0.5 M1 Pro 1080p Medium 20-30 fps; CrossOver 25.1.1 M3 Pro verified. (src: gowr-showeula-nolaunch-nov13.md)
- Adding  to a game’s LaunchOptions (e.g., `SteamDeck=1 CX_GRAPHICS_BACKEND=d3dmetal %command%`) bypasses the PlayStation PC SDK check for GPTK‑based titles. "`SteamDeck=1 CX_GRAPHICS_BACKEND=d3dmetal %command%`". (src: lab/2322010/APPROACHES.md)
- CrossOver Preview  bottle auto-installs latest DXVK/NVAPI and community overrides "'Everything' bottle auto-installs latest DXVK/NVAPI and community overrides; NVAPI spoofing bypasses GPU-vendor checks" (src: lab/2322010/SWARM.md)
- CrossOver wineserver exits after download completes (src: lab/2322010/SWARM.md)
- CrossOver Advanced tab provides DLL overrides configuration (src: lab/2322010/SWARM.md)
- CrossOver 26 (Feb 2026) lists God of War Ragnarok as newly supported; F16C patch still cited for Steam version (src: https://alternativeto.net/news/2026/2/crossover-26-released-with-wine-11-ntsync-on-linux-and-support-for-many-new-games-on-mac, https://appleinsider.com/articles/26/02/10/crossover-26-update-adds-compatibility-for-blockbuster-expedition-33-and-helldivers-2, https://community.pcgamingwiki.com/files/file/3214-god-of-war-ragnarök-f16c-patch, https://www.applegamingwiki.com/wiki/God_of_War_Ragnarök) (src: oversee-findings-nov13-0720.md)
- CrossOver's official site states Windows software runs at native speed without emulation overhead (2026-11-13) (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- (none yet)

## Sources
- Parent: [[crossover]]
Related: [[anti-cheat]] [[crossover]] [[cursor-hiding]] [[d3dmetal]] [[dxmt]] [[moltenvk]] [[mullion]] [[notproton]]
