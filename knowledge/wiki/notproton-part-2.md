---
type: tool
title: NotProton (Steam compat tool for macOS): Part (2)
aliases: ["notproton-part-2"]
tools: ["crossover", "d3dmetal", "dxmt", "notproton", "rosetta"]
games: []
status: partial
updated: 2026-11-10
sources: ["escapp-wine-patches.md", "highball-maintainer-findings-oct29.md", "icarus-1149460.md", "lab-coexistence-mode.md", "macos27-steam-pcblist-transport-error.md", "measured-results-pipelines.md", "new-wrappers-oct31-2026.md", "oct29-late-mvk-wine-hang.md", "oct30-deadlock-crossprocess-iosurface.md", "scout-finds-nov03.md", "steam-bridge-msync-oct29.md", "steam-ui-prefix-winemac-oct29z.md"]
---
# NotProton (Steam compat tool for macOS): Part (2)

## Current
- NotProton's wow64cpu uses lretq (far-return) like EscApp patch 0002, mitigating random 32-bit crashes under Rosetta (~1 in 4 starts). (src: escapp-wine-patches.md)
- NotProton's xinput1_3 differs from EscApp patch 0012 (binary-only, unproven). (src: escapp-wine-patches.md)
- NotProton runner  uses Wine 11.17 (src: highball-maintainer-findings-oct29.md) "CX Preview 20261015 and NotProton runner crossover-27.0.0.41073-fex are both Wine 11.17." (src: highball-maintainer-findings-oct29.md)
- NotProton launchers do not enable WINEMSYNC by default; the defaults‑fex list is empty, so msync is off unless manually set (src: highball-maintainer-findings-oct29.md) (src: highball-maintainer-findings-oct29.md)
- NotProton‑fex‑41073 + DXMT can achieve 60 FPS menu performance on M1 Max in ICARUS (menu only) (src: icarus-1149460.md)
- NotProton’s wineserver‑arm64 binary path includes a space, causing stop scripts to miss it and leave games running (src: icarus-1149460.md)
- The launch chooser can block measured runs; fixing it via game‑lab.py’s stop_game and click_chooser resolves the issue (src: icarus-1149460.md)
- Claims of  were unverified; actual problems were the wineserver‑arm64 path and chooser blockage "Wine already running claim was unverified; the real bugs were (1) the lab's stop step never matched notproton's wineserver-arm64 (path has a space), so games stayed open, and (2) the chooser blocked every measured run." (src: icarus-1149460.md)
- Wine game processes launched by NotProton reside in temporary folders like /var/folders/.../winetemp-<n>/<game>.exe, not under /notproton/runners/. ps -o comm=` gives the Windows path (C:\... or S:\steamapps\...)." (src: lab-coexistence-mode.md)
- labguard.js isLab() now matches paths /notproton/runners|launchers/, /winetemp-, or a drive‑letter path for NotProton processes. (src: lab-coexistence-mode.md)
- When NotProton launches a game but no game windows are detected, the lab reports fps with game_windows_seen 0 and captures the empty Lab Screen. (src: lab-coexistence-mode.md)
- NotProton.app has no embedded wine; it uses the CX Preview runner. (src: macos27-steam-pcblist-transport-error.md)
- CrossOver Preview on macOS 27.2 does not reproduce the Steam transport error 0x3008/0x3016 (tested with fresh prefix, Steam files copied). err:nsi` lines, no 0x3008/0x3016 anywhere in Steam logs" (src: macos27-steam-pcblist-transport-error.md)
- The Wine loader in CrossOver Preview is unsigned, so DYLD_INSERT_LIBRARIES would not be stripped if needed for NotProton. code object is not signed at all"), so DYLD_INSERT_LIBRARIES would not be stripped here if it were needed." (src: macos27-steam-pcblist-transport-error.md)
- NotProton's launcher redirects stdout/stderr to  via `exec > notproton-wine.log 2>&1`. "NotProton's launcher does `exec > notproton-wine.log 2>&1`, so they land in launchers/APPID/notproton-wine.log." (src: measured-results-pipelines.md)
- Environment variables set via  require Steam restart to reach NotProton-launched games because games inherit environment from Steam. "games inherit from Steam, so Steam must be restarted after setenv (verified: `ps eww` of new steam_osx shows all HUD_ENV vars; not before)." (src: measured-results-pipelines.md)
- Metal HUD values are redacted as  in `log stream`; actual frame timing numbers appear on the game's STDERR in format `metal-HUD: frame#,a,b,(present_ms,gpu_ms)*`. "`log stream` redacts HUD values (); real numbers are NSLog lines on the game's STDERR" (src: measured-results-pipelines.md)
- works headless without sudo and provides per-process present timestamps via `ca-client-present-request` table for FPS calculation. " works headless (no sudo). Table `ca-client-present-request` has per-process present timestamps (ns, with pid via ref'd <process>); deltas -> fps." (src: measured-results-pipelines.md)
- game-lab.py attaches xctrace to the busiest wine64-preloader 90 seconds after Wine starts (60-second window) as a fallback when Metal HUD yields zero samples (). "game-lab.py `run` attaches xctrace to busiest wine64-preloader 90 s after Wine starts (60 s window) and uses it when HUD gives 0 samples ()." (src: measured-results-pipelines.md)
- armax9/notproton-bottlepatch enables NotProton to launch from an existing CrossOver bottle without patching CrossOver (2026-10-31) (src: new-wrappers-oct31-2026.md)
- NotProton bridge ntdll imports ntdll_get_dos_file_name/ntdll_get_unix_file_name; absent in Wine 10 ntdll.so. (src: oct29-late-mvk-wine-hang.md)
- NotProton #264 Deadlock fix: root cause = game picked its Vulkan path, shader compilation failed; fix = delete game prefix, launch with forced D3DMetal (not DXMT-black-screen path first time); afterwards DXMT also works. Confirmed on M1 Max. (src: oct30-deadlock-crossprocess-iosurface.md)
- NotProton #270 Lara Croft GoL fixed by commit 1a1f9fc; apply by deleting prefix and Verify File Integrity; included in later builds. (src: oct30-deadlock-crossprocess-iosurface.md)
- notproton-fpslimit provides a Metal hardware‑paced FPS limiter for NotProton. (src: scout-finds-nov03.md)
- WINEMSYNC=1 reduces CPU time spent in NtWaitForMultipleObjects from 36‑57% to 18% and improves p99 frame time to 16.67 ms in Dishonored 2 (DX11). (src: steam-bridge-msync-oct29.md)
- A custom steamclient64.dll stub + x86_64 .so can forward to macOS Steam's steamclient.dylib, providing Steam Input (DualSense triggers) and achievements without the Windows Steam client. (src: steam-bridge-msync-oct29.md)
- Steam steamwebhelper only draws on macOS Wine with  (Adega patches kernelbase to append args via ADEGA_APPEND_ARGS). "Steam steamwebhelper only draws on macOS Wine with  (Adega patches kernelbase to append args via ADEGA_APPEND_ARGS)." (src: steam-ui-prefix-winemac-oct29z.md)
- A winemac bug causing blank Steam menus, black store, and quarter‑size UI was fixed upstream in dappermint/winecx commit d711b81 (runtime 4.7.4/4.8.1). (src: steam-ui-prefix-winemac-oct29z.md)
- Incomplete Steam prefixes lacking rsaenh or nsiproxy cause cert errors 0x28/0x3008; running  restores a normal ~17 k‑key system.reg. "Incomplete prefix (few reg keys, no wineboot -u): rsaenh unregistered -> Steam cert error 0x28; nsiproxy missing -> Steam 0x3008. Fix: . Normal system.reg ~17k keys." (src: steam-ui-prefix-winemac-oct29z.md)

## Superseded
- (none yet)

## Sources
- Parent: [[notproton]]
Related: [[crossover]] [[d3dmetal]] [[dxmt]] [[notproton]] [[rosetta]]
