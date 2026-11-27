---
type: tool
title: NotProton (Steam compat tool for macOS)
aliases: ["notproton"]
tools: ["crossover", "d3dmetal", "kosmickrisp", "metalsharp", "moltenvk", "rosetta"]
games: []
status: partial
updated: 2026-11-24
sources: ["knowledge/crime-scene-cleaner-1040200.md", "knowledge/fex-darwin-double-pop-smc.md", "knowledge/free-notproton-fork.md", "knowledge/vr-on-mac-macvr-cluster.md", "knowledge/dragons-dogma-2-2054970.md", "knowledge/notproton.md", "knowledge/enshrouded.md", "knowledge/people-and-projects.md", "bg3-launcher-bypass.md", "compat-sources.md", "core-keeper-save-fix.md", "d3d9-metal-gamepad.md", "escapp-wine-patches.md", "highball-maintainer-findings-oct29.md", "icarus-1149460.md", "lab-coexistence-mode.md", "macos27-steam-pcblist-transport-error.md", "measured-results-pipelines.md", "new-wrappers-oct31-2026.md", "oct29-late-mvk-wine-hang.md", "oct30-deadlock-crossprocess-iosurface.md", "scout-finds-nov03.md", "steam-bridge-msync-oct29.md", "steam-ui-prefix-winemac-oct29z.md", "underlords-1046930.md", "unity6-d3d11-fence.md", "wine-gstreamer-plugin-path-and-hotpatch.md", "wine-mac.md", "witcher3-lab-292030.md", "wrapper-fixes-oct2026b.md", "lab/2054970/SWARM.md", "INDEX.md", "notproton-overlay-design-nov08.md", "inbox/SWARM-SELF.md", "lab/2054970/APPROACHES.md", "mods-on-mac.md", "mullion-main-ac4b287-nov10.md", "watch-recheck-nov10.md", "soju-eval-nov11.md", "lab/1771300/SWARM.md", "lab/2322010/SWARM.md", "wine-macos-ip-recvtos-steamnet.md", "wineforge-usync-krun-nov15.md", "watch-recheck-nov16.md", "nx-compat-large-address-aware-nov17.md", "anno117-ubisoft-mac-nov17.md", "kosmickrisp-gpu-capture-nov17.md", "unity-mono-teb-lasterror-nov17.md", "winegrid-eval-nov17.md", "research-nov17-r3-codeweavers-forum-leads.md", "gh-issues-sweep-nov17.md", "x87sidecar-rosetta-test-nov20.md", "nvmac-fallout-nv-review-nov20.md", "inbox/SPEEDUP-VERIFIED.md", "watch-recheck-nov24.md"]
---
# NotProton (Steam compat tool for macOS)

## Current
Subtopic pages (moved verbatim, sources unchanged):
- Older current facts and extra sources moved to [[notproton-archive]] (src: knowledge/wiki/notproton-archive.md)
- Bridgeplay is a NotProton fork hosted on GitHub with ~997 stars. (src: research-nov17-r3-codeweavers-forum-leads.md)
- Batman: Arkham Asylum fix adds an FEX setting to the NotProton run script and Steam launch options. (src: research-nov17-r3-codeweavers-forum-leads.md)
- Metal Gear Solid V fix reported to have shipped in CrossOver Preview 20260821 (unverified). (src: research-nov17-r3-codeweavers-forum-leads.md)
- RuneScape: Dragonwilds runs with D3DMetal in bottle graphics settings; other choices cause pink screen or crash. (src: research-nov17-r3-codeweavers-forum-leads.md)
- Borderlands 4 experiences a black screen and later stutter with NotProton 1.1.9 on CrossOver preview. (src: research-nov17-r3-codeweavers-forum-leads.md)
- RDR2 on M1 Pro 16 GB achieves ~25 fps at Full HD medium using CrossOver 25 with D3DMetal 2.1. (src: research-nov17-r3-codeweavers-forum-leads.md)
- The CodeWeavers forum pages return HTTP 403 to WebFetch, preventing body text retrieval. (src: research-nov17-r3-codeweavers-forum-leads.md)
- mingw x64 exe with RELOCS_STRIPPED + DYNAMIC_BASE (characteristics 0x27) loads and runs in NotProton crossover-27.0.0.41073-fex (probe bottle), mapped at preferred base 0x140000000; forced-relocation case not tested (src: gh-issues-sweep-nov17.md)
- 5.1/7.1 xaudio2 games on stereo Mac lose centre channel because FAudio mastering voice keeps 6ch and winecoreaudio gives HAL 6ch bitmap layout; Engine v1.8 patches fix CX engine only, relevant to NotProton audio (src: gh-issues-sweep-nov17.md)
- KosmicKrisp has intermittent 64-bit atomic RMW in fragment shader, a known conformance gap (src: gh-issues-sweep-nov17.md)
- 64-bit PE under Wine + nvmac wrapper on NotProton fex runner: 10.06 s -> 0.59 s (17x speedup) with WINE_X87_SIDECAR=name.exe. (src: x87sidecar-rosetta-test-nov20.md)
- nvmac's DEP-on-load (NtSetInformationProcess ProcessExecuteFlags DISABLE|PERMANENT before main) fixes DXVK page-fault stalls from RWX maps triggering Rosetta exception server; separate from x87 speed. (src: x87sidecar-rosetta-test-nov20.md)
- 32-bit x87 miss on NotProton fex runner may stem from CodeWeavers' wow64cpu vs athei's cx-*-patched wine (LDT setup); FFXI 11->38-51 fps numbers come from athei/wine-build, not this runner. (src: x87sidecar-rosetta-test-nov20.md)
- Test recorded in notproton-overlay.json (id x87sidecar-rosetta-32bit, owner record, cxp_everything n/a); no runner/bottle/Steam changes made. (src: x87sidecar-rosetta-test-nov20.md)
- NotProton overlay file contains no entries for Fallout: New Vegas (Steam app 22380) as of the nvmac review. (src: nvmac-fallout-nv-review-nov20.md)
- NotProton does not currently enable the x87 sidecar wrapper for 32‑bit Fallout: New Vegas, which nvmac uses to improve performance. wine64` with a wrapper + `x87-handshake.dylib` injection (README L83-86)." (src: nvmac-fallout-nv-review-nov20.md)
- NotProton has not set the MoltenVK environment variable MVK_CONFIG_RESUME_LOST_DEVICE=1 for Fallout: New Vegas, a fix suggested by nvmac. (src: nvmac-fallout-nv-review-nov20.md)
- NotProton has not enabled msync, Retina mode, or Steam overlay DLL exclusion for Fallout: New Vegas as recommended by nvmac. (src: nvmac-fallout-nv-review-nov20.md)
- NotProton games can eliminate shader recompilation on launch by copying the largest of the four Metal cache files (functions.data, functions1.data, functions2.data, functions3.data) over the others upon game exit.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- D3D9 games on NotProton can use d9mt to enable out-of-process shader compilation and disk caching to eliminate stutter.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- MetalSharp shader presets can be deployed to the shader-presets/ directory to provide pre-compiled caches for supported games.  (src: inbox/SPEEDUP-VERIFIED.md) (src: inbox/SPEEDUP-VERIFIED.md)
- 2026-11-21 NotProton enables the Steam Play experience from Linux Steam in the macOS Steam client. (src: inbox/SPEEDUP-VERIFIED.md)
- NotProton frame-rate cap via , D3DMetal 4 (Preview) only; measured: a cap of exactly 60 holds (src: watch-recheck-nov24.md)
- <2026-11-24>  (https://github.com/Tom94/vk-spoof-gpu) (src: inbox/SPEEDUP-VERIFIED.md)
- <2026-11-24>  (https://raw.githubusercontent.com/AsherJN/recall/main/docs/HOW-IT-WORKS.md) (src: inbox/SPEEDUP-VERIFIED.md)
- <2026-11-24>  (https://github.com/shader-slang/slang/pull/14011) (src: inbox/SPEEDUP-VERIFIED.md)
- <2026-11-24>  (https://fex-emu.com/) (src: inbox/SPEEDUP-VERIFIED.md)
- <2026-11-24>  (https://github.com/Xipzer/mac-windows-gaming) (src: inbox/SPEEDUP-VERIFIED.md)

## Superseded
- Superseded claims moved to [[notproton-archive]] (src: knowledge/wiki/notproton-archive.md)

## Sources
- knowledge/crime-scene-cleaner-1040200.md
- knowledge/fex-darwin-double-pop-smc.md
- knowledge/free-notproton-fork.md
- knowledge/vr-on-mac-macvr-cluster.md
- knowledge/dragons-dogma-2-2054970.md
- knowledge/notproton.md
- knowledge/enshrouded.md
- knowledge/people-and-projects.md
- bg3-launcher-bypass.md
- compat-sources.md
- core-keeper-save-fix.md
- d3d9-metal-gamepad.md
- escapp-wine-patches.md
- highball-maintainer-findings-oct29.md
- icarus-1149460.md
- lab-coexistence-mode.md
- macos27-steam-pcblist-transport-error.md
- measured-results-pipelines.md
- new-wrappers-oct31-2026.md
- oct29-late-mvk-wine-hang.md
- oct30-deadlock-crossprocess-iosurface.md
- scout-finds-nov03.md
- steam-bridge-msync-oct29.md
- steam-ui-prefix-winemac-oct29z.md
- underlords-1046930.md
- unity6-d3d11-fence.md
- wine-gstreamer-plugin-path-and-hotpatch.md
- wine-mac.md
- witcher3-lab-292030.md
- wrapper-fixes-oct2026b.md
- lab/2054970/SWARM.md
- INDEX.md
- notproton-overlay-design-nov08.md
- inbox/SWARM-SELF.md
- lab/2054970/APPROACHES.md
- mods-on-mac.md
- mullion-main-ac4b287-nov10.md
- watch-recheck-nov10.md
- soju-eval-nov11.md
- lab/1771300/SWARM.md
- lab/2322010/SWARM.md
- wine-macos-ip-recvtos-steamnet.md
- wineforge-usync-krun-nov15.md
- watch-recheck-nov16.md
- nx-compat-large-address-aware-nov17.md
- anno117-ubisoft-mac-nov17.md
- kosmickrisp-gpu-capture-nov17.md
- unity-mono-teb-lasterror-nov17.md
- winegrid-eval-nov17.md
See also: [[everything-bottle-port]]
See also: [[kcd2-eula-key-and-guard-window-layer]]
- research-nov17-r3-codeweavers-forum-leads.md
- gh-issues-sweep-nov17.md
See also: [[x87sidecar-on-notproton-fex-runner-nov-20]]
- x87sidecar-rosetta-test-nov20.md
See also: [[nvmac-review-fallout-nv-on-mac]]
- nvmac-fallout-nv-review-nov20.md
- inbox/SPEEDUP-VERIFIED.md
- watch-recheck-nov24.md
Related: [[crossover]] [[d3dmetal]] [[kosmickrisp]] [[metalsharp]] [[moltenvk]] [[rosetta]]
