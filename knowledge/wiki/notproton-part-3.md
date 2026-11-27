---
type: tool
title: NotProton (Steam compat tool for macOS): Part (3)
aliases: ["notproton-part-3"]
tools: ["crossover", "d3dmetal", "dxmt", "mullion", "notproton"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-10
sources: ["steam-ui-prefix-winemac-oct29z.md", "underlords-1046930.md", "unity6-d3d11-fence.md", "wine-gstreamer-plugin-path-and-hotpatch.md", "wine-mac.md", "witcher3-lab-292030.md", "wrapper-fixes-oct2026b.md", "lab/2054970/SWARM.md", "INDEX.md", "notproton-overlay-design-nov08.md"]
---
# NotProton (Steam compat tool for macOS): Part (3)

## Current
- CrossOver 26.2 D3DMetal places the ID3D12Device vtable in macOS memory, causing VirtualProtect error 87; in‑place vtable hooks now need a copied writable vtable, unlike older CX where it lived in d3d12.dll. (src: steam-ui-prefix-winemac-oct29z.md)
- ARC Raiders (Denuvo AC) still crashes on FEX/Steam under NotProton, producing NtContinue SIGSYS storms and lacking a macOS path. (src: steam-ui-prefix-winemac-oct29z.md)
- NotProton can launch Dota Underlords (Steam ID 1046930) for at least 300 seconds using the default wined3d/Vulkan backend. (src: underlords-1046930.md)
- NotProton can also keep Dota Underlords alive 300 seconds when using the DXMT backend via a launchctl environment variable. (src: underlords-1046930.md)
- Headless runs of Dota Underlords under NotProton fail because screenshots cannot be captured and no Metal HUD FPS is shown; a live display and input are required. (src: underlords-1046930.md)
- NotProton (CX 26.3) implements ID3D11Device5::CreateFence, enabling Unity 6 D3D11 games (e.g., A Dance of Fire and Ice) to run on M1 Max without a shim. (src: unity6-d3d11-fence.md)
- NotProton must have GST_PLUGIN_PATH (and GST_PLUGIN_SCANNER) pointed at the engine’s lib/<arch>/gstreamer-1.0 directory because winegstreamer plugin paths are baked at build time. (src: wine-gstreamer-plugin-path-and-hotpatch.md)
- NotProton fpslimit is rated  with only 2 commits, 0 stars, no releases, 0 issues. "**watch** (not use). Repo: 2 commits, 0 stars, no releases, 0 issues; claims (\"eliminates micro-stutter\") rest on one screenshot (Deadlock, 30 FPS on 120Hz, flat 33.75 ms on Metal HUD). No independent benchmark found." (src: wine-mac.md)
- NotProton fpslimit caps frame rate by sleeping in  (mach_wait_until + spin-yield, 0.75 ms margin, Bresenham remainder), then swaps `present` for `presentAfterMinimumDuration:(1/fps - 2 ms)`. "caps frame rate by sleeping in  (mach_wait_until + spin-yield, 0.75 ms margin, Bresenham remainder), then swaps `present` for `presentAfterMinimumDuration:(1/fps - 2 ms)`." (src: wine-mac.md)
- The  function used by NotProton fpslimit has reported early‑present and long‑gap glitches. " has reported early-present/long-gap glitches (Apple forums 695591, no Apple reply)." (src: wine-mac.md)
- NotProton ignores CX_GRAPHICS_BACKEND=d3dmetal on arm64 Wine, and the bundled DXMT has no d3d12, causing  errors. "<quote>NotProton ignores CX_GRAPHICS_BACKEND=d3dmetal on arm64 Wine and the bundled DXMT has no d3d12.</quote>" (src: witcher3-lab-292030.md)
- set in LaunchOptions does not reach the game because it is not on NotProton’s environment‑variable allowlist. "<quote>HIDE_WINE_EXPORTS=1 in LaunchOptions does not reach the game (NotProton env allowlist).</quote>" (src: witcher3-lab-292030.md)
- Steam client hangs with no window under Wine builds whose C:\windows\Fonts is empty because steamwebhelper stack-overflows in font-init recursion; fix is to copy Wine's fonts into C:\windows\Fonts. (src: wrapper-fixes-oct2026b.md)
- For NotProton/CX, a fresh  bottle has empty C:\windows\Fonts; copying share/wine/fonts (67 files) did not stop Steam.exe exiting after webhelper "Starting message loop" and requires winedbg/+seh trace. "Fresh  bottle has empty C:\windows\Fonts; most of our bottles too (only CrossOver "Everything" has fonts). Copying share/wine/fonts (67 files) did not stop Steam.exe exiting after webhelper "Starting message loop" (winedbg appears) - crash is a different cause. Needs winedbg/+seh trace." (src: wrapper-fixes-oct2026b.md)
- Launch tip for NotProton/CX is  because plain WINEPREFIX fails as the wrapper wants a CX bottle. "Launch tip: ; plain WINEPREFIX fails (wrapper wants a CX bottle)." (src: wrapper-fixes-oct2026b.md)
- NotProton logs for Dragon's Dogma 2 show repeated  and `GetResourceAllocationInfo: texture of dimension 3, format 99, 256x512x1, 4 levels, 1 samples, layout 0, flags 0 is refused` (and formats 98, 71, 72 at 512x512x1) indicating 3D texture allocation failures in DXMT. "warn:  PopulateWMTTextureInfo: E_INVALIDARG (d3d12_texture.cpp:230)" (src: lab/2054970/SWARM.md)
- NotProton launch for Dragon's Dogma 2 reports  and process-tracking lines `AppID 292030 no longer tracking PID 70122, exit code -1` and `exit code 143`. "Failed running GameID 2054970:" (src: lab/2054970/SWARM.md)
- NotProton run shows  blocking launch. "Unhandled Exception: System.TypeLoadException: Could not load type of field 'InstallerMessage.Form1+<CodecCheck>d__14:<codecQuary>5__2' (3) due to: Could not load file or assembly 'Windows.Foundation.UniversalApiContract, Version=14.0.0.0, Culture=neutral, PublicKeyToken=null' or one of its dependencies." (src: lab/2054970/SWARM.md)
- NotProton run logs  followed by `=== game exited status=143, killing wine prefix ===` indicating SIGTERM shutdown. "=== termination signal received, killing wine prefix ===" (src: lab/2054970/SWARM.md)
- NotProton run shows \\Registry\\Machine\\System\\CurrentControlSet\\Services\\winebth": c00000e5` and `0038:fixme:service:scmdatabase_autostart_services Auto-start service L"winebth" failed to start: 1359` for Bluetooth driver. "00b4:err:ntoskrnl:ZwLoadDriver failed to create driver L"\\Registry\\Machine\\System\\CurrentControlSet\\Services\\winebth": c00000e5" (src: lab/2054970/SWARM.md)
- NotProton Metal HUD logs show highly inconsistent frame times  indicating severe stutter. "6460,5748.58,9166.47,109.72,0.00,130.48,79.49,128.88,88.03,131.30,92.37,101.75,82.35,123.63,100.56,118.33,87.42,116.64,98.13,111.97,88.30,124.40,87.34" (src: lab/2054970/SWARM.md)
- NotProton overlay design document (notproton-overlay-design-nov08.md) describes recipe and re-apply process after NotProton/CrossOver updates as of 2026-11-08. (src: INDEX.md)
- NotProton overlay system uses knowledge/notproton-overlay.json and tools/notproton-overlay.py with --check/--apply to persist lab changes across updates, with state in lab/notproton-overlay-state.json. (src: notproton-overlay-design-nov08.md)
- Mullion lane handler is tools/notproton-mullion.py; overlay restores lib/dxmt (archive-off build) from previous Mullion runner when newest loses it. (src: notproton-overlay-design-nov08.md)
- Overlay test validates with scratch update: new fex runner 41099 + NotProton 1.2.2, deleted runner/tool/dxmt; --apply restores; second apply is no-op. (src: notproton-overlay-design-nov08.md)

## Superseded
- (none yet)

## Sources
- Parent: [[notproton]]
Related: [[crossover]] [[d3dmetal]] [[dragons-dogma-2]] [[dxmt]] [[mullion]] [[notproton]]
