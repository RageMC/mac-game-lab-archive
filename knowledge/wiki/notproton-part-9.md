---
type: tool
title: NotProton (Steam compat tool for macOS) (continued: notproton-part-9)
aliases: ["notproton-part-9"]
tools: ["crossover", "d3dmetal", "dxmt", "kosmickrisp", "moltenvk", "mullion", "notproton-part", "notproton", "rosetta"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-16
sources: ["knowledge/crime-scene-cleaner-1040200.md", "knowledge/fex-darwin-double-pop-smc.md", "knowledge/free-notproton-fork.md", "knowledge/vr-on-mac-macvr-cluster.md", "knowledge/dragons-dogma-2-2054970.md", "knowledge/notproton.md", "knowledge/enshrouded.md", "knowledge/people-and-projects.md", "bg3-launcher-bypass.md", "compat-sources.md", "core-keeper-save-fix.md", "d3d9-metal-gamepad.md", "escapp-wine-patches.md", "highball-maintainer-findings-oct29.md", "icarus-1149460.md", "lab-coexistence-mode.md", "macos27-steam-pcblist-transport-error.md", "measured-results-pipelines.md", "new-wrappers-oct31-2026.md", "oct29-late-mvk-wine-hang.md", "oct30-deadlock-crossprocess-iosurface.md", "scout-finds-nov03.md", "steam-bridge-msync-oct29.md", "steam-ui-prefix-winemac-oct29z.md", "underlords-1046930.md", "unity6-d3d11-fence.md", "wine-gstreamer-plugin-path-and-hotpatch.md", "wine-mac.md", "witcher3-lab-292030.md", "wrapper-fixes-oct2026b.md", "lab/2054970/SWARM.md", "INDEX.md", "notproton-overlay-design-nov08.md", "inbox/SWARM-SELF.md", "lab/2054970/APPROACHES.md", "mods-on-mac.md", "mullion-main-ac4b287-nov10.md", "watch-recheck-nov10.md", "soju-eval-nov11.md", "lab/1771300/SWARM.md", "lab/2322010/SWARM.md", "wine-macos-ip-recvtos-steamnet.md", "wineforge-usync-krun-nov15.md", "watch-recheck-nov16.md"]
---
# NotProton (Steam compat tool for macOS) (continued: notproton-part-9)

## Current
- Lab patches re-applied on Mullion ac4b287 in new worktree ~/src/mullion-ac4b287; 9 files clean, conflicts only in airconv_public.h (AIRCONV_VERSION 102 vs local 103) and tests/d3d12/meson.build (2026-11-10) ": 9 files clean; conflicts only in airconv_public.h (both sides set AIRCONV_VERSION 102; local set to 103 so caches of upstream-102 and local-102 never collide) and tests/d3d12/meson.build" (src: mullion-main-ac4b287-nov10.md)
- Runner crossover-27.0.0.41073-mullion-ac4b287 created with lib/dxmt/x86_64-* replaced for NotProton (2026-11-10) (src: mullion-main-ac4b287-nov10.md)
- Mullion ac4b287 built x86_64 only (aarch64 not built) for NotProton runner (2026-11-10) (src: mullion-main-ac4b287-nov10.md)
- A/B test queued for DD2 under NotProton with Mullion ac4b287, archive=1 variant (2026-11-10) (src: mullion-main-ac4b287-nov10.md)
- NotProton issue #263 was closed because the underlying cause was the macOS scroll speed setting, not a NotProton bug. (src: watch-recheck-nov10.md)
- D3D12 pipeline compilation at runtime causes stutter/hitches as new graphics pipelines are built. (src: lab/2054970/SWARM.md)
- 3D texture resource allocation is refused (dimension 3, format 98, 512x512x1, 7 mip levels), indicating the texture cannot be created/supported. (src: lab/2054970/SWARM.md)
- Main tracked process for AppID 2054970 exited with code 143. (src: lab/2054970/SWARM.md)
- NotProton receives a termination signal and kills the Wine prefix.  (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- NotProton FEX runner prefix created at ~/Library/Application Support/notproton/mods/prefix-notproton-fex using runner wine loader lib/wine/x86_64-unix/wine with wineboot -i OK (2026-11-11) lib/wine/x86_64-unix/wine`, wineboot -i OK)." (src: mods-on-mac.md)
Overflow moved verbatim (compaction 2026-11-15):
- [[notproton-part-6]] - Part (6)
- [[notproton-part-7]] - Part (7)
- [[notproton-part-8]] - Part (8)
- NotProton fex runner 27.0.0.41073 ntdll.so does not handle IP_RECVTOS cmsg type 27, causing Steam P2P/SDR minidumps. (src: wine-macos-ip-recvtos-steamnet.md)
- RDR2 under DXMT/MoltenVK on M4 Pro shows memory growth from 11 to 20 GB causing severe stutter, relevant for DD2 long sessions. (src: wine-macos-ip-recvtos-steamnet.md)
- CrossOver 27 launched 2026-06-11 and dropped Intel and 32-bit bottle support. (src: wine-macos-ip-recvtos-steamnet.md)
- WineForge 0.6.0.9 (Wine 11.22, D3DMetal+Rosetta focus) keeps CodeWeavers patch IDs visible; native fullscreen needs macOS 27 SDK. (src: wineforge-usync-krun-nov15.md)
- WFDXCompat provides PE shim DLLs forwarding to D3DMetal, adds NV12 (R8+RG8) + Agility SDK activation, fixes UE media black video/stalls; its D3D11 companion adds ID3D11DeviceContext1 ctx‑state, GDI IDXGISurface, D3D10 bridge for Rockstar launcher. (src: wineforge-usync-krun-nov15.md)
- USync 6 implements shared‑memory sync via os_sync_wait_on_address as an alternative to msync, tested only on Wine 11.22. (src: wineforge-usync-krun-nov15.md)
- The KK fork (procrastinine/maclauncher‑kosmickrisp) adds Vulkan features needed by DXVK/vkd3d‑proton; MoltenVK is deprecated in favour of KK, requiring Metal 4 / macOS 26+. (src: wineforge-usync-krun-nov15.md)
- krun‑gaming uses Hypervisor.framework microVM to run Proton 11 ARM64 + FEX; D3D11 works and vkd3d‑proton 554/588 tests run on an M1 Pro prototype. (src: wineforge-usync-krun-nov15.md)
- Hadron, a NotProton fork building open Wine runtimes, is the base of squark (MSFS 2024); its Highball arm64 + KK passes D3D12↔D3D11 shared‑texture tests. (src: wineforge-usync-krun-nov15.md)
- NotProton issue #264 closed 2026-10-28 after user fixed by clearing prefix. (src: watch-recheck-nov16.md)
- NotProton issue #263 closed 2026-11-08. (src: watch-recheck-nov16.md)

## Superseded
- (none yet)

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
Related: [[crossover]] [[d3dmetal]] [[dragons-dogma-2]] [[dxmt]] [[kosmickrisp]] [[moltenvk]] [[mullion]] [[notproton-part]] [[notproton]] [[rosetta]]
