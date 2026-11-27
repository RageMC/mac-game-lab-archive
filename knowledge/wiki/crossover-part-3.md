---
type: tool
title: CrossOver / CrossOver Preview: Part (3)
aliases: ["crossover-part-3"]
tools: ["crossover", "d3dmetal", "dxmt", "kosmickrisp", "mullion", "notproton", "rosetta"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-10
sources: ["new-wrappers-oct31-2026.md", "rdr2-mac-framegen.md", "steam-ui-prefix-winemac-oct29z.md", "ubisoft-connect-libcef-and-rpm-shim.md", "uncork-cs2-mouse-pacing.md", "wine-gstreamer-plugin-path-and-hotpatch.md", "wine-macos-rosetta-perf-fixes-fh2.md", "wine-vm-placement-overlay-oct29.md", "wine11-engine-reserve-loader.md", "wow64-rawinput-devicelist-bug.md", "notproton-overlay-design-nov08.md", "lab/2054970/APPROACHES.md", "lab/2054970/SWARM.md", "lab/2054970/RESEARCH.md", "inbox/SWARM-SELF.md"]
---
# CrossOver / CrossOver Preview: Part (3)

## Current
- CS2 reaches main menu on CrossOver 26.3 using a D3DMetal bottle with silent Steam install and launch via  (DX11) on M2 / macOS 26 "CS2 on CrossOver 26.3 (reallyworld508-lab/CS2Launcher): D3DMetal bottle, silent Steam install, launch with steam.exe -applaunch 730 (DX11). Reached main menu on M2 / macOS 26." (src: new-wrappers-oct31-2026.md)
- NotProton can launch from an existing CrossOver bottle without patching CrossOver (src: new-wrappers-oct31-2026.md)
- When using the RDR2 frame generator under CrossOver, harmless log messages appear for missing NVIDIA functions such as SetReflexSync. (src: rdr2-mac-framegen.md)
- Steam's UI (steamwebhelper) only renders on macOS Wine when launched with  argument. "Steam steamwebhelper only draws on macOS Wine with  (Adega patches kernelbase to append args via ADEGA_APPEND_ARGS)." (src: steam-ui-prefix-winemac-oct29z.md)
- A winemac bug causing blank Steam menus and mis‑scaled UI was fixed in dappermint/winecx commit d711b81 (runtime 4.7.4/4.8.1). (src: steam-ui-prefix-winemac-oct29z.md)
- In CrossOver 26.2 D3DMetal the ID3D12Device vtable resides in macOS memory, causing VirtualProtect to fail with error 87; in‑place vtable hooks therefore need a copied writable vtable. (src: steam-ui-prefix-winemac-oct29z.md)
- An incomplete Wine prefix lacking a refreshed wineboot can cause Steam certificate errors; running  restores a full ~17k‑key system.reg. "Incomplete prefix (few reg keys, no wineboot -u): rsaenh unregistered -> Steam cert error 0x28; nsiproxy missing -> Steam 0x3008. Fix: . Normal system.reg ~17k keys." (src: steam-ui-prefix-winemac-oct29z.md)
- When only CrossOver Preview.app is present (no stable CrossOver 26.3), Steam can still launch in a CX bottle, but UI issues remain untested. (src: steam-ui-prefix-winemac-oct29z.md)
- Ubisoft’s CEF builds ignore the –in‑process‑gpu and –disable‑gpu switches, so the patch forces GPU usage. (src: ubisoft-connect-libcef-and-rpm-shim.md)
- A helper script (patch_libcef.py) reapplies the 3‑byte patch to libcef.dll on each launch to survive Ubisoft self‑updates. (src: ubisoft-connect-libcef-and-rpm-shim.md)
- Setting the environment variable WINE_SIMULATE_WRITECOPY=1 is recommended for Ubisoft titles under CrossOver to avoid hangs and improve FPS. (src: ubisoft-connect-libcef-and-rpm-shim.md)
- The fix uses a CrossOver‑based engine built from Wine 9 sources (CX24), running WoW64 and Rosetta on Apple Silicon. (src: ubisoft-connect-libcef-and-rpm-shim.md)
- macOS NSEvent path limits mouse events to display refresh rate (119/s on 120Hz), while Event tap / GCMouse gave ~843/s, relevant to Wine winemac mouse-motion coalescing in shooters. (src: uncork-cs2-mouse-pacing.md)
- Flashpoint Campaigns shows blank context menus/dropdowns and white tabs on CrossOver; winecfg -> Applications -> Windows 7 or 8 fixes menus. (src: uncork-cs2-mouse-pacing.md)
- CrossOver Preview bundles GStreamer plugins in lib/<arch>/gstreamer-1.0 but lacks gst-plugin-scanner, so GST_PLUGIN_PATH must point to that directory. (src: wine-gstreamer-plugin-path-and-hotpatch.md)
- CrossOver Preview does not set any GST_* environment variables in its LaunchAgents by default. (src: wine-gstreamer-plugin-path-and-hotpatch.md)
- CX Preview (CrossOver 27) suffers from a FlushProcessWriteBuffers deadlock under multithreaded workloads on M1 Max, both under Rosetta and NotProton runner, causing threads to hang. (src: wine-macos-rosetta-perf-fixes-fh2.md)
- D3DMetal in CX Preview lacks 8× MSAA support and clamps the maximum to 4× on Apple GPUs. (src: wine-macos-rosetta-perf-fixes-fh2.md)
- Raising Wine thread priority to above‑normal (Mach 31) reduces late‑frame occurrences on M1 Max, but CX Preview does not implement this priority boost. (src: wine-macos-rosetta-perf-fixes-fh2.md)
- Native d3d9.dll placed beside the executable in CrossOver 26.3 prevents the Steam overlay (gameoverlayui64.exe) from starting; the DLL must be moved to the bottle’s system32 and kept as a per‑app override. (src: wine-vm-placement-overlay-oct29.md)
- Fixed‑address memory reservations (e.g., PS4 ports like wipeout_pc) fail in CrossOver on macOS with error 487, due to WINE_RESERVE / mach_vm_map issues. (src: wine-vm-placement-overlay-oct29.md)
- Low‑address allocations (e.g., LuaJIT <2 GiB) can fail on Wine macOS because top‑down allocations land below 4 GB; a hadron PR #108 for Wine 11.18 changes this to try >4 GB first like Windows. (src: wine-vm-placement-overlay-oct29.md)
- mtld3d 0.13/0.15 on CrossOver Preview 27.0.0.41073 (ARM64/FEX) improves Mirror’s Edge (32‑bit) when using FEX_X87REDUCEDPRECISION=1 and MTLD3D_CONFIG=color.hdr.enable=false. (src: wine-vm-placement-overlay-oct29.md)
- CrossOver Preview's x86_64 wine binary includes a WINE_RESERVE segment of size 0x1fffff000 plus WINE_TOP_DOWN. lib/wine/x86_64-unix/wine` has WINE_RESERVE(0x1fffff000)+WINE_TOP_DOWN" (src: wine11-engine-reserve-loader.md)
- CrossOver Preview's aarch64 wine binary uses a 6 GB __PAGEZERO (0x170000000) with WINE_TOP_DOWN but lacks a WINE_RESERVE segment. (src: wine11-engine-reserve-loader.md)
- wow64win GetRawInputDeviceList overflow affects 32-bit processes in WoW64 Wine (CX 26.3) (src: wow64-rawinput-devicelist-bug.md)
- CrossOver / CrossOver Preview fixes need a verification run in a lab bottle, launcher wrapper inventory, and per-game env inventory (src: notproton-overlay-design-nov08.md)
- Mullion build crossover-27.0.0.41073-mullion is used via notproton-mullion-rosetta-41073 (DXMT) (src: lab/2054970/APPROACHES.md)
- NotProton Mullion Rosetta tool runs on CrossOver 27.0.0.41073‑mullion (Rosetta) (src: lab/2054970/SWARM.md)
- CrossOver 25.0.0 added D3DMetal 2.1 and lists Dragon's Dogma 2 as compatible. (src: lab/2054970/RESEARCH.md)
- D3DMetal backend is the primary working method for Dragon's Dogma 2 on Mac via CrossOver. (src: lab/2054970/RESEARCH.md)
- Implementing FEX support for CrossOver would improve performance and compatibility for Windows games on Apple Silicon Macs. (src: inbox/SWARM-SELF.md)
- DXMT provides better performance and compatibility for D3D10 and D3D11 games compared to D3DMetal on macOS. (src: inbox/SWARM-SELF.md)
- Adopting upstream doitsujin/dxvk via KosmicKrisp alongside DXMT would enable support for modern DirectX 9‑11 games on macOS. (src: inbox/SWARM-SELF.md)
- Monitoring macOS 28 Rosetta changes and ARM64 Wine runtime is recommended to maintain compatibility and performance. (src: inbox/SWARM-SELF.md)

## Superseded
- (none yet)

## Sources
- Parent: [[crossover]]
Related: [[crossover]] [[d3dmetal]] [[dragons-dogma-2]] [[dxmt]] [[kosmickrisp]] [[mullion]] [[notproton]] [[rosetta]]
