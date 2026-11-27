---
type: tool
title: NotProton (Steam compat tool for macOS): Part (8)
aliases: ["notproton-part-8"]
tools: ["d3dmetal", "dxmt", "kosmickrisp", "notproton", "rosetta"]
games: []
status: partial
updated: 2026-11-15
sources: ["knowledge/crime-scene-cleaner-1040200.md", "knowledge/fex-darwin-double-pop-smc.md", "knowledge/free-notproton-fork.md", "knowledge/vr-on-mac-macvr-cluster.md", "knowledge/dragons-dogma-2-2054970.md", "knowledge/notproton.md", "knowledge/enshrouded.md", "knowledge/people-and-projects.md", "bg3-launcher-bypass.md", "compat-sources.md", "core-keeper-save-fix.md", "d3d9-metal-gamepad.md", "escapp-wine-patches.md", "highball-maintainer-findings-oct29.md", "icarus-1149460.md", "lab-coexistence-mode.md", "macos27-steam-pcblist-transport-error.md", "measured-results-pipelines.md", "new-wrappers-oct31-2026.md", "oct29-late-mvk-wine-hang.md", "oct30-deadlock-crossprocess-iosurface.md", "scout-finds-nov03.md", "steam-bridge-msync-oct29.md", "steam-ui-prefix-winemac-oct29z.md", "underlords-1046930.md", "unity6-d3d11-fence.md", "wine-gstreamer-plugin-path-and-hotpatch.md", "wine-mac.md", "witcher3-lab-292030.md", "wrapper-fixes-oct2026b.md", "lab/2054970/SWARM.md", "INDEX.md", "notproton-overlay-design-nov08.md", "inbox/SWARM-SELF.md", "lab/2054970/APPROACHES.md", "mods-on-mac.md", "mullion-main-ac4b287-nov10.md", "watch-recheck-nov10.md", "soju-eval-nov11.md", "lab/1771300/SWARM.md", "lab/2322010/SWARM.md"]
---
# NotProton (Steam compat tool for macOS): Part (8)

## Current
- NotProton Wine fails to load the winebth Bluetooth driver with error  (2026-11-12) `00b4:err:ntoskrnl:ZwLoadDriver failed to create driver L"\\Registry\\Machine\\System\\CurrentControlSet\\Services\\winebth": c00000e5` (src: lab/2322010/SWARM.md)
- NotProton on ARM64 ignores MetalFX upscaling:  (2026-11-12) (src: lab/2322010/SWARM.md)
- NotProton game processes for God of War Ragnarök exit with code -1 (abnormal termination) (2026-11-12) (src: lab/2322010/SWARM.md)
- NotProton launch options for God of War Ragnarök include  to auto-accept EULA and use D3DMetal backend (2026-11-12) (src: lab/2322010/SWARM.md)
- NotProton can use DXMT backend via  and `CX_DX12_USE_METAL=1` for God of War Ragnarök (2026-11-12)  and `CX_DX12_USE_METAL=1` (src: lab/2322010/SWARM.md)
- NotProton can force D3DMetal backend via  and `D3DMETAL=1` or `CX_GRAPHICS_BACKEND=d3dmetal` for God of War Ragnarök (2026-11-12)  and `D3DMETAL=1` (or `CX_GRAPHICS_BACKEND=d3dmetal`) (src: lab/2322010/SWARM.md)
- NotProton issue #3 tracks investigation and fixes for D3DM initialization issues to ensure better compatibility with games requiring D3DM. (src: inbox/SWARM-SELF.md)
- NixOS nixpkgs PR #519111 updates dxmt to version 0.80 to improve Direct3D 10/11 support and performance. (src: inbox/SWARM-SELF.md)
- Whisky issue #264 proposes integrating upstream doitsujin/dxvk via KosmicKrisp alongside DXMT to improve Direct3D 10/11 support and performance. (src: inbox/SWARM-SELF.md)
- Gogo issue #81 suggests adopting the latest ARM64 Wine runtime for better compatibility with macOS 28 Rosetta changes. (src: inbox/SWARM-SELF.md)
- ValveSoftware/Proton issue #1344 is being monitored for Steam Play macOS support developments that may improve gaming performance and compatibility. (src: inbox/SWARM-SELF.md)
- NotProton updates its bundled DXMT to version 0.80, enhancing Direct3D 10/11 support and performance. (src: inbox/SWARM-SELF.md)
- The DXMT 0.80 update was rejected/paused on 2026‑11‑15 pending the Triptych project; further releases are logged in WATCH.md and no game will be tested until the lab restarts. (src: inbox/SWARM-SELF.md)

## Superseded
- (none yet)

## Sources
- Parent: [[notproton]]
Related: [[d3dmetal]] [[dxmt]] [[kosmickrisp]] [[notproton]] [[rosetta]]
