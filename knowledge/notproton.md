# NotProton (updated 2026-10-29)
NotProtonNot/NotProton: macOS app that runs Steam/Windows games like Steam Play using CrossOver-based runners (FEX or Rosetta) with DXMT/D3DMetal; user's main launcher for Enshrouded.

## Current state
- **v1.2.3 released 2026-10-29** (commit 1c851b6): hotfix for Steam CEG games (CEG checks the Steam install path; this is the #270 fix), slightly faster launch (@ElfariaKensington), German/French localization (@akeschmidi). No CrossOver/runner hash or issue numbers in notes; "More to come". Not installed here (installed 1.2.1; Enshrouded not affected; runner notproton-fex-41073 is separate from the app version, so no hash match could be shown). Release assets (4) not listable via fetch.
- Latest release v1.2.2 (2026-10-27): adds custom-executable support (old Steam DRM / CEG) + Winetricks UI. Installed here: 1.2.1 (no update needed for Enshrouded).
- 1.2.1: FEX/Rosetta defaults changed: reduced x87 precision on (helps 32-bit games; per-game toggle if odd behaviour), AVX2 on by default (Intel/Rosetta runners only). 1.2.1 drops launch-option env -> use LaunchAgents/launchctl setenv for env (MVK_*, etc.). 1.1.8 added CrossOver Preview 20261015 support. 1.0.3 was ad-hoc signed and macOS 27.2 refused to launch it (#52; maintainer planned Developer ID).
- Runner here: `notproton-fex-41073` = crossover-27.0.0.41073-fex (FEX, DXMT bundle). Runners at ~/Library/Application Support/notproton/runners/*/CrossOver.
- Main after v1.2.2: only localization (de/fr), NTFS warning, PR #266 launch-overhead reduction (merged), commit 1a1f9fc (Steam shim CEG fix, 4 commits after v1.2.2, unreleased). Maintainer said "larger update this week" (10-28) and native macOS Game Mode within a week of 10-20; not shipped; PRs #156, #90 (Game Mode) open. Decided not to build our own Game Mode (duplicate).
- Other open PRs/requests: #267 (D3DMetal/GPTK version switcher, MetalFX), #268/#269 audio switcher.

## Known bugs and fixes
- **Steam without injection (2026-11-04)**: NotProton works only when Steam starts via `/Applications/Steam.app` (Info.plist LSEnvironment `DYLD_INSERT_LIBRARIES=.../notproton.dylib`). Steam started any other way (bare `Steam.AppBundle/Steam/Contents/MacOS/steam_osx`, or Steam's own `-no-cef-sandbox` relaunch) registers no compat tools: compat_log lacks `Registering tool notproton-*`, Windows games resolve to `0 mounted depots` (installed apps lose their depot, new installs become empty "Fully Installed" folders), and `steam://rungameid` does nothing. Check: `lsof -p $(pgrep -x steam_osx) | grep -c notproton` > 0, or `tools/game-lab.py steam-check`. `open -a Steam`/`quit app "Steam"` -600 = an orphaned `gameoverlayui` (dead `-steampid`) holding the /Applications/Steam.app identity; kill it, then quit via `open steam://exit`. Same symptom upstream: NotProtonNot/NotProton#92.
- #270 Lara Croft and the Guardian of Light: crash entering a level on 1.2.2 (works in plain CrossOver/Preview). Cause found by maintainer 10-28: Steam shim; workaround Steam "Verify File Integrity"; fix 1a1f9fc on main, unreleased (CI run 40732496865). Issue open while reporter tests. Likely helps other CEG titles.
- #264 Deadlock: crashes before intro video on 1.2.1/1.2.2; works on CX 26.3. Possibly M1-family only (M1 Pro reporter on macOS 27.2: fps drop then freeze; M4 Air macOS 27.0.1 fine). This Mac is M1 Max. Maintainer reproduced once, will test base M1. CX_GRAPHICS_BACKEND=dxmt: audio, black screen. OPEN.
- #263 scroll wheel: each notch skips several weapons in NotProton only (Alien Isolation, System Shock remake); menus fine. Same winemac driver file in CX Preview and NotProton; no distinguishing registry key. Candidate fix `"UsePreciseScrolling"="n"` under HKCU\Software\Wine\Mac Driver (untested). Maintainer said (10-28) will reproduce. OPEN.
- #256 DMC3 loading screen: CLOSED; missing GStreamer codecs in stock CrossOver; workaround patch a CrossOver copy with MathiasKowoll MacGameVideoFix (archived) / MacGameFix; proper fix next major release.
- #252 DualSense adaptive triggers only after USB hotplug (workaround: connect at main menu); #257 single Dock icon (plugin system); #185 saves on NTFS drives broken (Tuxera driver bug; fix in coming update); #122 fullscreen, #144 launch from Games app, #221 open, not relevant here.
- Env gotchas: SDL_JOYSTICK_MFI=0 via LaunchAgent fixes double controller input.

## Local setup
- Logs: ~/Library/Application Support/notproton/launchers/1203620/notproton-wine.log (MVK stderr), .../compatdata/1203620/notproton-run.log, ~/Library/Application Support/mvk-perf/install.log.
- Wheel probe: ~/src/wheel-probe (README.md): Win32 WM_MOUSEWHEEL logger + Swift CGEvent generator; `./run.sh cx cx` then `./run.sh np np`. Blocked: probe window never gets focus in agent session; user must run with window focused. Follow-up task ~/claude-queue/tasks/20261028-1100-notproton-263-wheel-probe.md.
- Regression rows are tracked in ~/src/GAME-COMPAT.md section "NotProton regressions vs CrossOver 26.3".

## Open questions
- Release with 1a1f9fc / Game Mode / big update? Is #264 M1-specific (test needs Deadlock owned)? Does UsePreciseScrolling=n fix #263?
- Does NotProton plugin system (Dock icon) land?

## Key links
https://github.com/NotProtonNot/NotProton/releases releases (v1.2.2)
https://github.com/NotProtonNot/NotProton/issues/264 Deadlock crash
https://github.com/NotProtonNot/NotProton/issues/263 scroll wheel bug
https://github.com/NotProtonNot/NotProton/issues/270 Lara Croft crash
https://github.com/NotProtonNot/NotProton/commit/1a1f9fc555ee98e08d683885b7c4ad12810bf54d CEG shim fix
https://github.com/NotProtonNot/NotProton/pull/267 GPTK switcher PR
https://www.ithinkdiff.com/notproton-steam-play-macos overview article

## Xipzer/mac-windows-gaming docs/NOTPROTON.md check (2026-10-28)
- (a) Blank Win32 dialog = SIP strips DYLD_* in /bin/sh; fix is DYLD_FALLBACK_LIBRARY_PATH inside per-game launcher. (b) WINEMSYNC=0 default (msync hung UE games); opt in via `%command% WINEMSYNC=1` (vars go AFTER %command%, else OS Error 260). (c) Keep Valve's real steamclient64.dll (SteamStub checks it; replacing gives "Application load error 3:0000065432"); routing via ntdll detour.
- Compared with sandbox ~/sandbox/evaluate-wovengames-pixelport/.../feats/compat_run.sh (WovenGames, not NotProton itself): already sets DYLD_FALLBACK_LIBRARY_PATH in launcher (line ~829) and WINEMSYNC default 0 for CrossOver runners (1 only for selfbuilt). It stages steamclient64.dll from a bridge dir (not verified to be Valve's original). No change made; no GAME-COMPAT hang/blank-dialog row matched.
- 2026-10-29 prefix check: all local prefixes healthy (17-18.6k keys); in-process-gpu test needs user visual check
