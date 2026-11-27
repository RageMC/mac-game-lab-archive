---
type: tool
title: "Archive 1 of notproton (superseded and overflow)"
aliases: []
tools: ["crossover", "d3dmetal", "dxmt", "kosmickrisp", "mullion", "notproton-part", "notproton", "rosetta"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-24
sources: ["knowledge/crime-scene-cleaner-1040200.md", "knowledge/fex-darwin-double-pop-smc.md", "knowledge/free-notproton-fork.md", "knowledge/vr-on-mac-macvr-cluster.md", "knowledge/dragons-dogma-2-2054970.md", "knowledge/notproton.md", "knowledge/enshrouded.md", "knowledge/people-and-projects.md", "bg3-launcher-bypass.md", "compat-sources.md", "core-keeper-save-fix.md", "d3d9-metal-gamepad.md", "escapp-wine-patches.md", "highball-maintainer-findings-oct29.md", "icarus-1149460.md", "lab-coexistence-mode.md", "macos27-steam-pcblist-transport-error.md", "measured-results-pipelines.md", "new-wrappers-oct31-2026.md", "oct29-late-mvk-wine-hang.md", "oct30-deadlock-crossprocess-iosurface.md", "scout-finds-nov03.md", "steam-bridge-msync-oct29.md", "steam-ui-prefix-winemac-oct29z.md", "underlords-1046930.md", "unity6-d3d11-fence.md", "wine-gstreamer-plugin-path-and-hotpatch.md", "wine-mac.md", "witcher3-lab-292030.md", "wrapper-fixes-oct2026b.md", "lab/2054970/SWARM.md", "INDEX.md", "notproton-overlay-design-nov08.md", "inbox/SWARM-SELF.md", "lab/2054970/APPROACHES.md", "mods-on-mac.md", "mullion-main-ac4b287-nov10.md", "watch-recheck-nov10.md", "soju-eval-nov11.md", "lab/1771300/SWARM.md", "lab/2322010/SWARM.md", "wine-macos-ip-recvtos-steamnet.md", "wineforge-usync-krun-nov15.md", "watch-recheck-nov16.md", "nx-compat-large-address-aware-nov17.md", "anno117-ubisoft-mac-nov17.md", "kosmickrisp-gpu-capture-nov17.md", "unity-mono-teb-lasterror-nov17.md", "winegrid-eval-nov17.md"]
---
# "Archive 1 of notproton (superseded and overflow)"

## Current
- Overlay entry mono-teb-lasterror-gs68 = watch planned for Unity Mono TEB issue (src: unity-mono-teb-lasterror-nov17.md)
- install.sh targets CrossOver.app lib64 which lab must NOT patch; only a NotProton runner copy would be lab-allowed, and only after a test. (src: winegrid-eval-nov17.md)
- As of 2026-11-17 winegrid evaluation is untested with no overlay change made. (src: winegrid-eval-nov17.md)
- [[notproton-part]] - Part
- [[notproton-part-2]] - Part (2)
- [[notproton-part-3]] - Part (3)
- [[notproton-part-4]] - Part (4)
- [[notproton-part-5]] - Part (5)
- D3D12 texture creation repeatedly fails with E_INVALIDARG at d3d12_texture.cpp:230 in NotProton for DD2, with GetResourceAllocationInfo refusing dimension 3 textures of formats 98, 99, 71, 72, and 80. (src: lab/2054970/SWARM.md)
- GetResourceAllocationInfo refuses allocation of 3‑D textures of dimension 3 with DXGI format 98 (e.g., 512×512×1, 7 mip levels) in NotProton for DD2. (src: lab/2054970/SWARM.md)
- PopulateWMTTextureInfo fails with E_INVALIDARG at d3d12_texture.cpp:230 in the NotProton Wine prefix for DD2. (src: lab/2054970/SWARM.md)
- The .NET installer helper crashes with a System.TypeLoadException because the Windows.Foundation.UniversalApiContract 14.0.0.0 assembly is missing in Wine/CrossOver. (src: lab/2054970/SWARM.md)
- Game repeatedly exits with status 143, causing the Wine prefix to be killed. (src: lab/2054970/SWARM.md)
- GPU hang failure class recorded for DD2 run: : ["gpu-hang"] : [ "gpu-hang" ] (src: lab/2054970/SWARM.md)
- Low average framerate (23.2 fps) and severe framerate dip/stall (0.2 fps) recorded. : 23.2, "fps_min": 0.2, (src: lab/2054970/SWARM.md)
- High 99th percentile frame time (83.35 ms) indicating stutter. : 83.35, (src: lab/2054970/SWARM.md)
- Translation layer rejects 3D texture creation with E_INVALIDARG in NotProton for DD2: (src: lab/2054970/SWARM.md)
- Game exits with status -1 in addition to 143 for DD2: (src: lab/2054970/SWARM.md)
- GetResourceAllocationInfo refuses 3‑D texture format 72 (512×512×1, 7 levels) in NotProton for DD2 (2026‑11‑10) (src: lab/2054970/SWARM.md)
- NotProton runs DD2 with Mullion Wine and D3DMetal backend (2026-11-10) (src: mods-on-mac.md)
- REFramework dinput8.dll override loads under NotProton but hangs DD2 at IntegrityCheckBypass scan with black window and 0 frames in 300 s (2026-11-10) [IntegrityCheckBypass]: Scanning DD2..." after thread suspend/unlock; game window stayed black, 0 presented frames in 300 s (stage launcher-or-menu-no-frames)." (src: mods-on-mac.md)
- Baseline DD2 performance under NotProton without REFramework: 29.8 fps avg, min 0.2, p99 frame 67.4 ms, GPU 17.8 ms, stage gameplay (2026-11-10) (src: mods-on-mac.md)
- Lab games run under NotProton/Steam prefix, not a separate CrossOver bottle (2026-11-10) (src: mods-on-mac.md)
- NotProton tool updated to notproton-mullion-ac4b287-rosetta-41073 with tools line added and backup at backups/notproton-tools.pre-ac4b287-20261110 (2026-11-10) (src: mullion-main-ac4b287-nov10.md)
- DD2 TOOL pin unchanged after NotProton tool update to mullion-ac4b287 (2026-11-10) (src: mullion-main-ac4b287-nov10.md)
- Unverified whether NotProton accepts new tool name notproton-mullion-ac4b287-rosetta-41073 at next Steam start (2026-11-10) (src: mullion-main-ac4b287-nov10.md)
- Continued in [[notproton-part-9]].
- Setting CX_GRAPHICS_BACKEND=dxmt and STEAM_DYLD_INSERT_LIBRARIES= with --in-process-gpu --disable-direct-composition fixes black window in Electron games under NotProton. "" (src: nx-compat-large-address-aware-nov17.md)
- fixed by env D3DM_ENABLE_METALFX=1 in NotProton (~/Library/Application Support/notproton/defaults-rosetta); DisableStreamlineSDK=true causes ResizeTarget 0x80004005 + AV in amd_ags. "Problem A 'Failed to initialize NVIDIA Streamline SDK, error 8 / -2001', no NVIDIA popup: fixed by env D3DM_ENABLE_METALFX=1 (NotProton: ~/Library/Application Support/notproton/defaults-rosetta). Not by DisableStreamlineSDK=true (that leads to ResizeTarget 0x80004005 + AV in amd_ags)." (src: anno117-ubisoft-mac-nov17.md)
- Crash ~3 s after black fullscreen switch (AV at amd_ags_x64+0x1aaf) caused by Ubisoft cloud saves/existing savegames; fix: disable cloud sync in Ubisoft Connect (on NotProton while popup shows), back up and delete bottle/Program Files (x86)/Ubisoft/Ubisoft Game Launcher/savegames. (src: anno117-ubisoft-mac-nov17.md)
- Stretch after in-game resolution change: bottle High Resolution Mode; lowering macOS display resolution first is only partial fix (maybe Wine SwitchResX issue). (src: anno117-ubisoft-mac-nov17.md)
- Ubisoft Connect (upc.exe, Chromium) white window under CX-based engine fixed with --disable-gpu --disable-gpu-compositing --in-process-gpu (same trick as Steam/Social Club/EA app); under Wine Staging+DXVK upc.exe spun 100% CPU. (src: anno117-ubisoft-mac-nov17.md)
- Open question: is D3DM_ENABLE_METALFX=1 generally needed for any Streamline-using game (Streamline init failure)? Lab idea: add upc.exe flags wrapper + env to overlay for Ubisoft titles. (src: anno117-ubisoft-mac-nov17.md)
- 2026-11-17 (src: kosmickrisp-gpu-capture-nov17.md)
- NotProton runners (fex, mullion, mullion-ac4b287) lack CYDER_MONO_GS marker for Unity Mono TEB fix (src: unity-mono-teb-lasterror-nov17.md)
- Unity Mono games may die at startup due to %gs TEB LastErrorValue mismatch on macOS Wine mov r32,%gs:0x68` (TEB.LastErrorValue) in mono_marshal_set_last_error" (src: unity-mono-teb-lasterror-nov17.md)

## Superseded
- (2026-11-08, too broad: prefixed vars like D3DM_/DXMT_/CX_GRAPHICS do reach the game) Launch options like FOO=1 %command% reach the run script but do not reach the game process. (src: knowledge/vr-on-mac-macvr-cluster.md)
- D3D12 texture creation repeatedly fails with E_INVALIDARG at source location d3d12_texture.cpp:230 in Dragon’s Dogma 2 under NotProton. (src: lab/2054970/SWARM.md) - superseded 2026-11-10 by lab/2054970/SWARM.md
- GetResourceAllocationInfo refuses allocation of 3‑D textures of dimension 3 with DXGI format 98 (e.g., 512×512×1, 7 mip levels) in NotProton for DD2. (src: lab/2054970/SWARM.md) - superseded 2026-11-10 by lab/2054970/SWARM.md
- PopulateWMTTextureInfo fails with E_INVALIDARG at d3d12_texture.cpp:230 in the NotProton Wine prefix for DD2. (src: lab/2054970/SWARM.md) - superseded 2026-11-10 by lab/2054970/SWARM.md
- The .NET installer helper crashes with a System.TypeLoadException because the Windows.Foundation.UniversalApiContract 14.0 is missing in Wine/CrossOver. (src: lab/2054970/SWARM.md) - superseded 2026-11-11 by lab/2054970/SWARM.md
- Minimum FPS 0.3 measured on menu screen for DD2: : 0.3 : 0.3 (src: lab/2054970/SWARM.md) - superseded 2026-11-11 by lab/2054970/SWARM.md
- FPS measured on menu not gameplay for DD2: (src: lab/2054970/SWARM.md) - superseded 2026-11-11 by lab/2054970/SWARM.md

## Sources
Related: [[crossover]] [[d3dmetal]] [[dragons-dogma-2]] [[dxmt]] [[kosmickrisp]] [[mullion]] [[notproton-part]] [[notproton]] [[rosetta]]
