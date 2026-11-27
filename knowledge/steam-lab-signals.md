# Steam signals the game lab relies on (2026-10-31)
- **Download progress: use `~/Library/Application Support/Steam/logs/content_log.txt`, not the .acf.** The appmanifest
  `BytesDownloaded` stayed 0 for 50 min while Lost Ark downloaded 131 GB at ~370 Mbps ("AppID N update started : download
  0/131008714000", then "Current download rate: 3xx Mbps"). Lines: `preallocated`, `update started`, `finished update`,
  `update canceled`, `Update delayed for N secs`. `game-lab.py progress` now reports `steam_started`, `steam_total_gb`,
  `steam_last_activity_min`; runner drops a game as not-owned only if no Steam activity after 15 min.
- **Not owned = no content_log line at all** for the appid after install (Airline Manager 1641650, Airport Control 27 Demo).
- **Two Steam accounts on this Mac** (active = AutoLogin in config/loginusers.vdf, account id = steamid64 - <steamid>).
  `appcache/librarycache` is shared across accounts. Paid games of the other account download via family sharing (ICARUS,
  BG3); free games and demos do not (family sharing excludes free titles). Filter: `game-lab.account_knows()` = appid in
  the active account's userdata/<id>/config/localconfig.vdf.
- **"Update delayed for 536485 secs"**: Steam schedules auto-updates for unplayed games days out; waiting for StateFlags 4
  never ends (ICARUS stalled two tasks). Triggers to test: AutoUpdateBehavior "2" (HighPriority per Steambrew enum,
  0 Always / 1 Launch / 2 HighPriority; community-mapped, unofficial) or launching via steam://rungameid.
- **Anti-cheat filter:** lab skips AreWeAntiCheatYet Broken/Denied and anything with EAC/BattlEye/Vanguard/EA AC
  (Linux "Supported" needs Linux-only runtimes; see anticheat-matrix.md). Cache: lab/awacy-games.json (weekly refresh).
Sources: https://docs.steambrew.app/plugins/ts/client/src/enumerations/EAppAutoUpdateBehavior ,
https://techfuelhq.com/gaming/steam-slow-download-speed-2026/ , https://steamdb.com/en/articles/steam-family-sharing-complete-guide ,
https://raw.githubusercontent.com/AreWeAntiCheatYet/AreWeAntiCheatYet/HEAD/games.json
- **Steam can die mid-download (2026-10-31 12:11):** console_log shows "stalled cross-thread pipe ... Broken pipe" then "Shutdown"; content_log goes fully silent (no lines for any app). Nothing restarted it, and the lab dropped Tower of Fantasy (40/108 GB) 3 h later as "stalled". The runner now restarts Steam (`open -g -a Steam`) whenever a lab download is active and `pgrep -x steam_osx` fails. No Valve report found for this exact error.

## Steam stops a download by itself (2026-11-01, Tower of Fantasy 2064650)
- content_log: `update canceled : Staged file validation failed (874 missing, 123 corrupt)` then
  `scheduler finished : removed from schedule (result Corrupt update files, state 0x602)`. The .acf shows
  StateFlags 1538 = UpdateRequired|UpdatePaused|UpdateStarted and BytesDownloaded == BytesToDownload (misleading).
- Nothing retries it: Steam leaves it paused. Fix that worked: quit Steam, set the .acf StateFlags to 1026, start Steam
  (`game-lab.py resume APPID`). Steam re-validated, kept 22 of 116 GB staged, and resumed downloading within 1 min.
- `update canceled : Priority` / `Disabled` = pre-empted by another app, not a failure.
- On the DST night (first Sunday of Nov) content_log/runner.log local times repeat 01:00-01:59; strptime().timestamp()
  takes the first (EDT) reading. Out-of-order log lines that night are the clock, not a bug.
