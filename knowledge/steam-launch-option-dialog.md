# Steam launch-option dialog blocks game-lab (Icarus)
Games with 2+ launch options (Icarus DX11/DX12) show a dialog on steam://rungameid; game-lab sees "no-launch". Scripted clicking needs Accessibility (osascript -25211, Quartz module missing) — user-only. Fix: user ticks "Always use this option". Idea: game-lab could preset the default option in localconfig/appinfo or skip such games.

## Correction 2026-10-31: Space Engineers 2 (1133870) is an EULA, not a launch-option dialog
lab/1133870/shot-20261029-225131-02.png shows Keen Software House's "EULA ... Accept / Cancel" dialog (the empty "reason" was a lab bookkeeping gap; the lab/1133870/NEEDS-USER text was a copy of the Icarus note). EULA/terms acceptance must never be scripted or pre-set (rule: no bypassing EULA dialogs), so there is no script route. The user must click Accept once in Steam. The preset-default-launch-option route (localconfig.vdf, Steam closed, backup) applies only to real launch-option choosers such as Icarus (1149460); `set_launch_option` in game-lab.py already edits localconfig.

## 2026-10-31 route research (Icarus 1149460) — result: custom LaunchOptions does NOT skip the chooser
- Tested: Steam quit, `LaunchOptions "CX_GRAPHICS_BACKEND=dxmt %command%"` set via set_launch_option, Steam restarted, `game-lab.py run 1149460 240` -> chooser still shown (lab/1149460/shot-20261031-053124-03.png; console_log "LaunchApp waiting for user response to ShowLaunchOption"). So the CMS2021 case was different (its dialog went away for another reason).
- Where "Always use this option" lives (read from steamui/sp.js, Steam client JS): NOT localconfig.vdf. It is a Steam Cloud-storage key (userdata/<id>/config/cloudstorage/cloud-storage-namespace-1.json) named
  `Apps\<appid>\DefaultLaunchOption\<hex>` with value = string of the chosen `nIndex` (0-based; e.g. "0" = DX11). `<hex>` = unsigned-32 hex of Java-style string hash h=(h*31+c)|0 over `JSON.stringify(launchOptionsArray)`; the array is the client's decoded launch-option objects (fields nIndex, eType, strDescription, strGameName, ... exact field set/order unknown). If stored index >= options.length the key is removed.
- Entry format in that file: `["key",{"key":"...","timestamp":<unix>,"value":"0","version":"<n>"}]` (see showcases entries). Edit only with Steam closed; back up; also adjust cloud-storage-namespace-1.modified.json if needed.
- Blocker for completing: exact JSON.stringify of the options array is unknown (needs capture, e.g. user clicks "Always use this option" once on any 2-option game and we diff the new key; or CEF debugger, which needs a debug flag file = not done). Also Icarus has a pending 2.4 GB update (StateFlags 6) so a launch cannot be proven until it finishes.
- Next step: after the Icarus update finishes, try computing hash candidates from appinfo launch entries (Icarus: 2 options) and see whether the chooser vanishes. A script-side alternative is `steam://launch/<appid>/dialog`, untested.

- 2026-10-31 later run: gate not met (Icarus StateFlags 6, 0/2.48 GB downloaded; Steam running). Cloud-key write deferred; still needs exact options JSON capture.
- 2026-10-31 retry: gate still not met (StateFlags 6); nothing written.

## 2026-10-31 11:xx attempt (task 20261031-1005-icarus-update-and-launchkey)
- Route 1 (AutoUpdateBehavior "2" in appmanifest_1149460.acf, Steam quit, backup lab/1149460/appmanifest_1149460.acf.bak-20261031-110814, Steam restarted): no "AppID 1149460 update started" line in content_log within ~12 min. Failed. Manifest left at "2".
- Route 2 (`open steam://rungameid/1149460`): content_log/console_log show "LaunchApp changed task to ShowLaunchOption" then "waiting for user response" — the chooser, not an update start. Failed. Steam quit afterwards to close the chooser, then restarted.
- Launch-option key: sp.js (steamui/sp.js, 16 MB) has the builder: `f(E,C)`: `V = Yz(JSON.stringify(C))` (Yz = Java-style int32 string hash), `z = (V<0 ? 2^32+V : V).toString(16)`, key = `Apps\<appid>\DefaultLaunchOption\<z>`. `C` comes from `SteamClient.Apps.GetLaunchOptionsForApp(appid)`, i.e. objects built by the native client; their exact field set and key order are not in the JS, so the hash input cannot be reproduced. Not computed; nothing written to cloud-storage-namespace-1.json.
- Still needed: capture the real options JSON (a user "Always use this option" click on any 2-option game, then diff the new key), or a native-side dump of GetLaunchOptionsForApp.

## 2026-11-01 route that works: detect + click (supervisor)
- Detection without UI: Steam console_log line `GameAction [AppID <id>, ...] : LaunchApp waiting for user response to ShowLaunchOption`
  (EULA prompts are a different task and are never matched). `game-lab.py steam_chooser_waiting(appid, since)`.
- Press Play: real mouse click via the shot daemon at lab/<appid>/chooser-click ("x y" screen points = screenshot px / 2),
  only while Steam is frontmost; max 2 clicks per run. ICARUS point: 952 736 (DX11 preselected). Proven manually 09:01
  (menu at 60 fps); the automatic measured run is pending (needs the user away; status retry-chooser).
- The cloud-storage DefaultLaunchOption key route is no longer needed.

## Update 2026-11-01 21:00
- Runner guard `lab_stop_repeat_nolaunch` (runner.py): 3 no-launch results in a row with the same cause stop requeueing and write lab/<id>/NEEDS-USER.
- Web check (2026-11-01): no Valve doc for `steam://launch/<appid>/dialog`; community reports say the DX choice is often game-specific (`-force-d3d11`, `-force-d3d12`) and a "remember my choice" tick is unreliable. Sources: https://developer.valvesoftware.com/wiki/Command_line_options_(Steam) ; https://steamcommunity.com/app/921800/discussions/0/3040481757532449796/ ; https://steamcommunity.com/app/3564740/discussions/0/684111558794942152/

## 2026-11-03 non-UI route check (Icarus 1149460) — result: not proven, game not installed
- Code already uses the non-UI route: `launch_url('1149460')` returns `steam://launch/1149460/option1` (appinfo: option1 = DX11, option2 = DX12 with -dx12, both types unique), and `run()` opens it with `open -g`. No change made.
- The 11-01 runs (no `steam://` line in their logs) show the chooser anyway, so whether `steam://launch/<id>/option1` skips it is still unproven on this Mac.
- Blocker for the proof: ICARUS is not installed. `steamapps/common/1149460` and `appmanifest_1149460.acf` are gone; state.json has `"removed": "2026-11-01T21:43:53"`. Last manifest (backup 10-31): 54 GB installed, StateFlags 6, 2.48 GB pending. A launch test needs a reinstall (~2.5 GB+ download), which was not started unattended.
- Next: reinstall ICARUS (user go-ahead), then `python3 tools/game-lab.py run 1149460 240` with the user away. Pass = `fps_avg` non-null. If the chooser still appears, the cloud-key route (DefaultLaunchOption) is the next non-UI candidate, still unsolved (no captured key).

## 2026-11-09 note: DD2 "no launch x3: unknown" was not a launch-option chooser
DD2 has one launch option; the 11-08 no-launch streak came from a half-quit Steam (fixed 2026-11-08 10:55 by steam_ensure restarting a logged-off Steam). On 2026-11-09 07:4x DD2 is launching in the lab (Wine/mullion processes running), lab/2054970/NEEDS-USER is absent (renamed NO-LAUNCH.md.old-1108), state.json status is "testing". No script change needed. (src: lab/2054970/NO-LAUNCH.md.old-1108, lab/state.json, lab/AGREEMENTS none)
