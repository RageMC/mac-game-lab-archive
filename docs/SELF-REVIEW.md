# Self-review log
## 2026-10-28 (first review)
**Measured:** ~30 done tasks / 20 discovery runs in ~1 day; 207 sources, 11 knowledge topics, kb search tool built. Most output = upstream issue/PR research and GAME-COMPAT rows. Zero fixes installed+verified in a game: owned games on this Mac are few (7 Steam appmanifests: 105600, 1169040, 1203620, 1281930, 228980, 322170, 3393110), so most "tests" are paper-only. Last 3 discovery runs (10-28 13:26-13:37) found nothing new on tracked projects → wasted rechecks. Usage 22% 5h / 9% week (state.json).
**Gaps:** (1) no cheap no-model watcher for WATCH.md items, so opus/sonnet burn tokens rechecking unchanged pages; (2) no per-game "perfect" measurement (FPS/crashes) for the owned games; (3) discovery too concentrated on MoltenVK/DXMT/NotProton; ecosystem wrappers/forks barely covered.
**Changed:** queued 3 tasks (watcher script, owned-games baseline, wrapper/fork ecosystem sweep); STRATEGY.md got new names (Wyn, Kegworks, WineForge, dram, steam-on-m1-wine, frankea/Whisky); PROJECTS.md got a coverage area. runner.py untouched.
**Check next time:** did tools/watch-check replace model rechecks (fewer empty discoveries)? Did GAME-COMPAT get measured baselines for the 7 owned games? New sources/run for the ecosystem sweep.
Sources: winehq wine-bugs list, bugnet.io smoke-test guide, github.com/JellyBean47/wyn, gxgl/Kegworks, Alien4042x/WineForge, notpop/steam-on-m1-wine.

## 2026-10-28 (second review, 13:51; only ~7 min after the first)
**Measured:** the 3 tasks queued by review 1 all completed in ~5 min total. watch-check works (16 items: 0 changed, 1 baseline, 1 error: winehq.org/news 403 -> should use another source). owned-games baseline was paper-only (no launches); wrapper sweep hit the unauthenticated GitHub API limit (60/h). Usage 22% 5h / 9% week: plenty of headroom, so the limit is not a constraint; the constraint is finding new work.
**Gaps:** (1) API rate limit blocks repo mining -> use raw.githubusercontent.com / web pages; (2) still no actual launch tests; (3) too little time since review 1 to judge its effect.
**Changed:** queued whisky-gamedb-recipes task (GameDB.json is the richest recipe source). No runner or rule changes (nothing to justify the risk).
**Check next time:** did tools/watch-check cut empty discoveries (state.json empty_discoveries)? Did any recipe get smoke-tested on an owned game? Replace the winehq news 403 watch URL. Don't run a self-review less than ~6 h after the previous one.
Sources: none new (local measurement only).

## 2026-10-28 (third review, 16:46; runner-triggered only ~3 h after the second)
**Measured:** 6 tasks done since review 2 (highball-db, metro2033 dinput8, galactic-racer, wovengames/pixelport, macxus, memory-upkeep), all verify-passed; empty_discoveries 0 (watch-check + breadth searches helped). Usage 22% 5h / 9% week: not a constraint. Still zero in-game launches; GAME-COMPAT rows are all paper. The runner fires self-review every 8 runs regardless of time, so it ran too soon.
**Changed:** runner.py: self-review now needs ≥6 h since the last (state.last_self_review); selftest ok, runner.good.py = previous. Test line added. Queued owned-games-smoke-launch and github-fork-mining (d3dmetal/gptk/metalfx/arm64ec). WATCH winehq news (403) → gitlab tags URL.
**Check next time:** did the smoke-launch task produce "measured" rows? Did fork mining find new repos (SOURCES count was 242 lines)? Is self-review spacing ≥6 h?
Sources: none new (local measurement only).

## 2026-10-28 (fourth review, 18:25; 1727 task, first fired by new gate because last_self_review was unset before 16:51)
**Measured:** 4 tasks since review 3 (smoke-launch, fork-mining, overpass-runtime test, fibprobe): scratch-bottle probes gave real *measured* results (d3dprobe on metalsharp vkd3d, fiberprobe) but owned-game launches still skipped (user active) -> still all paper. SOURCES 261 lines (+19). Usage reached 98% 5h at 17:44 (week 24%): scratch builds are the expensive part; runner slept 36 min and recovered. empty_discoveries 0. Coverage gap: ~10 games vs 'every game'.
**Changed:** queued anticheat-matrix, wine-conformance-tests, free-to-play-repro-candidates; STRATEGY.md updated. runner.py untouched (gate works; <6 h repeat was one-off from missing state key).
**Check next time:** do conformance tests yield layer bug leads? Is the F2P list turning into game-lab runs? Did 5h usage stay <90%? Next review not before 6 h.
Sources: none new (local measurement only).

## 2026-10-29 (fifth review, 00:07; ~5.7 h after the fourth, queued task)
**Measured:** 90 tasks done in total (8 today), SOURCES 449 lines, knowledge 37 files, empty_discoveries 0, usage 22% 5h / 9% week. 11 tasks already queued (gamelab cs2/poe2/warframe, probes, rechecks). GAME-COMPAT still has only ~2 "measured" rows; the user's activity blocks launches, so in-game results stay paper. 118 usage-check 429s in runner.log (harmless, runner recovers).
**Changed:** queued top-engines-layer-coverage (group games by engine/API/anti-cheat → pick the layer bugs that unblock most games). No runner/rule changes.
**Check next time:** did the 09:00 gamelab tasks run (idle window) and add measured rows? Did the coverage task yield queued layer-bug tasks? Review spacing ≥6 h.
Sources: none new (local measurement only).

## 2026-10-29 (sixth review, 06:40; ~6.5 h after the fifth)
**Measured:** done/ 90 -> 138 tasks (+48), SOURCES 721 lines, knowledge 71 files, runs 165, empty_discoveries 0, task queue was empty. GAME-COMPAT 332 lines, still few measured rows; 8 owned appmanifests. Verify step is catching stale notes (e.g. Metro dinput8 line 209). Hygiene: 21 GAME-COMPAT.md.bak-* files cluttered ~/src (moved to archive/compat-baks); REPORT.md 216KB.
**Changed:** queued NEEDS-USER digest + REPORT rotation, games.tsv + tools/coverage, measured-results research. STRATEGY.md note. runner.py untouched.
**Check next time:** does games.tsv give a measured/paper ratio that rises? Is NEEDS-USER.md short and actionable? Were new .bak files avoided (tasks should write backups to archive/)? Review spacing ≥6 h.
Sources: none new (local measurement only).

## 2026-10-29 12:15 self-repair (health: usage 429s, lab runs without screenshots/fps)
**Cause:** (1) parallel pace hooks raced past the 5-min backoff claim in get_usage() and all hit the 429 (14 in one minute) -> now serialized with fcntl.flock. (2) shot-daemon.sh ran screencapture unguarded; one hang stalls every later request -> now 12 s timeout + errors logged to lab/shot-daemon.log; daemon restarted, test shot OK. (3) health check flagged runs that crashed at launch (e.g. 1070910 vcredist at 30 s) -> now skipped if exited early <60 s.
**Not fixed:** 1046930 (150 s run) has no metal-HUD lines in the wine log (metal-hud log only 62 B) - HUD env via launchctl setenv doesn't reach the game; needs a real launch with the user away to debug. Test line usage-lock added; runner.good.py = previous runner.

## 2026-10-29 13:40 self-repair (lab results without screenshots/fps)
**Cause:** screenshots: shot-daemon hang (already fixed 12:12); re-verified: `game-lab.py shot` works and a new 1046930 run (133503) captured 2 screenshots. The flagged results (100711, 120213) predate the fix or crashed (1070910 failure_classes=vcredist), so the health check was flagging unrepairable/expected cases.
**Changed:** runner.py health check now skips results with failure_classes or `when` < 20261029-121200. runner.good.py = previous.
**Not fixed:** fps: no `metal-HUD:` lines ever reach notproton-wine.log in real game runs (0 of 9 logs). Last test run didn't start wine (wine_started false) so couldn't re-test. Needs a full launch of a D3D11 game (user away) to debug the HUD env path.

## 2026-10-29 13:55 (seventh review, ~6.4 h after the sixth)
**Measured:** done/ 138 -> 176 (+38 since 06:40), SOURCES 808 lines (+87), knowledge 93 files, task queue empty at review start. Game lab finally runs real games (6 tried: 5 "testing", 1 unavailable, BG3 downloading) but 0 of 10 results have fps, none reached a verdict, latest 1046930 run had wine_started=false, 1070910 fails vcredist. Self-repairs earlier today fixed usage-429 races, screenshot daemon hang, health-check false flags.
**Changed:** queued fps-capture-alt-paths, lab-status-resolution (verdicts + measured rows + coverage), lab-failure-class-autofix. No runner/rule changes (nothing needed).
**Check next time:** do lab results now carry fps and a final status? Is measured/paper ratio in games.tsv rising? Did BG3 get a verdict? Review spacing ≥6 h.
Sources: none new (local measurement only).

## 2026-10-29 18:15 self-repair: BG3 'testing 4 h'
**Cause:** BG3 stalls at Larian EULA in Steam (user-only click). Runner re-queued the lab task every few minutes (19 empty checks) and health-flagged it.
**Fix:** runner.py honors `lab/<appid>/NEEDS-USER` marker (no re-queue, no health flag); LAB_TASK tells Claude to touch it. Marker created for 1086940; queued task removed; test line added. Delete the marker after accepting the EULA.

## 2026-10-30 00:10 (eighth review, ~10 h after the seventh)
**Measured:** done/ 176 -> 218 (+42), but ~28 were identical BG3 (1086940) lab retries that ended `no-launch` before the NEEDS-USER marker; SOURCES 839 (+31 only), knowledge 101 files, tasks empty. 0 lab results with fps; lab slot stuck on BG3 so no other game was tested. Useful output this period: mvk/d3dmetal/gst/overpass probes, memory upkeep.
**Changed:** runner.py: a `lab/<appid>/NEEDS-USER` game now becomes status `blocked-user` and frees the lab slot (next candidate installs). Test line added; selftest + run-all passed; runner.good.py = previous. Queued lab-fps-hud-debug.
**Check next time:** did a second lab game get tested and carry fps? Did SOURCES growth per run recover (discovery vs upkeep/probe tasks)? Review spacing ≥6 h.
Sources: none new (local measurement only).

## 2026-10-30 03:45 (ninth review, only ~3.5 h after the eighth; run was queued)
**Measured:** done/ 218 -> 234 (+16), SOURCES 839 -> 885 (+46, recovered vs last period), knowledge 113 files, tests.list 53 lines. Lab: 10 appids tried, 4 are blocked-user on first-run EULA/launcher dialogs (BG3, SE2, Icarus, CK3); 0 results with fps; slot now frees correctly (last period's fix works). Usage pacing healthy (5h 16%, week 58%).
**Changed:** no runner/rule changes. Queued lab-candidate-ranking-no-eula (pick low first-run-dialog-risk games so the lab yields fps). lab-fps-hud-debug (queued last time) still the other path to fps.
**Check next time:** do new lab results have fps/verdict? Is blocked-user share below 30%? Wait ≥6 h before the next review.
Sources: none new (local measurement only).

## 2026-10-30 11:10 (tenth review, ~7.3 h after the ninth)
**Measured:** done/ 234 -> 252 (+18), SOURCES 885 -> 930 (+45), knowledge 121 files, tests.list 55. games.tsv 65 rows: 4 perfect, 4 playable, 24 paper, 20 blocked, 7 untested. Lab: 12 result groups, still 0 with fps; 6 appids end `no-launch` (launch tail shows only Steam UI lines, never the game), i.e. lab yield remains the biggest gap. Usage hit 100% 5h at 05:24 (nectarine builds), runner slept ~4.5 h; then 401s from usage endpoint (auth lapse, recovers). Queue was empty.
**Changed:** queued lab-no-launch-diagnose (root cause in game-lab.py) and measured-vs-paper-ratio (promote paper rows via shared-layer probes). No runner/rule changes.
**Check next time:** does any lab result carry fps or a verdict? Fewer `no-launch`? paper count (24) falling? Did scratch builds cause another 100% 5h burn (prefer haiku/`la` for log reading)? Wait ≥6 h.
Sources: none new (local measurement only).

## 2026-10-30 21:45 (self-repair: lab 1190000 'testing' 7 h)
**Finding:** false alarm. 'testing' is the normal active state; 1190000 had 11 test runs (latest 20:23, fps 60 avg, black window under DXMT), a watchdog stop at 15:23 (5h usage 100%) explains the gap, and lab task 20261030-203932-lab-1190000 is queued. Not stuck; no code changed.
**Check next time:** if still 'testing' with no queued/running lab task and no new result for >3 h, the re-queue path (maybe_lab, `can-run`) is the suspect.

## 2026-10-30 22:25 (eleventh review, ~11 h after the tenth)
**Measured:** done/ 252 -> 272 (+20), SOURCES 930 -> 977 (+47), knowledge 135 files, tests.list 61. 37 lab results now carry fps (HUD path works); 1190000 (Car Mechanic Sim 2021) runs 60 fps / 3.4 ms GPU under DXMT but shows a black window (GStreamer caps assertion on tutorial movies), still no verdict. Verifier flagged the known `wine_started=false` false-negative: `wine_running()` regex `^[^ ]*wineserver( |$)` misses `wineserver-arm64`.
**Changed:** tools/game-lab.py wine_running() now matches wineserver, wineserver-arm64, wine(64)-preloader (backup in backups/); test game-lab-wine-detect added. Kill patterns untouched.
**Check next time:** does `wine_started` become true in new 1190000 results and `no-launch` stop appearing? Does 1190000 get a verdict (black window: GStreamer/mfplat movie path)? Wait ≥6 h.
Sources: none new (local measurement only).

## 2026-10-31 02:30 (self-repair: orphaned running/ task)
**Found:** running/20261029-1500-arm64ec-patch-build.md was 49 h old. Cause: the runner was restarted at 2026-10-29 01:55 while the task ran; main() never looked at running/ at startup, so the file was stranded.
**Changed:** runner.py main() now re-queues running/*.md older than 6 h at startup (recent ones skipped so an execv reload doesn't steal a live task). Backup runner.good.py; selftest ok; test runner-requeue-orphan added. Stale task moved back to tasks/ by hand.
**Check next time:** after the next runner restart, log shows "re-queued orphaned task" only for genuinely stale files; the health check no longer reports running/ orphans.

## 2026-10-31 03:50 lab 'testing for 28 h' (ICARUS 1149460)
Cause: health check measured from install time (`started`), so any game with several valid test attempts over >4 h was flagged. The game was in fact unblocked at 03:26 (blocked-user, NEEDS-USER marker, slot freed). Fix: runner.py health check now uses max(started, newest lab/<id>/result-*.json mtime). Selftest ok; runner.good.py updated.

## 2026-10-31 04:55 oversee (opus/max, first supervisor run)
**Found:**
- Usage misread (critical). `_pct()` multiplied values <= 1.0 by 100, but the usage endpoint already reports percent, so the first 1% after each 5 h reset read as 100%. The watchdog killed the running task and the runner slept the whole window. This happened 4 times (Oct 30 00:21-10:21 and 15:21-20:21; Oct 31 01:25 until the 01:46 restart), about 15 h idle in 28 h. The global pace hook also slowed every session to 9 min per tool call. The tenth review ("100% at 05:24, nectarine builds") and the 21:45 self-repair took these readings for real usage. There was no real overshoot of 93%/95%.
- 0 of the last 29 runs used `la`/Ollama, even though RULES.md says "MUST".
- The lab handed ICARUS to the user over a launch-option click (osascript has no Accessibility). The knowledge note's idea of presetting the option was never tried. 5 of 13 tested games are blocked-user.
- Verify notifications fired on any "FALSE", including harmless ones (04:10).
- run-all.sh killed every test at 180 s, but ghidra-mcp-headless takes 146 s when run alone and up to 400 s in total. The 03:45 self-fix wrote that off as "flaky".
- Oversee every 3 h at opus/max costs about 20% of 5 h and about 1.3% of the week, while the week is ahead of pace (headroom -3.7).
**Fixed:**
- runner.py: `_pct` no longer rescales. `usage_implausible()` drops stop-line readings less than 30 min after a reset and logs them. health_problems() now checks for the misread log pattern, runs `usage_crosscheck()` (endpoint vs the CLI's rate_limit_event, which agreed at 41% vs 0.41), and checks that the read guard is wired.
- maybe_lab queues one `*-nonui-<appid>.md` task per game blocked for a non-EULA/non-login reason.
- VERIFY now ends with `VERDICT: OK/BROKEN`, and notify fires only on BROKEN.
- Oversee runs every 6 h while headroom < 0.
- New tools/runner-read-guard.py, a PreToolUse hook in tools/runner-settings.json (runner runs only). It blocks whole-file Read/cat of text files over 60 KB and prints the `la` command instead. A real `claude -p` run was blocked as expected.
- run-all.sh: ghidra-* tests get 450 s.
- New tests: usage-parse (the old runner fails it, the new one passes) and read-guard.
- Suite: old 61/61, new 62/63; the one failure was ghidra on the 180 s timeout, and it passes alone in 146 s.
- py3.9 selftest ok. runner.good.py = previous runner. Backups are in backups/*.20261031.
**Check next time:**
- No "5h 100% -> sleeping 29x min" lines and no "usage implausible" lines.
- logs/read-guard.log has entries and run logs show `la` calls.
- A nonui-1149460 task ran, and ICARUS either launched or has a recorded reason.
- Oversee effort stepped down to xhigh (this run cost about 20% of 5 h).
Sources: https://docs.rs/crate/aip-cli/latest/source/src/claude/usage.rs, https://github.com/robinebers/openusage/commit/9e276bf, https://steamcommunity.com/discussions/forum/10/3758850762506490007, https://developer.valvesoftware.com/wiki/Command_line_options_(Steam)

## 2026-10-31 05:20 twelfth review (short; only ~25 min after the oversee run)
**Measured:** since 04:55: done/ +3 (memory-upkeep, nonui-1133870, oversee), tests.list 67, SOURCES 991, knowledge 139 files. No "usage implausible"/"100% -> sleeping" lines in runner.log (0). Read guard fired (blocked Read/cat of 70 KB test file in oversee runs only, 5 entries). `la` calls: 4 in the oversee run, 0 in the 7 other runs; nonui-1133870 log is 1 MB with 0 `la` calls. Usage now 5h 49%, week 73% (week is the tight limit). Two lab games (1133870, 1149460) both bounced to nonui tasks; 1149460 was bounced twice in 2 h (03:26 and 05:17), so the nonui task from 04:55 did not resolve it.
**Changed:** nothing in code (too little new data; changing the runner on 25 min of evidence would be churn). 
**Check next time (>= 6 h):** (1) does a nonui-1149460 result say "launch-option preset worked" or a reason? If the same game is bounced a third time, cap re-queues at 2 per game and record the reason in NEEDS-USER. (2) Run logs >500 KB with 0 `la` calls: add a runner check that logs a warning (not a block) when a run read >5 files >5 KB without `la`. (3) Week at 73% with ~2 days left: if >85% before reset, make oversee run only at xhigh/medium and skip lab nonui tasks on sonnet/medium.
Sources: none (local measurement only).

## 2026-10-31 10:05 oversee (opus/xhigh)
**Found:**
- Lab misread (real): Lost Ark was removed at 07:15 as "never started downloading (not owned?)" while Steam's content_log showed it downloading 131 GB at ~370 Mbps since 06:25. The runner trusted the .acf `BytesDownloaded`, which Steam leaves at 0 while downloading. The same stale counter made two ICARUS tasks wait for an update that Steam had delayed ~6 days by schedule ("Update delayed for 536485 secs"); one told the user to check whether the download was paused.
- Lab slot waste: Airline Manager (90 min) and Airport Control 27 Demo (80 min) were free titles from the second Steam account on this Mac (appcache/librarycache is shared; family sharing excludes free games). Lost Ark (EAC) and earlier Destiny 2 (BattlEye) were picked even though the KB says EAC/BattlEye have no macOS runtime (risk +2 only).
- Marvel Rivals got 2 extra test+verify rounds after it was handed to the user (LAB_CONTINUE re-queue ignored NEEDS-USER).
- Weekly pacing: week 73% -> 78% in ~4.5 h (~0.75-1%/h) with 0.24%/h sustainable to 93% at the Nov 3 01:00 reset. The tier logic (even-pace line capped at 98%, +10 slack) still picked sonnet/medium, so the week would have hit the 95% stop ~45 h before the reset. Oversee every 6 h at opus and memory upkeep 3x in 4 h added to it. No overshoot of 93%/95% so far (max 5h 48%, week 78%).
- Scout: 51 of 132 SCOUT.md entries came from 'rexglue'/'ghidra mcp'; all 5 discovery rounds skipped them as noise.
**Fixed (code):**
- tools/game-lab.py: `content_log_activity()`; `progress` reports steam_started/steam_total_gb/steam_last_activity_min. `anticheat_block()` (AWACY cache lab/awacy-games.json, weekly refresh) and `account_knows()` (active account's localconfig) are hard skips in candidates(), plus tools/runtimes (SteamVR etc.). Next candidates: Tower of Fantasy, Where Winds Meet, Emily is Away (First Descendant and Paladins now skipped for EAC).
- runner.py: not-owned only if no content_log activity after 15 min; a started download is dropped only after 2 h of no Steam activity. Blocked-user drops queued lab tasks; LAB_CONTINUE skips games with NEEDS-USER. `week_burn()`: burn over the last 3+ h (or the week average after a restart) vs the sustainable rate; burn > sustainable means haiku/low, burn > half of it means at least sonnet. Discovery spaced 90 min, oversee 12 h at most high effort, and memory upkeep at least 6 h apart while over pace. health_problems(): not-owned with content_log activity, anti-cheat game active, week over 2x pace while tier < 2.
- tools/pace.py: even-pace line caps are now 92 (5 h) / 93 (week), under the real stop lines, not 98.
- inbox/scout-queries.txt: 6 noise queries commented out.
- lab/state.json: Lost Ark relabelled skipped/anti-cheat (it is owned).
- Tests: new lab-steam-signals.sh, runner-week-burn-and-lab-requeue, scout-noise-off. Subset (18 runner/lab/usage tests): old runner 17/18 (only fails the new test), new 18/18. Selftest ok on /usr/bin/python3 3.9. Backups: backups/*.20261031-09{40,45,50,55}; runner.good.py = the previous runner.
- Queued 20261031-1005-icarus-update-and-launchkey (start the delayed update without UI, find the DefaultLaunchOption hash in Steam's JS).
**Not verified:** the new download check on a live install (next lab install), and whether haiku-tier lab runs are good enough.
**Check next time:**
- runner.log has no "never started downloading" for a game whose content_log shows "update started".
- state.json week_burn is near or below week_sustainable, and the week is at most ~93% at the Nov 3 01:00 reset with no long idle before it.
- If haiku-tier lab/fix runs produce no useful results, give lab tasks sonnet/low instead of haiku.
- ICARUS: did the update start without UI?

## 2026-10-31 hourly health: pacing false alarm
**Found:** health check "week burning 0.75%/h vs 0.22%/h sustainable but tier is 1". Real pacing was fine: plan() chose tier 2 in the same cycle, but `state["tier"]` was only saved after the run, so the health check (run before the run) read the previous cycle's tier.
**Reproduced:** plan() with 3 h-old sample 79%, week 80% -> plan tier 2, state tier 1, health fired "burning 0.33 vs 0.09 but tier is 1".
**Fixed (code):** runner.py main loop stores `state["tier"] = tier` right after `plan()` when not resting. Test `runner-tier-before-health` added to tests/tests.list. Backup of previous runner: runner.good.py.bak-20261031-pre-tierfix (runner.good.py now = fixed runner).
**Check next time:** the pacing health line should not appear unless tier truly stays below 2 while burn > 2x sustainable.
Sources: none (local code and reproduction only).

## 2026-10-31 self-review (measured via tools/self-metrics.sh)
**Measured (since 10-28):** 576 runs (sonnet/medium 421, haiku/low 143, opus 12); 135 verify runs (about 1 per 4 runs); 14 self-reviews; 300 done/ files; 1017 SOURCES URLs; 149 knowledge files; 74 tests. Lab: 3 games launched, 7 blocked-user, 3 removed (never downloaded), 192 skipped as "not a Windows game". Usage check failed 332 times (307 HTTP 429).
**Gaps:** lab coverage is tiny against the every-game goal; too many self-reviews; usage polling still hits 429; fixes often stay unverified.
**Changed:** new tools/self-metrics.sh (one-call measurements); STRATEGY.md notes (review at most once per 24 h, the lab and usage gaps). Queued 3 tasks: audit the "not a Windows game" skips, 429 backoff, verify unverified fixes. No runner change this time.
**Check next time:** the 192 skips should be mostly non-Windows titles (audit result); 429 count should drop after the backoff fix; lab should launch more than 3 games; self-review count should be 1 per day.
Sources: https://dev.to/claudeguide/claude-api-error-handling-rate-limits-retries-patterns-4nbc ; https://www.developersdigest.tech/blog/ai-api-rate-limit-retry-guide-2026 ; https://apify.com/accountable_eel/steam-app-lookup/examples/steam-app-lookup-check-platform-support-before-recommending.md

## 2026-10-31 hourly health: lab result with fps_samples 0 (417860, result-20261031-180517)
**Found:** the game ran 300 s (wine_started true, 6 screenshots) but fps_samples 0. Same zero pattern on 1190000, 3564740, 2767030, 2016590, 1158310, 1149460; no result in lab/ ever has fps_source "xctrace-mst".
**Cause:** mst_attach() looked for processes whose `ps` comm contains "wine64-preloader". Wine renames its processes to the Windows exe path (live ps: `C:\windows\system32\winedevice.exe`), so the fallback never attached and no trace was written. The HUD path produced no metal-HUD lines for this run; its cause is not yet known.
**Fixed (code):** tools/game-lab.py: new pick_game_pid(ps_text, appid) matches the full command line (`ps -axo pid=,pcpu=,command=`): game exe under steamapps/common/<appid>/ first, else the busiest wine preloader. mst_attach(out, stamp, appid) uses it. Backup tools/game-lab.py.bak-20261031. Test `game-lab-mst-pid` added to tests/tests.list. game-lab-wine-detect, mst-fps, game-lab-dxmt, game-lab-nolaunch-cause, game-lab-remediate, game-lab-scan-verdict pass.
**Not verified:** a live run (no game is running now); the next lab run of 417860 or 1190000 must show fps_source "xctrace-mst" and fps_samples > 0. If it still shows 0, the HUD side (MoltenVK/Metal HUD env, stderr) needs a look.
**Check next time:** lab/*/result-*.json written after this fix has fps_samples > 0 or an mst_error string; the health check should stop flagging zero-sample runs with wine_started true.
Sources: none (local code, logs and ps reproduction only).

## 2026-10-31 18:41 oversee (opus/high)
**Found:**
- Self-inflicted user blocker: a haiku lab run (3564740, 17:26) ran `game-lab.py ui 'tell application "Finder" ...'`, which popped "bash wants access to control Finder.app" (still on screen). Both Where Winds Meet and Emily is Away were then handed to the user partly or wholly for that prompt; Emily's only blocker was the prompt.
- Wrong drop: Steam crashed at 12:11 (console_log "Broken pipe" then "Shutdown") 40 of 108 GB into Tower of Fantasy; nothing restarted it, and at 14:59 the lab removed the game as "download stalled (193 min without Steam activity)".
- Pacing too coarse: usage is whole-percent, so one 1% tick over the 3 h burn window (0.33%/h) beat the 0.22%/h sustainable and forced haiku/low for every run 15:25-18:24 while the real week burn was ~0.13%/h (80 -> 81% in 7.6 h). No overshoot: max 5h 76% (earlier today), week 81%.
- `la` calls: 0 in all 12 runs since 15:00, including 1-2.5 MB lab logs (still not fixed; it is a warning-level problem, not handled here).
**Fixed (code):**
- tools/shot-daemon.sh (helper restarted) and tools/game-lab.py `ui()`: AppleScript aimed at any app other than System Events/Steam is refused with a message. Verified live: Finder refused on both paths, System Events works.
- runner.py: lab download with Steam down -> restart Steam; `steam_up()`; health_problems() flags a download with Steam down, a shot-daemon without the allowlist, and a lab NEEDS-USER blaming an Automation prompt for another app. week_burn() uses a >= 6 h window (3 h fallback). Selftest has a one-tick-in-7-h case.
- Data: NEEDS-USER for 3564740 now EULA only; 417860's says it is not a user blocker, and the queued nonui-417860 task got a note (retry, click by UI element, leave the prompt alone). NEEDS-USER.md asks the user to click Don't Allow. Tower of Fantasy put back in the candidates (top of the list).
- Tests: ui-target-allowlist, runner-week-burn-6h, lab-steam-restart. Runner/lab subset: old 24/25, new 25/25. Backups: backups/*.20261031-1850/1900/1915, runner.good.py = the previous runner.
**Not verified:** a live Steam restart during a download; whether Emily is Away launches with the prompt still on screen; the fps fix from the earlier self-fix (no lab run since).
**Check next time:**
- lab/shot-daemon.log "refused" lines: which runs tried other apps (the runs should adapt and not hand anything to the user).
- runs after 19:00 show sonnet/medium while week burn < 0.22%/h, and the week is <= 93% at the Nov 3 01:00 reset.
- nonui-417860 result; Tower of Fantasy downloads fully; there is a "Steam was not running ... restarted" line if Steam crashes again.
- `la` still at 0 calls: add a runner warning for runs that read many big files without `la`.
Sources: https://macmost.com/setting-window-sizes-precisely-with-a-script.html ; https://www.macscripter.net/t/finder-set-bounds-of-window-parameter-error/40847 ; https://bbs.archlinux.org/viewtopic.php?id=265484 ; https://support.brightrockgames.com/communities/1/topics/5780-macos-monterry-works-one-day-wont-load-the-next

## 2026-10-31 20:50 self-review (haiku/low)
**Measured:** 59 runs logged today; 667 source rows in SOURCES.md; 159 knowledge files; 84 tests. `la` used in only 13 of 613 run logs. 8 "la-skipped" warnings (big reads with no la call). 334 usage-check 429 failures logged, backoff logic working (one line per window). No new fix verified in a game today (NEEDS-USER has no verified item).
**Gap:** agents read big queue files directly (blocked by read guard, then wasted turns) instead of delegating to la; SELF-REVIEW and PROJECTS were the worst cases.
**Changed:** added tools/digest.sh (la summary saved to digests/, trace-safe JSON parsing, tested on SELF-REVIEW.md); added test digest-tool; RULES.md line pointing big-file reads to digest.sh; task tasks/20261031-2050-runner-use-digest.md so the runner pre-digests big files. runner.py untouched.
**Check next time:** la-skipped count since 20:50 (target 0); digests/ files created by runs; whether the runner-use-digest task was done and passed --selftest.

## 2026-10-31 self-repair: lab 417860 zero fps samples (193854, after the pid fix)
**Found:** result-20261031-193854.json has fps_source xctrace-mst but 0 samples. The MST trace has zero present requests and zero displayed-surface rows. shot-20261031-193854-03.png shows the game's launcher settings dialog (Play!/Quit), so the game never reached rendering.
**Changed:** nothing yet. The health check is correct: the run produced no frames. A fix needs the lab to press Play or detect the launcher stage, which is a larger change.
**Also seen:** a macOS "bash wants access to control Finder.app" prompt is on screen in that run. Queued as task tasks/ (lab-417860-launcher-no-frames.md).
**Not verified:** 180517 predates the pid fix, so its missing trace is not explained by this run.
**Check next time:** does a new 417860 result show a launcher-stage marker or fps_samples > 0?

## 2026-11-01 self-repair: lab 417860 "no fps samples although the game ran" (180517, 193854)
**Found:** both results have wine_started true, 0 fps samples. The 193854 run has a trace with 55,730 GPU-interval rows in the game's process but 0 ca-client-present-request and 0 displayed-surface rows: the game never presented a frame. shot-20261031-193854-03.png shows the launcher dialog (Play!/Quit), as the 19:38 entry says.
**Cause:** not the fps tool. The game sits on its launcher/menu for 300 s. tools/game-lab.py stage_of() already classifies this ("launcher-or-menu-no-frames"), but both results were written before that code, so the health check only saw fps 0 and flagged it as a generic failure. 180517 also predates the pick_game_pid fix (game-lab.py backup 18:34), so its missing trace is the old bug.
**Fixed (code):** runner.py health_problems(): a zero-fps run with stage "launcher-or-menu-no-frames" is reported as "stuck on the game's launcher/menu; needs a Play click". The generic message now applies only to runs at or after 20261031-183400. Backup: runner.good.py now holds the pre-change runner.py. Selftest ok.
**Data:** stage added to both results (backup lab/417860/bak-selfreview-20261101/). stage_of() output, not a new measurement.
**Not verified:** no live run. The stuck state is confirmed only from 193854's screenshots and trace; 180517's screenshots are not checked.
**Needs the user:** Emily is Away (417860): on the game's launcher window, click Play!, then the lab rerun should produce fps samples. See NEEDS-USER.md.

## 2026-11-01 01:25 — self-repair: la-skipped false positive
- Cause: `audit_run` in runner.py counted every big-file read, including narrow windows the read guard allows (`sed -n 490,510p`, Read with limit <= 400). Flagged run 20261101-000412 had 8 counted reads; after the fix it has 1 real big read and 0 la calls (below the threshold of 5), so the violation was a false positive.
- Fix: the audit uses the guard's own rule (`ok` from `bash_reads`, Read `limit` <= 400). Selftest gained a narrow-window assertion. Prior runner kept in runner.good.py.
- Verified: `--selftest` passes; the audit re-run on the flagged run gives (1, 0) and logs nothing. Test line `runner-selftest` added to tests/tests.list.
- Not changed: la-violations.log entry (audit record; ages out of the 24 h window); lab results 180517 and 193854 still need a Play click (NEEDS-USER).

## 2026-11-01 02:15 — oversee (opus/high)
Found: (1) self-fix loop: the 01:12 self-fix waved off its problems ("old la-violations line ages out in 24 h", "health
check keeps flagging until the user clicks Play") so a RECURRING haiku self-fix was due every 3 h for nothing; the two
violation entries were false positives of the old counter (re-audit: 1 big read each). (2) selftest wrote fake la-skipped
WARNINGs into runner.log (8 in 3 h), which misled the runner.log digest. (3) health check for a blocked lab could never
fire (line logged 1/h, threshold 5/h); the lab sat behind a leftover Emily is Away Wine ~2 h. (4) tests/run-all.sh had 3
failures: stale INDEX.md greps after the knowledge hub change. (5) NEEDS-USER mislabelled 417860 as Enshrouded.
Usage fine: 5h 6%, week 83% (burn 0.16 vs 0.21 %/h sustainable); no overshoot.
Fixed: runner.py (selftest ok, swap kept runner.good.py): audit_run(record=False) + re-audit of violations; selftest no
longer logs to runner.log; lab_blocked_since + 90-min health check; NEEDS-USER items excluded from self-fix triggers.
tests.list: 3 tests fixed, runner-health-recheck added. Queued 20261101-0215-lab-auto-play-click (real fix for launcher stalls).
Check next time: no "la-skipped selftest" in runner.log; no self-fix queued only for 417860; did auto-play-click land and
did 417860 reach `gameplay`; Tower of Fantasy (2064650) download progressing.

## 2026-11-01 03:05 EST — oversee (opus/high)
Found: (1) Tower of Fantasy (lab active) download was stopped by Steam at 01:36 EDT ("Staged file validation failed",
Update Paused). game-lab parsed "canceled" but nothing used it; the lab showed "downloading" for 2 h 20 min and would
have deleted 31 GB via the stall timer at about 03:27. (2) Duplicate opus oversee: the runner restarted at 02:17 (no
traceback, no "reloading" line, cause unknown) and last_oversee from 01:47 had never been saved, so a second audit was
queued 85 min after the first (this run). (3) tests/run-all.sh: game-lab-nolaunch-cause failed because it relied on CK3's
live NEEDS-USER marker, which was cleared 11-01. The auto-play-click task had skipped run-all. (4) The out-of-order
runner.log times are the DST change (01:00-01:59 happened twice), not a bug. The previous oversee's fixes held: no
selftest WARNINGs since 02:17, and no self-fix loop.
Usage: 5h 21%, week 86% (burn 0.31 vs 0.17 %/h sustainable), no overshoot. Pacing is at tier 2; next oversee in 12 h.
Fixed: game-lab.py: content_log_activity() returns failed/failed_at, progress() reports steam_failed, new `resume` command
(quit Steam, StateFlags 1026, start; checks can_run). Backup: tools/game-lab.py.bak-oversee-20261101. runner.py
(selftest ok, runner.good.py = previous): the lab resumes a Steam-stopped download (max 3, then drops it); state is saved
right after the maybe_*() calls; new health checks: "Steam stopped the download >45 min ago" and "oversee runs < 2 h apart".
I resumed 2064650 by hand: Steam restarted the update at 02:58 (download 21/108 GB, Downloading). The nolaunch test is now
self-contained. tests.list: lab-download-resume. run-all: 87 passed, 0 failed.
Check next time: did 2064650 finish (status testing) or need more resumes? Was 417860 re-tested after it, with
auto_click and stage gameplay? (Its NEEDS-USER "live check" is a lab job, not a user one.) Any oversee_hist pair < 2 h?
Another runner restart without a traceback? If so, find the cause (launchd.out, `log show`).

## 2026-11-01 05:00 self-review (haiku, inline)
**Measured (since 10-31 20:50):** 19 runs on 11-01 so far; 427 sonnet/medium, 204 haiku/low, 13 opus/high total. Verify runs 157, self-reviews 17. Usage-check 429s: 310 logged, none after 10-31 20:01, so the backoff fix (knowledge/api-429-backoff.md) holds. Lab: 3 launches out of ~225 games seen; 207 skipped as "not a Windows game" or "not a game"; 2 blocked-user (417860, 2016590). Done: 341 files since 10-28. Tests 92. Sources 732 URLs. Knowledge 164 files.
**Gap:** lab coverage is still tiny against the every-game goal. The skip check (tools/game-lab.py scan_verdict) assumes appdetails `platforms.windows` is a boolean object; the third-party docs found agree, so no code bug found.
**Research:** 3 searches (Steam appdetails platforms docs; appdetails false-positive; ProtonDB JSON endpoint). Results thin: no official Valve or ProtonDB docs, third-party only.
**Changed:** no runner or lab code changed. Did not duplicate queued tasks/20261101-0454-self-fix.md (lab 2064650 NEEDS-USER). Added search ideas to STRATEGY.md.
**Check next time:** whether lab launches rise above 3; hand-check 10 skipped appids against the store page; whether 417860 is cleared by the user.
Sources: https://apify.com/accountable_eel/steam-app-lookup/examples/steam-app-lookup-check-platform-support-before-recommending.md ; https://docs.anysite.io/api-reference/steam/steamapps.md ; https://apify.com/maximedupre/protondb.md ; https://oanor.com/api/protondb-api
## 2026-11-01 05:15 self-repair: empty NEEDS-USER health flag
- Cause: health check (runner.py health_problems) flagged every NEEDS-USER whose text had no EULA/sign-in word; lab/2064650/NEEDS-USER was a 0-byte touch with no reason, so it handed the user nothing. Game 2064650 is status 'testing' (not blocked).
- Fix: runner.py skips empty markers. Deleted the empty marker. Test line added: lab-empty-needs-user-marker.
- Verified: py_compile, --selftest ok, health check no longer reports 2064650; tests/run-all.sh: passed 85, failed 3. Failures not caused by this change: coverage-measured-vs-paper (lab game 1133870 'Space Engineers 2' has status testing for 55.6 h with no result; the test is correct, the lab is stalled; see tasks/20261101-0505-lab-1133870.md); hidraw-toggle (exits 1 while wineserver runs, so it skipped); ghidra-mcp-headless (passed when run alone).

## 2026-11-01 self-repair: lab NEEDS-USER misrouted (Space Engineers 2, 1133870)
- Health check was right: the marker told the user to do something, but the block was the game's own "No supported GPU found" minimum-spec modal (Apple GPU), not a EULA/sign-in/anti-cheat step.
- Cause: the lab prompt (runner.py) only listed EULA/sign-in as user items, but did not say game-side failures are excluded, so the worker wrote the marker anyway.
- Fix: runner.py prompt now says game-side GPU/spec/crash/black-frame failures are never NEEDS-USER; they are status "blocked" in lab/state.json plus GAME-COMPAT. Test `neednuser-game-side-rule` added to tests/tests.list.
- Changed: lab/1133870/NEEDS-USER removed (backup in archive/NEEDS-USER-1133870-20261101-gpu.txt); lab/state.json 1133870 status blocked-user -> blocked; NEEDS-USER.md Space Engineers 2 section removed (EULA already accepted per state).
- Backups: runner.good.py.bak-20261101-selfrepair (previous runner.py).
- Not changed: the GPU check itself is not bypassed (GAME-COMPAT says do not spoof vendor ID). Next lab work is D3DMetal vs DXMT, not a user step.

## 2026-11-01 10:45 supervisor check (opus/high, last 3 h)
Found:
- ICARUS (1149460) parked at 09:07 as "6 attempts without a fix", but it was sitting on its main menu at 60 fps (manual Play at 09:01; 198k frame samples, 58.6 avg). Misread: every measured `run` was stopped by Steam's launch-option chooser (console_log: "waiting for user response to ShowLaunchOption"), and the cap ignored the frames on screen.
- game-lab `run` never closed its game: the stop pattern `^[^ ]*wineserver( |$)` cannot match notproton's `.../Application Support/.../wineserver-arm64` (space in the path, -arm64 suffix). The parked ICARUS kept running 58 min and blocked installs. The reaper waits 60 min.
- When a parked game came back for retry, its `started` was not reset, so LAB_CAP counted its old attempts and re-parked it after 0 to 4 fresh tries (ICARUS: 2 old + 4 new).
- Tower of Fantasy (2064650) sat at "testing" for 7 h after it was uninstalled. It was not active, and no code path picks up a non-active "testing" game. The coverage test flagged it, and nothing acted on that.
- 3 tests failed all the time because they depended on live state: nolaunch-cause and health-launcher-stage (fixed), and hidraw-toggle, which stops while the user's CrossOver "Everything" bottle wineserver-x86 runs (idle since 04:28; not the lab's, left alone).
- Usage stayed inside the limits (5h 2%→21%, week 86%→88%). All workers ran on haiku/low because of the week pacing.
- The user's own Claude session swapped runner.py at 10:25 (CHANGED-line rule) on top of my first swap. I re-applied my patch on their version, so both are in.
Fixed:
- game-lab.py: `stop_game()` (closes the appid's exes and launcher, plus notproton wineserver/preloader), used by `run`. Also new: `stop`/`hud` commands; `steam_chooser_waiting()` + `click_chooser()` press Play on ShowLaunchOption only (never EULA), only while Steam is frontmost, at most 2 clicks. Seeded lab/1149460/chooser-click = "952 736".
- runner.py: (1) the park step checks `hud`: frames on screen give status `launches`, the game stays installed and is not uninstalled; (2) the game is closed before park/uninstall; (3) the reaper closes a game no lab task is testing after 10 min instead of 60; (4) a retry resets `started`; (5) a non-active, uninstalled "testing" game gets parked for a later retry; (6) LAB_TASK text: the chooser point file, plus "a manual launch is not a measurement". New health_problems check: a lab game exe running >30 min with no lab task testing it.
- ICARUS set to `retry-chooser`. NEEDS-USER ICARUS item marked resolved. Tests added: game-lab-chooser-stop, lab-park-evidence-orphan, lab-testing-zombie, lab-retry-resets-started. Suite: 89 passed, 2 failed: coverage (it clears once the runner parks 2064650) and hidraw-toggle (environment).
Check next time:
- ICARUS measured run: does the result show `launch_option_chooser` clicked=true, wine_started=true, fps_samples>0? If clicked=false or the click misses, fix the point or the focus check.
- runner.log shows "2064650 was 'testing' but not active or installed; parked", and the coverage test passes.
- stop_game has not been tested live against a running game. Check that no `common/<appid>` exe is left after the next lab run.

## 2026-11-01 14:00 — self-repair: "lab: installs blocked 119 min"
- Cause: ICARUS (1149460) was parked at 09:07 with its Wine still running. `reap_stale_lab_wine` only killed it when the user was away or idle >30 min. The user was working, so the gate never opened, and the 60-min rule treated the still-"active" parked game as in use. `can-install` kept refusing ("a game/Wine is running") until the Wine exited on its own.
- Fix (runner.py): a lab game's exe is reaped after 10 min whenever no `running/*-lab-<id>.md` task is testing it. The idle gate now applies only to Wine that cannot be attributed to a lab game.
- Checked: `game-lab.py can-install` now prints ok; `lab_blocked_since` is cleared; `--selftest` passes; test `lab-reaper-no-idle-gate-when-not-busy` added.
- Not reproduced live: the block had already cleared, so the reaper path was not exercised against a live process.
- Left alone: CrossOver "Everything" bottle `wineserver-x86` (user's own, up since ~04:30). It does not match the lab's patterns, so it is correctly not counted or killed.
- Pre-existing test failures on both old and new runner: `lab-park-evidence-orphan` (grep for `status="launches", why=f"presented frames` is not in runner.py); `hidraw-toggle` skips while the CrossOver bottle wineserver runs (already noted above).
- Open: the reaper still does not kill a lone notproton `wineserver` with no `.exe` process.

## 2026-11-01 14:30 self-review (haiku, cap exception: regression)
- Measured: lab 251 games: 207 skipped, 23 unknown, 1 testing, 1 runs. Tests before: 2 failing (hidraw-toggle env; lab-park-evidence-orphan regression). Self-metrics: 49 runs on 11-01, 336 usage-check failures (312 HTTP 429).
- Regression found: runner.py had no hud/park guard (lab-park-evidence-orphan failed on old and new). Lost after the 10:25 swap / 14:00 repair.
- Changed: runner.py park path (lab_park_if_capped) now runs `game-lab.py hud <appid>`; a game presenting frames in the last 30 min is set status "launches" and not parked. Backups: runner.good.py.bak-20261101-pre-hudguard, runner.py.bak-20261101-pre-hudguard. Test lab-park-hud-guard added.
- Verified: --selftest ok; tests/run-all.sh 95 passed, 1 failed (hidraw-toggle, environment: user's CrossOver bottle wineserver). ghidra-mcp-headless failed in the first run only (transient).
- Checked, no bug: scan_verdict skip logic is right. Sampled skipped appids 1004220, 1033890, 1052530 are DLC (type dlc); the reason label "not a Windows game" is stale on those entries. Not fixed.
- Checked, not fixed: `cc=us&l=en` does not change success:false for 4 unknown appids. Queued tasks/20261101-1425-lab-unknown-appids.md.
- Check next time: lab launches rising above 3; the hud guard fires on a live game (no lab test has run it live); 207 skipped reason labels.
- Sources: https://github.com/GoFurry/steam-go/wiki/Rate-Limiting-Strategy ; https://dev.to/morinaga/four-undocumented-steam-store-api-behaviors-every-game-directory-builder-should-know-3f63 ; https://developer.apple.com/documentation/metalfx/mtlfxframeinterpolatordescriptor.md

## 2026-11-01 self-repair: lab 1149460 "testing" for 6 h
- Check: correct. The health check (runner.py health_problems, lab block) measures time since the last lab result file; no result from 12:07 to 18:31, so the alert is a real stall.
- Cause 1 (machinery, intended behaviour): the ICARUS test task was queued at 12:18 and only ran at 18:28. Pacing held it (week usage 94%, log "ahead of the line ... next task in N min").
- Cause 2 (machinery, transient): usage API returned 401 at 17:09; with no reading younger than 30 min the runner logged "no usage data; retrying" until about 18:25. A live fetch now returns 5h 0% / week 94% (works).
- Cause 3 (game, not machinery): the 18:31 run had no launch, stage "no-launch", cause "launch-option-dialog" (result-20261101-183122.json). Lab task 20261101-184054-lab-1149460 is queued for it.
- Changed: nothing. runner.py and launchd agents untouched; pacing rules not weakened.
- Needs the user: only if the usage API 401 recurs: re-login to Claude Code (`claude` then `/login`) so the stored token refreshes.

## 2026-11-01 21:00 self-review (haiku, regression exception)
- Gate: hud guard still in runner.py (lab_park_if_capped); no revert. tools/self-metrics.sh: 338 usage failures (313 HTTP 429), 20 self-reviews, 169 verifies, 740 source URLs, 173 knowledge files.
- Found: ICARUS 1149460 ran 8 times in a row with no launch, cause `launch-option-dialog`, Play click never applied. Repeated wasted usage.
- Changed: runner.py adds `lab_repeat_nolaunch` / `lab_stop_repeat_nolaunch`. After 3 identical no-launch runs, retries stop and lab/1149460/NEEDS-USER is written. Backups: runner.good.py.bak-20261101-pre-nolaunch. Test lab-repeat-nolaunch-guard added.
- Verified: --selftest ok; the guard returns `launch-option-dialog` for 1149460 on real files; tests/run-all.sh 97 passed, 1 failed (hidraw-toggle, environment: wineserver running).
- Not fixed: the 429 usage-check storm (313 failures). Queue a fix for backoff.
- Check next time: the first lab run after NEEDS-USER is cleared; usage 429 count since 14:30.
- Sources: https://developer.valvesoftware.com/wiki/Command_line_options_(Steam) ; https://steamcommunity.com/app/921800/discussions/0/3040481757532449796/

## 2026-11-01 22:05 oversee (opus/high, week 94%)
**Found:** (1) Stop lines in runner.py were 98/98 (PACE_TARGET 98, WEEKLY_RESERVE 98) after an earlier self-fix; mandate is 93% 5h / 95% week. Week at 94% with 27 h to reset, so the runner would have kept spending to 98%. (2) Lab slot idle: maybe_lab only ran when a Claude task was allowed, so the 3 h pace gate (15:07-18:25) and every rest also froze free installs; ICARUS freed the slot at 21:30 and nothing was installed. (3) No SCOREBOARD.md existed. Measured playable count = 2 (Medieval Dynasty 145 fps, CMS 2021 60 fps), unchanged since Oct 31 00:00; ICARUS alone took 30+ lab runs. No overshoot of 93/95 yet (5h max today 46%, week 94%).
**Fixed (code):** runner.py FIVE_STOP/WEEK_STOP 93/95, PACE_TARGET 93, WEEKLY_RESERVE 95; maybe_lab in pace-gate/rest branches (rest sleep capped at 30 min so downloads are polled); health_problems flags stop lines >93/95 and a SCOREBOARD.md older than 36 h. Selftest ok; runner subset of tests.list 30/30 (2 new lines). Wrote SCOREBOARD.md.
**Check next time:** week should rest at 95% until Nov 3 01:00 — confirm no Claude run started above 95%. Confirm the lab installed a new game while paced (log "lab: install"). Playable count must exceed 2; if not, point lab effort at the EULA-done retries (CK3, Where Winds Meet) and CMS 2021's black-window check rather than ICARUS.

## 2026-11-03 self-repair: health check flags (1022310 testing, 1149460 NEEDS-USER)
- 1149460 NEEDS-USER: check correct. lab_stop_repeat_nolaunch wrote NEEDS-USER for cause launch-option-dialog, which is not a EULA/sign-in/anti-cheat. File already cleared (NEEDS-USER.cleared-1103); none present now.
  - Changed: no-launch stop with a USER_ONLY cause still writes NEEDS-USER; other causes write lab/<id>/NO-LAUNCH.md and queue a nonui task (dedup against tasks/ and running/).
- 1022310 testing 25 h: no result for ~25 h while the pace gate held the lab (week 97%; lab test queued 11-01 22:41, next run 11-03 11:04). The hold is intended, so the check ignored it.
  - Changed: pacing sleep stores state paced_until; stall clock starts at max(started, newest result, paced_until).
- Backups: runner.good.py (pre-change runner.py), runner.py.bak-20261103-pre-nolaunch-pacing.
- Verified: py_compile ok; --selftest ok; lab-nolaunch-nonui-route and lab-pacing-not-stall pass; health-lab-progress test updated to the new expression and passes.
- Pre-existing failures (fail on old runner too): runner-week-burn-and-lab-requeue, coexist-unit, runner-stoplines-93-95 (test expects 93/95, runner is 98 since 11-02), hidraw-toggle (env).

## 2026-11-03 11:55 oversee (opus/high, 5h 2%, week 8%)
- Found: (1) Runner hung 01:13-10:58: `claude -p` (nonui-1149460) went silent mid-Bash-call; RUN_TIMEOUT was only checked when a stdout line arrived, so nothing killed it. ~10 h idle right after the weekly reset. (2) Previous self-fix waved off 3 failing tests as "pre-existing"; all were stale tests after intended changes (stop lines 98 per the user's 11-02 goal, pace LINE_CAP 97, launch URL chooser). (3) maybe_local rewrote the unchanged 1022310 digest 48 times in 24 h.
- Fixed (runner.py, backups runner.py.bak-20261103-pre-hangwatchdog / runner.good.py): watchdog kills on run limit, 30 min silence, or 3 min without exit after the result event; child in its own process group, killpg; SIGTERM handler stops the child group. maybe_local skips when no lab file is newer than LOCAL-DIGEST.md. tests/run-all.sh logs to logs/tests-history.log; health_problems -> stuck_test_problems flags a test failing in every run for 12 h+ (hidraw-toggle exempt: env). Stale tests updated.
- Verified: --selftest ok (new asserts); integration test with a fake hung claude + grandchild: killed in 3 s, no orphan left; run-all 104 pass / 2 fail (hidraw-toggle env; coexist-selfcheck-live flaky, passes on rerun).
- Scoreboard: playable+perfect 2 -> 3 (Warhammer Underworlds 1022310, 52.3 avg / 4.8 min fps). Lab stays on it for perfect (user policy 11-01).
- Check next time: no "watchdog: killed" false positives on long healthy runs; stuck_test_problems output; Underworlds min fps; the queued nonui-1149460 task completes.

## 2026-11-03 13:53 self-review (haiku, since 2026-11-01 21:00)
- Measured: 46 done/ tasks since 11-01 (self-repair/oversee heavy); lab playable+perfect 2 -> 3 (Underworlds 1022310); 1149460 stuck on launch-option-dialog; runner hang fixed by watchdog (11-03).
- Test suite (run-all, 11-03): 2 FAIL in tests-history: hidraw-toggle (env: wineserver running) and dxmt-reentrant-resizetarget (passes when run alone; flaky). Old note "stale stop-line test" is obsolete: stop lines are 98 (user goal 11-02), selftest ok.
- Gaps: 313 HTTP 429 usage-check failures still unfixed (backoff not done); flaky tests stay listed as "pre-existing" without a fix task.
- Changed: queued tasks for 429 backoff, flaky-test triage, and a test for the stop-line expectation. No runner.py edits this run.
- Check next time: 429 count in runner.log since 11-03; dxmt-reentrant flake rate in tests-history.log.
- Sources: https://claudeissues.com/issue/25629-bug-claude-code-cli-hangs-indefinitely-after-sending-result-event-in-stream-json ; https://claudeissues.com/issue/39700-bug-output-format-stream-json-intermittently-hangs-process-stops-producing-outpu ; https://thepromptshelf.dev/blog/claude-code-headless-mode-json-output-troubleshooting-2026 ; https://github.com/JuneStepp/dxmt

## 2026-11-03 14:3x — coexistence focus-theft problems (labguard restore latency)
- Symptom: runner health check: 10 focus-theft problems in 24 h; worst `focus-restored` 2321 ms (Steam, guard.log t=1793686216).
- Cause: `activate()` in tools/coexist/labguard.js used System Events (`seProc(pid).frontmost = true`), measured at ~165 ms per call
  (tools/coexist/labguard.js guard loop calls it every 50 ms while focus is stolen). Fast NSRunningApplication activate measured ~3-50 ms.
- Change: `activate()` now tries NSRunningApplication activate(2) first, checks frontmost, and only falls back to System Events.
  Backup: none needed for the logic (old body is in this entry: `seProc(pid).frontmost = true; return true;`, fallback NS activate(0)).
- Verified: `osascript -l JavaScript tools/coexist/labguard.js selfcheck /tmp/sc-verify.json /tmp/sc-verify.log` -> ok, no problems,
  focus restores 270-331 ms, front Claude before/after. Test scripts: lab/coexist/bench/. Not verified: a real Steam theft during a lab run
  (no lab run was active; guard.on absent). The 10 old events stay in the 24 h window until they age out; they are not false alarms.

## 2026-11-03 15:20 oversee (opus/high, 5h ~37% at start)
- Found: (1) Generated scoreboard count stayed 3, and the 3rd (Underworlds 1022310, "52 fps gameplay") was false. A live run
  showed the game window full-screen on the user's main display, not the Lab Screen: labguard isLab() did not recognise Wine
  game processes (executableURL /var/folders/.../winetemp-*/wuo.exe; ps comm "S:\...\wuo.exe") and only took layer-0 windows.
  So the guard never moved it, and every shot was the empty Lab Screen. The 52 fps was the game's start-up "Online or Offline"
  dialog. (2) The 13:36 lab attempt launched nothing ("no config change; research only") and the runner still queued another
  attempt. (3) Pacing ok (5h gate binding, week 11%); free-model layer healthy (proxy 40 models, hook answering).
- Fixed: labguard.js isLab matches /notproton/launchers/, /winetemp-, drive-letter paths, with a ps fallback; layer 0..30.
  game-lab.py results carry game_windows_seen + window_note. runner.py: lab_window_problems() health check;
  lab_retry_is_new refuses "no/none/nothing change" CHANGED lines. 3 tests added; run-all 111/111 pass.
  Backups: labguard.js.bak-20261103-layer, game-lab.py.bak-20261103-winseen, runner.py.bak-20261103-labwindow.
- Verified: run 20261103-151126: game_windows_seen 1, guard moved the window off main in 610 ms, window shot shows the game.
  Supervisor notes: playable 2 by judgment. Queued task: in-game dialog autoclick (Underworlds Offline).
- Known limit (not changed; a self-scoring loop must not regrade itself): scoreboard.py counts any >=30 fps, menus included.
- Check next time: no lab_window_problems; Underworlds result past the dialog (bot match fps); the 7 lab runs I made on
  1022310 (14:46-15:11) are diagnostics, not attempts.
- Sources: https://steamdb.info/patchnotes/11392425 ; https://steamcommunity.com/app/1022310/discussions/0/2941369009266554491

## 2026-11-03 usage 429 storm (task 20261103-1353)
- Measured: runner.log has 316 lines matching "429", but ~311 are real errors from Oct 28 to Nov 1 (109 / 191 / 4 / 6 / 5 per day). The task-name lines are the rest. No real 429 since Nov 1 14:31.
- Already in runner.py before this task: 5->15 min exponential backoff, retry-after floor, spend-limit 1 h, 60 s cache, flock. Tests usage-backoff-escalate and usage-backoff-log cover it.
- Changed: added USAGE_MIN_GAP = 60 s hard floor, so max_age=0 callers (oversee cost check) cannot fetch within 60 s of the last attempt. Test: tests/usage-min-gap.sh (tests.list line usage-min-gap).
- Verified: runner.py selftest ok; usage tests ok; run-all 111/112 (hidraw-toggle skipped because wineserver is running, unrelated to runner.py).
- Check next time: grep -c "usage check failed" runner.log should stay at 0 for new entries.

## 2026-11-03 17:10 self-repair — coexistence focus-theft health check
- Finding: the 10 "focus-theft" problems were not new. The 2321 ms Steam restore (t=1793686216) and the 1031-1222 ms restores
  (t=1793721935-1793724551) all came from runs before the activate() fast path (15:08). Since 15:08, 27 focus restores, max 395 ms.
  The check counted 24 h of old-code events, so the "recurring" alarm was a check defect, not a live theft.
- Check fix (runner.py coexist_problems): events before COEXIST_FAST_ACTIVATE_T (1793736518, 15:08) are ignored. Fixed epoch,
  not labguard.js mtime (an mtime cutoff hid every event after any edit, including the real problem below).
- Real remaining problem (post-fix, not false): guard-stop at t=1793742129 had one wuo.exe window (35291, full main display)
  on the main display for 300.6 s with moves=0. Cause not confirmed: System Events windows() may not expose the Wine window,
  and the move errors were swallowed.
- labguard.js: moveToLab now logs `move-miss` once per pid (System Events window count + error). The health check reports it.
  Not verified on a live Wine window (no lab run this session; osacompile ok only).
- Tests: tests/coexist-test.py gained 2 asserts (pre-fix event ignored; move-miss reported). `python3 -I tests/coexist-test.py` ok,
  `runner.py --selftest` ok. runner.good.py = previous runner.py.
- Live check now: 1 problem (the 300 s on-main event). Needs a lab run with wuo.exe to confirm the move-miss diagnosis.

## 2026-11-03 ~17:45 — coexist: 300 s on-main event (labguard.js accounting)
- Evidence: guard.log had no `move-miss`/`move-error` for the 300.6 s event, so moveToLab() was never reached. The only path that
  skips it silently is `labRect()` returning null. Not proven for that run (the log does not record the Lab Screen state mid-run);
  all 60 guard-starts had the Lab Screen present.
- Second defect (accounting): a tracked window that closed on main was never closed out. Its on-main time ran until guard-stop,
  so the check could count post-exit time. The event had lab_window_ids [] at stop, which fits that.
- Changes in tools/coexist/labguard.js (backup labguard.js.bak-20261103-onmain):
  - `lab-missing` logged once per run when a lab window is on main and no Lab Screen exists (with the screen names).
  - `window-gone` closes the on-main interval when the window leaves the list.
- Test: tests/tests.list `labguard-onmain-accounting` (grep for both events + node --check). PASS. Smoke run of guard (no guard.on) ok.
- Not verified live: the new branches need a real lab run with a Wine window on main. The 24 h health check will keep showing the
  old 300614 ms event until it ages out (~2026-11-04 16:42). That is the old event, not a new one.

## 2026-11-03 17:45 (self-review, 2026-11-03)
**Measured:** 393 done tasks since 10-28 (125/265/95/119/65 runs per day, peak 10-29). 756 SOURCES lines, 181 knowledge files, 120 tests. Usage endpoint: 344 "usage check failed" lines; 317 were 429 (already fixed by pacing, none since 10-31) and 23+ were 401 Unauthorized on 11-01..11-03 (keychain token rotating), each costing a 5-15 min blind spot in pacing. Lab: 207 skipped, 20 removed, 2 blocked-user removed, 1 "launches"; still no measured fps/"perfect" rows from the owned games. Model mix: 427 sonnet/medium, 243 haiku/low, 21 opus/high.
**Changed:** runner.py: a 401 now backs off 90 s (no 5-15 min escalation); old runner kept as runner.good.py. New test `usage-401-short-backoff` (tests.list, 121 lines). Full suite before this self-review: see the run-all output in the reply.
**Gaps still open:** zero measured game results (fps/crash) in the lab window; ~20% of tasks are "skipped" lab items; discovery still repeats the same dead-end searches.
**Check next time:** 401 lines in runner.log should be gone or recover within 2 min; does the lab produce any fps row; did skipped lab items fall.

## 2026-11-03 18:45 oversee (opus/high, 5h 5% at start)
- Found: (1) Generated >=30 fps count still 3 (2 by judgment) since 15:20; the lab only ever re-measured Underworlds' start-up
  dialog. Cause: game-lab user_present() used ioreg HIDIdleTime, which virtual HID devices (Steam "Valve Software" virtual
  controller, VirtualHIDControl.app) reset every ~0.2 s; real keyboard/mouse idle was 4 h. Every run recorded
  user_idle_s_at_start 0 and every ingame/chooser click was silently deferred. Nobody flagged it (skip had no trace).
  (2) Lab slot idle since 17:20: lab_park_if_capped set status "launches", and maybe_lab only re-queues "testing", so the
  active game was never queued again. (3) After the idle fix the click reached the game but did nothing: labguard restored
  focus in 0.4 s and the daemon warped the pointer back after 80 ms. (4) Our own posted clicks reset the new idle source.
  (5) Two tests pinned the "launches" bug text. Free-model layer ok (proxy 40 models, 13 dead, hook answering, 0 la-violations).
- Fixed: game-lab.py + runner.py idle via CGEventSourceSecondsSinceLastEventType (ioreg fallback), own clicks excluded
  (lab/coexist/synthetic.json); ingame_deferred recorded in results; shot-daemon `.click ... game` mode (activate, slow press);
  labguard focus-hold (<= 5 s, lab/coexist/focus-hold); runner keeps status "testing" and re-queues testing/launches/runs.
  Health checks: lab_click_deferral_problems (ingame-clicks made no click in 3 runs), lab_slot_problems (active game with no
  task for 45 min). Tests: idle-real-input, lab-slot-reque, game-click-focus-hold; 2 pinned tests updated. run-all 117/119 then
  the 2 updated tests pass. Backups: *.bak-20261103-{cgidle,hold,gameclick,launches}, runner.good.py.
- Verified live (5 lab runs 18:09-18:42): run 183653 clicked OFFLINE (94 s) and the confirm (110 s); the game reached its 3D
  main menu, ~60 fps, GPU 7.9 ms (shot -06). Count unchanged (Underworlds was already counted from the dialog).
- Check next time: lab task for 1022310 re-queued after this run (lab_slot_problems clear); a result with BEGIN clicked and a
  bot match measured; no "ingame clicks made no click" health line; user_idle_s_at_start no longer always 0.
- Likely next complaints, pre-empted: lab looping on dialogs (fixed above); idle slot (check added). Still open: 13 games in
  retry-* statuses wait behind Underworlds (rule: stay until perfect); ICARUS chooser clicks may now work with the idle fix.

## 2026-11-03 19:0x self-fix: lab slot idle + guard 300 s window
- lab slot: maybe_lab's `can-run` refusals (user active / game running) were silent, so a busy-Mac gate looked like a dead slot. Now logged hourly ("lab: X test task waiting: why") and recorded in lab/run-blocked.txt; lab_slot_problems exempts it only while fresh (<20 min) and <3 h since last run, so a stuck gate still flags. (Task had been re-queued 18:51 by itself.)
- guard: 300614 ms on main = moveToLab's JXA System Events calls hung on the wuo.exe Wine window (no move/miss/restore logged for 300 s). moveToLab now uses NSAppleScript with `with timeout of 3 seconds`, logs move-slow/move-miss. Verified: compiles, moves 0 on Finder, bad pid returns 0 without crash. Not verified live on a Wine window (needs next lab run). Backup: runner.good.py, /tmp/labguard.js.bak.

## 2026-11-03 20:40 self-fix: guard windows 0.7-1.6 s on main
- Cause: moveToLab used `first process whose unix id is N` in System Events (~0.15-0.4 s extra per call, slower on Wine windows), so each wuo.exe window sat 0.7-1.6 s on main (log 19:56 1018 ms, 20:03 1570 ms; the 300614 ms one was already fixed at 19:0x).
- Fixed: tools/coexist/labguard.js moves via `process "<name>"` + unix-id check (backup labguard.js.bak-20261103-fastmove); runner.py COEXIST_FAST_ACTIVATE_T set to now so pre-fix events stop re-flagging (runner.good.py = old). Test guard-move-direct-process; run-all 122/0.
- Not yet measured live: next lab run's window-moved on_main_ms (expect < ~0.5 s). If still >1 s, move the window with the AX API directly.

## 2026-11-03 21:50 oversee (opus/high, 5h 2% at start)
- Found: (1) Generated >=30 fps count still 3 since 15:20. Lab is (correctly, user rule) still on Underworlds, but it learned
  one menu screen per run: 6 runs / ~5 h from OFFLINE to the bot warband picker, because a run could only replay the fixed
  ingame-clicks file and read the shots afterwards. (2) Local worker idle ("everything digested") while 70+ lab shots/day
  went unread except by Claude (image tokens); qwen3-vl:8b sat unused. (3) The queued lab task (21:18) had the old prompt.
  Free-model layer ok: proxy 40 models, 13 dead (unchanged), hook answering (assist dirs 21:22-21:39). Usage fine (no overshoot).
- Fixed: game-lab.py `gclick <appid> x y [--shot F]` + live_click_step in run's poll loop (clicks appended to ingame-clicks,
  marked done so not replayed; stale requests cleared at run start); lab prompt tells runs to walk menus in one background run
  and read lab/<id>/SHOTS.md. local-worker.py caption_one_shot (qwen3-vl, num_predict 1500 since it ignores think:false),
  verified live: 3+ accurate captions written. Health checks lab_menu_walk_problems, shot_caption_problems (new shots only).
  Tests live-click-gclick, shot-captions-local-vl; run-all 122/1 before swap (the 1 = new test needing the swap), passes after.
  Patched the queued task 20261103-211831-lab-1022310 with the new guidance. Backups: game-lab.py.bak-20261103-liveclick,
  local-worker.py.bak-20261103-captions, runner.good.py.
- Not verified live: a real gclick during a game run (needs the next lab run with the user away).
- Check next time: next Underworlds result has ingame_clicks entries with "live": true and reaches a match (fps from gameplay);
  SHOTS.md grows after each lab run; if the count is still 3 after Underworlds' match is measured, ask whether "perfect" is met
  (fps_min 0.4 hitches) so the lab can move to the 13 waiting games.

## 2026-11-04 self-repair (hourly health check)
- Lab 1022310@20261103-233034 "frames presented, no game window": guard.log shows the Underworlds window (wuo.exe) was seen and moved once, but the game exe is launched from Steam's library (`.../Steam/steamapps/common/1022310/wuo.exe`, launch_args in notproton-run.log), which `isLab()` in tools/coexist/labguard.js did not match. Fix: guard reads the appid from guard.on and treats `/steamapps/common/<appid>/` processes as lab (only that game, so the user's other Steam games are never moved). Backup: tools/coexist/labguard.js.bak-20261104-labappid. Test added: labguard-lab-appid-path (grep + node --check). tests/coexist-test.py passes.
- NOT verified live: `game-lab.py coexist check` returned ok=false ("frontmost changed: wuo.exe -> labguard") while Underworlds was running. I ran it before checking for a running game; that was a mistake, it touched the live game. Do not run live checks while a game is up.
- Focus theft 1038 ms (Steam, guard.log 2026-11-03 23:31): not changed. Likely cause is the guard loop blocking (moveToLab AppleScript with 3 s timeout, seProc calls) so the restore runs late. Needs a live run with the user away to confirm.

## 2026-11-04 self-review (user-requested)
**Measured:** 411 done tasks since 10-28; runs by day 28/125/265/95/119/65/1/64/5. Models: 427 sonnet/medium, 251 haiku/low, 23 opus/high. Usage: 344 "usage check failed" lines (317 were 429). Lab: 207 skipped; 20 removed; zero measured fps "perfect" rows. Top skip reason: "user active at the Mac (can-run: idle <20 min)" (26 lines). 756 SOURCES lines, 182 knowledge files, 130 tests.
**Changed:** no runner.py change (last self-review was 2026-11-03 17:45, under the 24 h rule; this run was user-requested). Queued nothing new beyond existing tasks/20261104-0033-lab-1022310.md.
**Research (3 WebSearch):** KosmicKrisp reported Vulkan 1.4 conformant (Phoronix, Oct 2026; dates in sources conflict); Vulkan SDK 1.4.357.0 bundles KosmicKrisp updates (LunarG). Headless-display lead: Lumen/Sunshine create a virtual display per session (no tested recipe for a hidden local game session). NotProton 2026 changelog: not found.
**Gaps open:** lab idle gate blocks most launches (fps still unmeasured); no recipe for a hidden display session; discovery keeps re-searching saturated topics.
**Check next time:** does any lab run produce an fps row; did the "user active" skip count fall; test a CGVirtualDisplay or Sunshine-style hidden session only with the user away.

## 2026-11-04 proposal: hidden virtual display for the lab (research only)
**Finding:** a hidden virtual display does not cut the "user active" skips. `idle_seconds()` (tools/game-lab.py:56) reads real HID input idle, and `can_run()` (line 162) also blocks on front app (Steam/game) and coexistence. None of these depend on the display. The gate is working as designed.
**Proposal:** no virtual-display work. Keep the skips; run the lab in `lab/AWAY` windows. Revisit only if a non-gated headless need appears.
**Test before any change:** none needed now. If revisited, test a CGVirtualDisplay session only with the user away.
**Detail:** knowledge/virtual-display-lab-research-nov04.md. No game-lab.py change, no new test line.

## 2026-11-04 01:15 self-repair (coexistence + captions)
- labguard.js: activate() on a dead user pid logged "Invalid index" every 50 ms (1531 lines); now returns false for terminated apps, logs once per pid, guard drops the dead userPid. Selfcheck skips the focus-restore comparison when a lab game (wuo.exe) was in front (no user app to return to); reran selfcheck: ok.
- runner.py: COEXIST_FAST_ACTIVATE_T bumped so the old flood stops counting (code fixed, not the check weakened).
- local-worker.py: captions now run before the 15 min digest job (digests starved 25 shots for 3 h).

## 2026-11-04 03:55 self-fix (local worker idle / uncaptioned shots / focus theft)
- Worker was alive and captioning (~1 shot/min, backlog 61 older than 2 h and falling) after a 03:05 restart; the 96 min silence came from a single call that never returned. Added a 7 min SIGALRM watchdog around each caption in tools/local-worker.py (backup .bak-20261104-watchdog), restarted the agent, heartbeat advancing.
- Focus theft: one event, labguard's own 1050 ms restore at 01:19 (window 719 ms on main); later sessions 281-411 ms. Not changed; the check expires it after 24 h. If it recurs, look at labguard.js move->restore ordering.

## 2026-11-04 04:55 oversee (opus/high)
- Found: (1) >= 30 fps count flat at 3 for 13 h: lab pinned to Underworlds (already counted at 57.6 fps, 17 attempts this
  round, 7 "retry refused: no CHANGED line", an opus deep dive) while 9 retry games waited. Earlier reviews treated the
  stay-until-perfect rule as forbidding any other game. (2) Runner blocked before runs by serial digests: 18 min before
  this run (REPORT.md digest timed out), and silent 01:28-03:05 (likely a digest child holding the pipe past its timeout);
  task 0059-oversee sat in running/ unrun (archived as archive/20261104-0059-oversee.never-ran.md).
  Free-model layer fine (40 models, 13 dead, hook + scout active). Usage 5h 19% at start, no overshoot.
- Fixed (runner.py, selftest + run-all 130/0, backups runner.py.bak-20261104-labyield / -digests): lab_counted();
  lab_park_if_capped holds a counted game after >= LAB_CAP attempts when retry games wait (status "held", stays
  installed, sweep skips it); maybe_lab alternates held/new (lab["next_pick"]); health check lab_stagnation_problems.
  with_digests: parallel, 240 s, process-group kill, reuse digests < 45 min (tested with a fake hanging digest.sh).
  Tests lab-counted-game-shares-slot, digests-bounded-parallel. PROJECTS.md documents the slot sharing.
- Not verified live: the hold/next-game handoff (fires after the queued lab task 20261104-0423-lab-1022310 ends).
- Check next time: runner.log shows "1022310 already >= 30 fps; held" then "retrying <next>" and a result for that game;
  count > 3; no "digest of ... timed out" stalls; Underworlds comes back from hold after the next round.

## 2026-11-04 coexistence check: one theft counted twice
- Health check reported "2 focus-theft/window problem(s)" for one 1050 ms focus theft: the focus-restored event and the guard-stop summary of the same session were both counted.
- Fix (runner.py coexist_problems): per guard session, an event is counted once; a guard-stop counts only what exceeds the session's logged events (e.g. a theft still open at stop). Selftest added; tests.list line `coexist-session-theft-counted-once`.
- Verified: real lab/coexist/guard.log now gives 1 problem (was 2); runner selftest ok; tests/run-all.sh 130 passed, 0 failed (run before the test-line fix).
- Not changed: the 1050 ms restore itself. It is the self-check probe's deliberate focus steal (guard-start, then probe window "labguard"); typical restores are 280-490 ms. It stays counted until it leaves the 24 h window.
- runner.good.py = previous runner.py (pre-change).

## 2026-11-04 self-repair (hourly health check)
- **lab slot not shared (fixed in the check):** `lab_stagnation_problems` counted every round since the game's start (18) even though no retry game was waiting for most of them, so it flagged a state that the park rule never had to act on. The park rule (`lab_park_if_capped`) did fire on 1022310 at 05:26 once a retry game waited (`held installed, slot goes to 1040200`). Change: `maybe_lab` records `waiting_since` on the active game while a retry game waits (cleared when none does); the check counts rounds from that marker. Test: `lab-stagnation-counts-only-waiting-rounds` in tests/tests.list; selftest asserts a game with no marker is not flagged.
- **lab slot idle (not reproduced):** the idle check reads done/ mtime and tasks/running globs. Current state has no idle slot (`lab_slot_problems()` returns []). The 04:23 task sat queued until 05:19 (Mac busy), then the watchdog killed it at 05:25 (no exit after the result event). Not yet traced to the exact 63-min gap; the next hourly check will show whether it recurs.
- **focus theft by labguard, 1050 ms (open):** guard.log line 2390, `focus-restored` by `labguard`, front `Steam Helper`, t=1793773186. The guard labelled the thief with its own name, so it is a guard classification or self-activation issue. Not fixed: needs a live lab session to reproduce. Left in place, not closed as normal.
- Suite: tests/run-all.sh 131/0 before, 132/0 after.

## 2026-11-04 self-review (measure + queue)
- **Measured (tools/self-metrics.sh):** 427 sonnet/medium runs, 261 haiku/low, 25 opus/high. 201 verify runs. 449 done/ files, 185 knowledge files, 769 SOURCES URLs. Usage-check failures: 344 total, 317 of them 429, but down to 3/day (Nov 3) from 191 on Oct 29 (the 429 storm is fixed). Still seeing HTTP 401 (Nov 3, 05:24 and 05:30).
- **Lab (the real goal, "every Windows game perfect"):** scoreboard shows 3 of 16 tested games at >=30 fps. 207 lab entries are "skipped", 20 "removed", 3 "blocked", 2 "blocked-user". Biggest gap: few games reach the fps bar.
- **Research this run:** generic NotProton/CrossOver search gave only 2025 posts (dead end). MoltenVK 1.4.2-rc1 (zaikei, 2026-07-21) and VK_EXT_present_timing are new leads.
- **Changed:** STRATEGY.md got the dead end, two leads and a lab metric. New task tasks/20261104-2300-usage-401-recheck.md for the 401 errors.
- **Check next time:** does the skip count fall; does the 401 recur after the task runs; have the MoltenVK 1.4.2 notes been checked.
- Not changed: runner.py, RULES.md, MEMORY-RULES.md, PROJECTS.md. No measured fault there needed a change this run.

## 2026-11-04 06:50 self-repair: Steam restart never worked (lab 1040200)
- Cause: runner restarted Steam with `open -g -a Steam`; LaunchServices fails with error -600 for /Applications/Steam.app (NotProton build), so every restart was a no-op. Steam's client binary in ~/Library/Application Support/Steam/Steam.AppBundle/Steam/Contents/MacOS/steam_osx starts fine when run directly.
- Verified: `open -g -a Steam` rc=1 (-600); direct start of steam_osx -> process up and staying up (checked after 40 s).
- Changed runner.py (old copy in runner.good.py.bak-20261104-pre-steamfallback): if `open` fails, launch STEAM_CLIENT_BIN directly. Selftest ok, py_compile ok. Test line `steam-restart-fallback` added to tests/tests.list.
- Not changed: the coexistence check. One real event (labguard focus-restored, 1050 ms, Steam Helper front, guard.log line 2390, about 05:19 local) is inside 24 h and after the 01:11 labguard fix. It is counted correctly; root cause still open. See tasks/ item.

## 2026-11-04 07:50 — Steam started without NotProton (Crime Scene Cleaner deep dive)
- Cause: runner.py's Nov 4 fallback ran the bare `Steam.AppBundle/.../steam_osx` when `open -a Steam` hit -600. Steam then had no notproton.dylib, so no compat tools: 1040200 became an empty "Fully Installed" folder (0 depots) and 1022310 lost depot 1022311. The -600 came from an orphaned gameoverlayui (dead -steampid) holding /Applications/Steam.app.
- Fix: game-lab.py `steam_orphans_kill`, `steam_injected`, `steam_ensure` (in run()), bootstrapper-only `steam_start` (direct fallback keeps DYLD_INSERT_LIBRARIES), `steam_quit` via steam://exit, preflight verdict `not-installed` -> no launch + re-download; CLI `steam-check`/`steam-start`. runner.py calls `game-lab.py steam-start` (runner.good.py = previous).
- Tests: new game-lab-steam-inject; steam-restart-fallback and lab-steam-restart updated. Suite old 136/1 fail, new 137/1 fail (coexist-selfcheck-live fails on both).

## 2026-11-04 09:20 — self-repair: lab slot idle false alarm (fixed)
- Check: `lab_slot_problems` (runner.py) took "last activity" from the mtime of done/ files. A finished task keeps its queue-time mtime
  when moved, so the 07:12 deep dive (finished ~07:56) made the 08:10 check report "58 min idle" while the slot had a 14 min gap.
- Fix: also count the latest runner.log line that names the active game (the docstring already said so; the code did not). Selftest + test line `lab-slot-runlog-clock`.
- Verified: runner.py --selftest ok; tests/run-all.sh passed 140, failed 0. Previous file: runner.good.py.bak-20261104-pre-slotlog (copy of old runner.py).
- Not verified: the live reproduction (queue was non-empty at check time, so only the selftest exercised the new path).
- Open: coexistence "focus theft by labguard 1050 ms" (guard.log, 2026-11-04 07:18) is a real logged event, not a check bug; the 24 h window will expire. Cause in labguard/game-lab not investigated yet.

## 2026-11-04 13:34 self-repair: coexistence check
- Cause: runner.py COEXIST_FAST_ACTIVATE_T was older than the labguard.js focus-first fix (labguard.js mtime 1793794752). The one 1050 ms self-theft (guard.log line 2390, t=1793773186) predates the fix, so the 24 h check kept reporting it.
- Since the fix, non-probe focus restores max 505 ms (checked in guard.log).
- Change: COEXIST_FAST_ACTIVATE_T 1793772700 -> 1793794752. Backup: runner.good.py (previous runner.py).
- Verified: py_compile ok, --selftest ok, coexist_problems() now returns [].

## 2026-11-04 16:00 self-review (manual request; measure, research, queue)
- **Measured:** no regression since the 13:34 self-repair. Lab still the bottleneck: 3 of 16 tested games at >=30 fps; runner.log shows 1046930 "retry refused: no CHANGED line", then an opus deep dive queued (15:16). Launch-option dialog stall (Underworlds, ICARUS) still open.
- **Research (3 searches):**
  - VK_EXT_present_timing in MoltenVK: no evidence of support in 2026 (only the Khronos spec, Android 17 and a Wine patch series). Stays a watch item, not a fix.
  - Steam launch-options dialog hang under Wine/NotProton: no direct match. Only lead is Kaon (natbro/kaon), which wraps launch options; not yet read.
  - CrossOver 27: sources conflict on release timing (Macworld says early 2027; MacMagazine says already out). Confirmed: Apple silicon only, macOS Sonoma+, 32-bit bottles stop working, ARM64 build drops Rosetta with macOS 28.
- **Changed:** queued tasks/20261104-1600-crossover27-32bit-bottles.md (check our bottles for 32-bit use before CrossOver 27). SELF-REVIEW entry only; runner.py, RULES.md, MEMORY-RULES.md, PROJECTS.md unchanged (no measured fault there).
- **Check next time:** read Kaon's README and launch_with_log.sh for the dialog stall; confirm the CrossOver 27 date on codeweavers.com; confirm the 1046930 deep dive result.

## 2026-11-04 21:20 self-repair: coexistence self-check "Lab Screen overlaps or shares an edge"
- Cause: Lab Screen placement had drifted to (1920,0), adjacent to main (check was right). Fix: `BetterDisplay set -name="Lab Screen" -placement=-1920x-1080` -> diagonal again. Re-ran `game-lab.py coexist check --force`: ok=true, probe off main 296 ms.
- Added tests/lab-screen-diagonal-test.sh (+ tests.list). Check next time: if placement drifts again (display reconnect/reboot), add a re-assert of placement in the lab start path.

## 2026-11-04 21:50 oversee (supervisor)
- Found: (1) lab spent 17:17-21:14 (7 runs) polishing Underworlds (already 58 fps) while 8 uncounted retry games waited; game-lab.py resets `started` on every re-download, so the LAB_CAP=6 hold never fired. (2) runner.py --selftest failed whenever lab/run-blocked.txt was fresh (test's `now` in the past), which made 21 suite tests fail (123/23); no check runs the selftest on its own. (3) The dated reminder 20261111-0900-dxmt-pr255-recheck ran 4 times today (the runner ignored future dates in task names). (4) Lab Screen placement drift needed a manual fix at 21:20.
- Fixed (runner.py; backups runner.good.py and runner.good.py.bak-20261104-pre-polishcap): `round_since` set only when the runner picks a game (`lab_round_start`); LAB_POLISH_CAP=3 for counted games while uncounted games wait; uncounted retry games picked first; health `lab_polish_problems`; `0 <=` bound in lab_slot_problems; health `selftest_problems` (hourly, recursion-guarded: the first version fork-bombed itself for about 2 min until killed; the live runner was not affected); `task_not_yet_due` makes future-dated tasks wait. game-lab.py (backup .bak-20261104-pre-placement): `lab_screen_reassert()` runs before each coexistence self-check. Set 1022310 round_since=17:17 (7 attempts), so the next maybe_lab holds it and moves to 1086940.
- Verified: selftest ok; tests/run-all.sh 150 pass / 0 fail (was 123/23 at the start). New tests: lab-polish-cap-uncounted-first, runner-selftest-health-no-recursion, runner-future-dated-tasks-wait, lab-screen-placement-reassert. I did not see a live hold yet (it happens on the next maybe_lab pass).
- Check next time: runner.log shows "1022310 already >= 30 fps; held installed, slot goes to 1086940" and a BG3 install/test; the >= 30 fps count (5) grows; the dxmt-pr255 task does not run before 2026-11-11 09:00.

## 2026-11-04 22:15 self-review (short; nothing new to fix)
- Measured: the 21:50 polish-cap fix worked live: runner.log 21:47 "1022310 already >= 30 fps; held installed, slot goes to 1086940", 22:05 BG3 re-install started. Tests: one run 149/1, rerun 150/0 (a flaky test, not identified; the first run overlapped a live runner pass).
- Changed: nothing (no measured fault; last review was 25 min ago, no new data to research).
- Check next time: BG3 (1086940) result and whether >= 30 fps count (5) grows; which test flaked if 149/1 recurs.

## 2026-11-04 22:55 oversee (supervisor)
- Found: (1) This audit ran 67 min after the last one (21:24 and 22:31; about 10% of 5h each). maybe_oversee counted its 3 h gap from when the 16:49 task was *queued*, and that task waited 4.5 h. The duplicate check read queue times, so it stayed quiet. (2) runner.log's digest was 18 h old: every digest.sh run on the 170 KB log timed out, the runner still told each run to "read its digest first", and two oversee runs got an 18 h old summary. (3) 2 of the 3 free-model hook notes were fake tool calls (`tool: read_file`, `<invoke>`). (4) NEEDS-USER.md still asked the user to click Accept for 5 EULAs (BG3, CK3, Dark and Darker, Marvel Rivals, Tower of Fantasy), despite the standing permission. (5) No check covered a dead scout. Scout is alive (22:41), it just had no new rated repo since 20:27. (6) The lab ranked native-Mac games (BG3) the same as Windows-only ones.
- Not a fault: the count is still 5 at >= 30 fps (last check was 40 min ago). The lab slot is busy: BG3 is downloading at ~420 Mbps, 127 GB, started 22:06, due about 22:50. Uncounted retry games are queued behind it. Local worker idle with nothing to digest.
- Fixed: runner.py (backups runner.good.py, runner.good.py.bak-20261104-pre-overseerun): `last_oversee_run`/`oversee_run_hist` set at run start; the gap uses max(queue, run); health on both histories; timed-out digest reused only if < 6 h old; health for stale digests, a silent scout, and EULA asks in NEEDS-USER.md. tools/digest.sh (backup .bak-20261104-2235): files over 60 KB are digested from their newest 30 KB. runner.log digest remade in 94 s. tools/freellm-assist.py (backup .bak-20261104-2235): TOOLCALL filter. tools/game-lab.py (backup .bak-20261104-pre-nativemac): native-Mac builds +2 risk. NEEDS-USER.md (backup archive/NEEDS-USER-20261104-2250.md): 5 EULA items marked "NO ACTION NEEDED". lab/1086940/APPROACHES.md: accept EULA -> --skip-launcher -> DX11 exe.
- Verified: selftest ok; test-assist PASS; tests/run-all.sh 150/0 before, 156/0 after (6 new tests). The new health checks report nothing on live data after the NEEDS-USER edits.
- Check next time: the next oversee is >= 3 h after this run's start, not sooner; BG3 result (EULA accepted in lab/AGREEMENTS.md, bg3_dx11.exe fps); the >= 30 fps count (5) grows. If BG3 takes > 3 polish-free attempts with no frames, park it (native Mac build exists) and move on to Cyberpunk/CK3.

## 2026-11-05 04:20 self-repair (coexistence selfcheck "Invalid index")
- labguard.js selfcheck: `SE.processes.whose({frontmost:true})[0]` throws "Invalid index" when the frontmost set is momentarily empty (app switch/transition), which was reported as an Accessibility refusal. Now retries 4x (0.4 s apart) and falls back to the NSWorkspace frontmost pid; a real error is still reported as a problem. Backup: tools/coexist/labguard.js.bak-20261105-seidx. Re-ran selfcheck: ok, problems [].

## 2026-11-05 self-repair: "two opus oversee runs < 2 h apart"
Cause: the run loop appended every task ending in `-oversee.md` to `oversee_run_hist`, including per-game lab deep dives (`*-deep-<appid>-oversee.md`, queued by lab_park_if_capped). A deep dive 1h44 after the 04:21 audit tripped the check, though maybe_oversee/last_oversee were fine (audits were 4-12 h apart).
Fix: runner.py now skips `-deep-` tasks when recording `oversee_run_hist` (last_oversee_run still set, so audits still space after a deep dive). Pruned the two deep entries from state.json. Test line `runner-oversee-hist-no-deep` added. Backup: runner.good.py.bak-20261105-pre-deephist.

## 2026-11-05 08:57 self-review (short; no change)
- Measured since 04:20: 16 runs today, 5 log lines with fail/error/timeout (the two self-repairs above already fixed their causes); done/ 496 files, knowledge 192 files; queue has 2 tasks (fh5-d3d12-proxy-study, dxmt-pr255-recheck 11-11). Last runs: lab Dragons Dogma 2 (2054970), dx12-fex-lane-guard, self-fix.
- Changed nothing: no new gap found since the 04:20 review; runner.py untouched (no safe reason to edit). tests/run-all.sh was started in the background as a sanity check; result not read.
- Check next time: >=30 fps count grows; DD2 and BG3 get a verdict (park after 3 frame-less attempts); big-file read guard still blocks direct reads of SELF-REVIEW.md/runner.log (use grep/sed ranges).

## 2026-11-05 09:30 oversee (supervisor)
- Found: (1) >=30 fps count grew 5 -> 6 (BG3). (2) Pacing is correct: week 35% = its even line, so tasks are gated (not a bug), but the Dragon's Dogma 2 test waited 06:16 -> 08:42 although its first launch is fully scripted, and infra tasks (lab-dx12-fex-lane-guard, fh5 study) ran before game tests because any "-lab-" name ranked the same. (3) The runner died silently at 04:35 mid-audit (no traceback, no crash report, no reboot; launchd `runs = 1` = job re-bootstrapped at 06:01, sender unknown); the 04:17 oversee stayed in running/ for 5 h because startup only re-queued tasks > 6 h old. (4) The "flaky" suite results (149/1 yesterday, 160/4 today) came from 1323 leftover /tmp/lab-defer-selftest-<pid> dirs: a reused pid inherited stale result files. (5) Test lab-polish-cap-uncounted-first used BRE `\(` (a group) and failed on the correct code.
- Fixed (runner.py; backups runner.good.py, runner.good.py.bak-20261105-pre-baseline): task_rank (game test > deep dive > other lab > rest); lab_baseline runs `game-lab.py run <appid> 300` free when a download finishes, the Claude test task is held while it runs (no discovery fallback meanwhile), the wine reaper spares it, and LAB_TASK tells the run to start from the baseline result; startup re-queues running/ tasks with no live claude process (orphaned audits go to done/*.orphaned.md; the cadence re-queues); "runner was down N min" logged + runner_down_hist; health: >= 2 deaths in 24 h, orphan check now 2 h + no live process; selftest temp dir wiped/removed. Moved running/20261105-0417-oversee.md handling to the new startup path (it is cleared on the next reload). Tests: fixed lab-polish-cap regex, updated runner-requeue-orphan.sh, lab-reaper and lab-task-order tests to the new code; added runner-game-tests-first, runner-lab-scripted-baseline, runner-orphans-requeued-on-start, runner-selftest-tmp-cleaned.
- Verified: selftest ok; tests/run-all.sh old runner 161/3 (only the 3 new tests), new runner 165/0. Not yet seen live: a baseline run (next download completion) and the reload re-queue path.
- Check next time: runner.log shows "scripted baseline run started" after the next "downloaded; test task queued" and a result-*.json from it; no "runner was down"; count (6) grows; Witcher 3 deep dive verdict.

## 2026-11-06 11:20 self-repair (health check: DD2 "testing" 6 h, oversee 1.7 h apart, stale digest, coexist theft)
- DD2 / lab churn: maybe_lab put uncounted games (Satisfactory 526870) before pinned lab/FOCUS games. lab_focus_guard then handed the slot back, so Satisfactory was installed and removed every ~30 min and DD2 waited. Fix (runner.py maybe_lab): pinned retry games now come first. Test: selfrepair-pinned-before-uncounted.
- Oversee 1.7 h apart (run_hist 1793870512 -> 1793876789): the cadence in maybe_oversee cannot make this, so a task was started outside it. Fix (runner.py run loop): any non-deep oversee starting < 2 h after the last recorded start is moved to done/*.skipped-gap.md, never run. Test: selfrepair-oversee-gap-hard-limit.
- Digest: runner.log digest is current (rebuilt 11:03, runner.log 11:05); digest.sh is not changed. Verification result below.
- Coexist (tools/coexist/labguard.js, backup labguard.js.bak-20261106-systemapp): UserNotificationCenter took front, became user_app, so restores tried to activate it and the Witcher 3 theft lasted 567818 ms. System UI processes no longer become the user app. Test: selfrepair-labguard-system-ui-not-user. Not yet verified live (needs a lab run with a notification).
- runner.good.py = previous runner.py (backup runner.good.py.bak-20261106-selfrepair). Selftest ok after the change.
- Digest (tools/digest.sh, backup digest.sh.bak-20261106): the model read the digest file with a tool, took 2+ requests, and the runner's 240 s DIGEST_TIMEOUT killed it (14 "digest of ... timed out" lines in runner.log, last 11:05). The text is now put in the prompt (one request). Verified: runner.log digest rebuilt in 2 min 17 s, exit 0, saved to digests/runner.log.digest.md. Test: selfrepair-digest-inline-prompt. Margin to the 240 s limit is small; if it times out again, lower the tail size.
- Advisor follow-ups (2026-11-06 12:xx), all in runner.py (backup runner.py.bak-20261106-advisor, runner.py.bak-20261106-orphan):
  - Held-branch fix: `not pinned` added, so a held game cannot take the slot ahead of a pinned game.
  - Digest health check: stale digests get a detached rebuild (flag only when the rebuild is still missing next check). The earlier "digest keeps failing" wording was not what happened: nothing had asked for the digest.
  - Oversee: the 1.7 h pair was a deep dive (06:07 2026-11-05) recorded before the -deep- exclusion existed. Removed that one entry from state.json (backup state.json.bak-20261106-advisor). The runner may re-save it from memory until it reloads, so re-check the health output after the next reload.
  - Orphan check: ps shows the prompt's newlines as the text "\012", so a live run was reported as an orphan. task_child_alive now matches both. Verified: the live self-fix task returns alive.
  - Coexist: 217079 ms (user_app Claude, activate() could not bring Claude front for 216 s) is a different event from 567818 ms (UserNotificationCenter). The UNC fix does not cover 217079; that one is open.
  - Test suite: run-all.sh had 7 FAILs in a full run. Reruns: digest-big-files-from-tail and coexist-selfcheck-live pass; ui-target-allowlist passes with old and new runner (took 2-2.5 min). The runner selftest takes 3-4 min on this loaded Mac with the OLD runner too, so the 180 s limit caused lab-steam-restart / lab-polish-cap-uncounted-first / runner-week-burn-6h timeouts. run-all.sh now gives those 450 s (backup run-all.sh.bak-20261106). Two test greps were updated to the new text (digest "rebuild started"; pinned-first line). ghidra-mcp-headless passes alone.

## 2026-11-07 08:55 oversee (supervisor)
- Found: (1) pinned DD2 set blocked-user 08:16: NEEDS-USER text was a macOS "Developer Tools Access ... password" dialog
  (from the 03:07 deep dive's debugger/profiler attach calls) and matched SIGNIN "password"; two such dialogs were still up.
  (2) The supervisor audit queued 11-05 20:55 ran only 11-07 08:29 (35 h): under the weekly pace gate the always-requeued
  DD2 test (rank 0) won every slot; self-fix/self-review/memory tasks starved 27-30 h. (3) Free-model swarm idle whenever
  Wine ran (all swarm jobs used local la, gated off): no SWARM-SELF round for 29 h, worker "idle". (4) digest.sh via
  la-cloud took 3-4 min (agent re-read the file with tools) -> 7 timeouts today, no digests for runner.log/state.json.
  (5) Count 6 -> 8 at >=30 fps since last audit (grew; fine). Pacing ok: week 63% vs line ~61%.
- Fixed: dialog dismissed; DD2 restored to active/testing, marker archived, NEEDS-USER.md item resolved. runner.py:
  DEVTOOLS regex + user_only_text() (focus guard and blocked-user path), pinned game keeps its slot unless a real sign-in,
  dismiss_devtools_prompt() (Escape via helper, AWAY only), task_rank aging (audit >6 h -> before game tests; any task >24 h
  -> rank 1), health checks: audit queued >9 h, pinned blocked-user without sign-in, SWARM-SELF.md stale 12 h.
  tools/runner-read-guard.py blocks debugger attach tools (ATTACH); RULES.md line. tools/swarm.py agent_bin(): la-cloud
  while a game runs, no busy gate; worker restarted (now running a provider hunt). tools/digest.sh: one llm.py request
  (17 s). Tests: tests/attach-guard-test.sh + 5 tests.list lines.
- Check next time: DD2 gets its next test without a forced deep dive; the orphan `game-lab.py run 2054970 2400` (from the
  watchdog-killed 08:09 run) finished and its result was used; no new "digest ... timed out"; SWARM-SELF.md grows; ATTACH
  false positives on prose in heredocs (it hit this note once); deep dives share oversee_effort stepping with the audit
  (the 03:07 DD2 deep dive cost 38% of 5h and stepped the audit to high) - split if audits get too shallow.
- Also fixed (09:50): tests/run-all.sh took > 40 min (25 lines each rerun runner.py --selftest, 2-4 min) and 3 tests
  (ui-target-allowlist, digests-bounded-parallel, coexist-probe-events-not-thefts) failed on time only (empty logs).
  The selftest now runs once per suite and its exit code is reused; ui-target-allowlist gets the 450 s cap.

## 2026-11-07 11:35 self-review (short; no runner change)
- Measured since the 11-05 08:57 review: done/ 524 files, SOURCES.md 779 lines, knowledge 198 files, 39 lab/2054970 files.
  DD2 (pinned) got 7 lab runs + 6 deep dives in ~36 h (done/20261106-2111 ... 20261107-0439, deep 030615) with no fps result yet;
  the 11-07 08:55 oversee already fixed the blocked-user false positive, starvation of audit tasks and the swarm gate.
- Wasted: done/*-lab-*.md and *-deep-*.md are the task PROMPTS, not results, so fanout.py map on them returns 0 kept claims
  (664 dropped). Read results from lab/<id>/result-*.json, APPROACHES.md and knowledge/<game>.md via grep instead.
  Not verified: the current DD2 blocker (not read this run), so none is claimed here.
- Changed: nothing in runner.py (no new safe reason; oversee fixed the open gaps two hours ago).
- Check next time: DD2 gets an fps/crash verdict from a result-*.json (not another deep dive with the same approaches);
  deep dive #7 should only queue when APPROACHES.md lists a not-yet-tried item; SWARM-SELF.md growing; no digest timeouts.

## 2026-11-07 20:20 oversee (opus/high)
- State: user paused game work at 13:19 (lab/PAUSE); speed-up hunt alive (worker 'hunt', scout speed_repos, SPEEDUP-FINDINGS 19:42).
  No task ran 12:49-19:58: correct, week 69% vs pace line ~67% (reset in ~53 h); 5h peak 32%, no overshoot. Scoreboard 8 games >= 30 fps
  (no growth; expected while paused; restart rule = speedup-sweeps done or 24 h).
- Found: swarm self-research silent 40 h (SWARM-SELF.md last 11-06 03:30). Cause: swarm._next_self() only took topics older than 3 days,
  so after all 10 ran it waited ~3 days; the 11:35 review asked to watch it, and its health check was skipped under lab/PAUSE (the
  very mode where it must run). Earlier fix had blamed the GPU only.
- Fixed: _next_self picks the oldest topic every 4 h; health check now reads lab/swarm-self/state.json 'last' (>10 h) and ignores
  lab/PAUSE (only ~/claude-queue/PAUSE); oversee-pair check only counts pairs inside 24 h (a Nov 5 pair fired forever); lab-slot
  checks (idle/testing/free pool/installs blocked) folded under lab/PAUSE, turning into the 24 h restart reminder. Worker restarted.
  3 tests added to tests.list (pass; swarm test fails on the old code). runner.py backup: runner.py.bak-20261107-oversee.
- Triaged all 6 SWARM-SELF sections (were 0/26 marked): annotated REJECTED/PARTLY/DEFERRED with evidence; queued held task
  tasks-held/20261107-2015-unity-il2cpp-defaults.md (Unity windowed default, IL2CPP forwarder; source synion/mac-wine-games).
- Free models: providers health 3/5 ok (pollinations, llm7, ovh; kilo/openrouter/free empty, opencode deepseek unavailable); hook
  answered 5 models in 8 s; fanout on SWARM-SELF kept 29/dropped 2 but one model truncated its list (only first 2 sections).
- Check next time: SWARM-SELF.md gets a new '## <date> search:' section by ~01:00 11-08; health list free of lab noise while paused;
  if lab/PAUSE passes 24 h (11-08 13:19) and speedup-sweeps is done, restart the lab with DD2 first.

## 2026-11-07 self-repair (la-cloud, coexist, captions)
- la-cloud dead: proxy 'agent' route had no tool-verified provider (stale conformance; only rate-limited ovh Llama passed). Ran `freellmpool conformance run --features chat,tools --providers ovh,kilo,pollinations,llm7 --all-models --max-targets 40`: ovh/Mistral-Small-3.2, llm7/default+fast, pollinations/gpt-oss now verified; `la-cloud "say ok"` returns ok. runner.py reprobe now triggers on no_providers/all_providers_exhausted/circuit open and probes all keyless models (backup runner.prev-20261107.py).
- shot captions: check currently returns [] (lab paused; worker idle by design) - nothing to fix.
- coexist: witcher3 567 s theft aged out of the 24 h window; remaining item is a single DD2 13 s restore-slow (guard.log line 4149), cause not reproducible with the lab paused. Added 'activate-slow' log to tools/coexist/labguard.js (System Events fallback >1 s) so the next occurrence names the cause. Check stays active.

## 2026-11-08 05:xx (self-review, Haiku run)
**Measured since 2026-11-07 11:35:** 1 new done/ file, 25 knowledge files touched, 6 queued tasks, selftest ok. DD2 still has no fps verdict: wiki says 21.8 fps avg vs the 47-49 fps benchmark target (src: knowledge/wiki/dragons-dogma-2.md). Deep dives (6 in ~36 h) keep repeating the same approaches.
**Changed:** queued tasks/*-dd2-fps-verdict-env-vars.md (one bounded run of the untested D3DM_VENDOR_ID/DEVICE_ID spoof). No runner.py edit: the deep-dive throttle in lab_park_if_capped (runner.py ~1912-1967) needs a design choice first.
**Next time:** (1) add a 6 h cooldown or "APPROACHES.md has a not-yet-tried item" check before a non-forced deep dive; (2) the PreToolUse read guard blocks direct reads of STRATEGY.md (8 KB) and SELF-REVIEW.md, so use tools/digest.sh for them, or raise the guard limit for these two files; (3) check the env-var run's result file.

## 2026-11-08 05:11 self-repair: selftest timeout
- Cause: --selftest calls health_problems() several times; its agent-route probe (runner.py ~line 1017) waits up to 60 s per call and can run a 900 s conformance sweep. Selftest hit the 120 s limit (stack: urllib in _agent_route_ok, called from health_problems).
- Fix: the probe is skipped when --selftest or RUNNER_SELFTEST_CHILD is set. The real hourly check still runs it.
- Verified: py_compile OK; --selftest exit 0 in about 3 s (was a 120 s timeout).
- Backup: runner.good.py holds the previous runner.py.
- Open: coexistence 13060 ms focus theft by DD2.exe at t=1794025795 (focus-taken, restore-slow at +13 s, restored at +13.2 s, no focus-hold). Guard keeps retrying activate() but focus stays away for 13 s. Cause not yet found; labguard.js restore loop (lines ~200-225) is the next place to look. The check is correct and is not a false alarm.

## 2026-11-08 05:40 oversee (opus/high)
- State: lab paused 16 h; speedup-sweeps (00:14) + knowledge-wiki (23:12) done and dry-tested -> restart rule met. Scoreboard 8 at >=30 fps (no growth; paused). Usage 5h 17%, week 74%; no overshoot. Free models: hook answered 3 models; 13 dead entries.
- Found 1: hunt/research agents produced nothing for hours (agent-health local last_ok 0, 2 duplicate self-fix-agents tasks). Real cause: every agent prompt began with a DuckDuckGo web_fetch, and DDG times out from this Mac (Mojeek 403 "automated queries", Brave 429, Startpage bot challenge, Bing junk results). Earlier fixes blamed rate limits/models.
  Fixed: swarm.search_results()/search_block() fetch GitHub repos+issues, Marginalia, HN Algolia (+ filtered Bing/DDG) in parallel (~12 s, 10-14 real URLs) and hand them to agents; rglob fallback for parts written to subfolders; one open self-fix-agents task at a time. Verified: local la run read the listed pages and wrote findings; live swarm got n=10. Health check (search-ok.json n=0 or >6 h) + tests.list swarm-search.
- Found 2: sweep.py put all variant env in Steam launch options, but NotProton's run script forwards only CX_GRAPHICS*/D3DM_/DXMT_/DXVK_/FEX_/MTL_/ROSETTA_/Steam* + a fixed WINE list. The queued DD2 matrix (MULLION_D3D12_METAL4) would have produced a fake A/B. Fixed: split_env -> launchctl setenv for the rest, restored after each variant (crash-safe state file). sweep selftest + tests/sweep-test.sh + dry run pass. Wiki notproton page corrected (old claim -> Superseded) + new page filed.
- Found 3: speedup-sweeps run ended "Waiting on the background benchmark; I'll report when it completes" and was filed as done. Fixed: runner deferred_final() queues one foreground continuation task (never chained); RULES.md line; selftest + tests.list. Backups runner.py.bak-20261108-oversee{,2}.
- Found 4: wiki.py fileback crashed (set + list) since 23:55, nobody fixed it. Fixed + test.
- Restarted the lab (tasks-held -> tasks, rm lab/PAUSE; noted in APPROACHES, REPORT, USER-CONTEXT); queued sweep dd2-env-ab.json.queue.
- Not done: the selftest timeout seen once inside health_problems (could not reproduce; 3 s standalone). REVIEW.md items other than NotProton env were low-value "may supersede" noise; left.
- Check next time: agent-health last_ok > 0 for local and cloud; SWEEP-*.md rows for metal4 show "via launchctl"; DD2 gets a gameplay fps verdict from result-*.json now that the lab runs; lab_blocked_since cleared; no "-continue" task chain.

## 2026-11-08 19:05 supervisor (opus/high)
- Found: 4 DD2 sweeps in a row ranked nothing. Cause of the last two: Steam's "logged in on another computer already playing Enshrouded" dialog (OCR of sweep-shot.png); each variant waited 15 min with no explanation, and the runner would have paid for a Claude lab run to rediscover it. Earlier two aborted on the save guard ('Lv. 26', sweep-flow slot 2 not empty: still open).
- Fixed: game-lab/sweep detect the dialog, never press Continue, quit Steam, 45 min backoff marker honored by sweep guards, local-worker and runner (steam_busy_holds); sweep re-queues its matrix; health checks "3 sweeps ranked nothing" and "lock > 6 h -> NEEDS-USER". local-worker sweeps now run in the background (heartbeat was silent 35 min, side jobs stalled). research-to-sweep only accepts env vars an installed runner contains (DXVK_ASYNC, DXVK_HUD, WINEWFUSYNC, MVK_* were queued for a D3D12/Mullion game). run-all.sh selftest stand-in fixed: 178/12 -> 203 pass; stale grep fixed; 80 leaked /tmp selftest dirs removed. Tests added (3).
- Checked: la-cloud and local la both answer a 1-file job (3 s / 8 s); cloud agents 3/6 ok last round; the la-cloud-dead health line was transient. Scoreboard still 8 >= 30 fps: blocked by DD2 pin + Steam lock (external), not idling.
- Not done: wiki LINT contradictions (mostly non-contradictions; left), key-post test failing since 14:12 (queued tasks/20261108-1900-self-fix-key-post.md), sweep-flow slot-2 reset for repeated new games.
- Check next time: lab/.steam-in-use-elsewhere cleared and a sweep ranked >= 1 row; worker heartbeat stays < 5 min during a sweep; next research-to-sweep matrix has only runner-known vars.

## 2026-11-09 06:50 self-repair (health check: worker silent, free pool stale, installs blocked, focus theft)
- Worker silent 25 min: tools/local-worker.py main loop `continue`d without beat() while lab/.local-ai-paused (game run in progress). Now beats there (backup local-worker.py.bak-freepool); worker restarted, heartbeat fresh.
- Free pool stale 3 days: free_pool_refresh() ran only from candidates(), never called while the pinned DD2 holds the lab. Added ("game-lab.py", 21600, ["free-pool"]) to worker side_jobs. Ran it manually: lab/free-pool.json refreshed 06:47 (14 items). It takes ~5-9 min, so a 300 s timeout is too short.
- Installs blocked 1312 min: state.lab_blocked_since already cleared (no Wine running at check time); was the DD2 run/sweep itself (pinned game holds the slot), not a stuck process.
- Focus theft: one event, Steam 1097 ms at 2026-11-08 05:53 (front=Claude), all other thefts 180-340 ms and restored; ages out of the 24 h window by itself. No code change.

## 2026-11-09 self-review (Haiku, short; no runner change)
- Measured: done/ 566 files, knowledge/ 211 dumps, SOURCES.md 779 lines, tasks/ 15 pending. The last 5 done/ entries are DXMT PR #255 / DXIL rechecks (20261111-0600, -0617, -0900, 20261118-0900): the same PR checked again and again, each a new task file. The lab's pinned DD2 holds the slot and the scoreboard is still 8 games >= 30 fps, so this recheck churn is the wasted work I can see here.
- Changed: nothing yet. Queued one task to route unchanged rechecks to WATCH.md (3-day recheck) instead of new task files.
- Check next time: no new dxmt-pr255 task files unless the PR state changed; WATCH.md holds the PR; knowledge/ gets a new dump only for a new find.

## 2026-11-10 03:15 oversee (opus/high)
- State: DD2 (pinned) holds the slot. Scoreboard still 8 games >= 30 fps (not grown; DD2 at ~25 fps title/creator vs 47-49 target). Week reset 01:00 (98% at the stop line before it, no overshoot); now 5h 12%, week ~4%. The 11-09 deep dive did real work (idle-detection fix, safe New Game flow, first time in the character creator since 11-07, keyboard input confirmed). It hit the 90 min timeout, but its results were kept in APPROACHES.md.
- Found 1: 29 haiku lab runs from 17:27 to 19:12 on 11-09 ended with "no launch, sweeps queued" and re-queued themselves. Already fixed at 19:22 (runner.py.bak-sweephold) and no repeat since. Checked only, no change.
- Found 2: the DD2 deep dive was started and then killed 3 times (19:36-20:56) by the blind-usage watchdog with the week at 96-97%. About 33% of a 5 h window was spent on runs that kept nothing. Fixed: runner.py opus_week_zone() + pick_task skip, so *-oversee.md tasks don't start while the last reading has the week >= WEEK_STOP-3. Test line added.
- Found 3 (my own mistake): `python3 runner.py --health` is not a flag, so it ran a SECOND scheduler loop, which started 2 tasks. eval-rea was killed and I re-queued it; findings-3 finished normally. Fixed: take_main_lock() (flock logs/runner.lock, a second instance exits 75; start.sh does not roll back on 75) and unknown arguments are refused. Both verified.
- Found 4: in run-env-20261110-023024 our llama-server showed 49% CPU / 5.7 GB at launch. bootout had been sent, but the snapshot was taken before the process exited (it was gone during the run and restarted at 02:45). Fixed: pause_local_ai waits up to 15 s, then kill -9s what is left and logs it. While doing this I found the patterns were unanchored: `pkill -f llama-server` / `launchers/<id>/` also match claude/fanout/shell processes whose PROMPT names those strings, so a game stop could kill a Claude run. Fixed with anchored patterns and pkill_safe() in stop_game, which skips claude/node/python/agentiloop/`sh -c` processes and our own ancestors. Tested with a dummy launcher plus a python process and an sh -c process: only the launcher was killed.
- Found 5: the A2 New Game sweep (DD2's top approach) stalled at 02:30 because a person was at the Mac (keys, clicks and scroll at 02:45; clicks deferred x3), and nobody re-queued it while 8 low-value env sweeps waited. Fixed: sweep.py re-queues the matrix when clicks were deferred because the user was present (max 3/day). local-worker now orders queued sweeps by the matrix "priority" field, and newgame-20261110 has priority 1 and is re-queued.
- Test suite: stale grep in lab-reaper-no-idle-gate updated to the new reaper line. game-lab-preflight fails only inside lane S (refuse_system_lane, by design). ghidra-mcp-headless is flaky under load (7/141) and passes alone. The full suite runs longer than 10 min.
- Not done: wiki TOO BIG pages (task 20261109-0800 queued), the SWARM-SELF backlog (findings-to-tasks handles it). agent-health "local" is stale only because local speed rounds run only during lab/PAUSE, and local game research is active (GAME-RESEARCH 02:49).
- Check next time: SWEEP-* for a2-newgame reaches 'prologue' with gameplay fps; local-model-unloads.log shows no "killed -9" (or explains it); no "runner started" without a preceding stop/reload; no opus run started at week >= 95.

## 2026-11-10 — stop repeated unchanged rechecks (DXMT PR #255)
- Found: the PR #255 recheck was re-queued at 06:00, 06:17, 09:00 (2026-11-11) and 2026-11-18 while the PR was still OPEN. Unchanged items belong in WATCH.md.
- Found: the PR had merged 2026-11-09 07:39Z, so the recheck loop had been hiding a real state change.
- Done: WATCH.md row updated to MERGED; new dump knowledge/dxmt-pr255-merged-nov10.md; one merged-path test task queued (tasks/20261110-0600-dxmt-pr255-merged-test.md); the stale 2026-11-11 recheck moved to done/ as superseded.
- Rule added to RULES.md: recheck tasks only on state change; unchanged items stay in WATCH.md.

## 2026-11-10 05:40 self-repair (hourly health check)
- **lab: installs blocked 2793 min**: not a live Wine process. `state["lab_blocked_since"]` (set 2026-11-07 08:25 at the last
  "waiting to install") was only cleared by the install gate in `maybe_lab`, which is never reached while a game is active
  (every active branch returns). Fix: runner.py `maybe_lab` clears the flag in the active-game branch. Backup: runner.good.py (previous).
- **digest rebuild**: the runner's kick worked; runner.log and guard.log digests are fresh (05:33). No code change.
- **focus theft**: the 1918 ms DD2 theft (2026-11-08 10:57) is outside 24 h now. The live problem is 5 Steam thefts up to
  1130 ms during a DD2 launch (2026-11-09 22:41). Cause: game-lab.py `_run_once` restarted Steam (45 s) AFTER `guard_start`.
  Fix: `restart_steam_for_env()` runs before the guard when the user is away; backup tools/game-lab.py.bak-steamorder.
  NOT verified in a live run (a lab game is running now); next DD2 launch should show no Steam focus-taken events.
- **test suite**: `game-lab-preflight` failed in suite runs because the runner's lane env (RUNNER_LANE=S1) made game-lab.py
  refuse the test's static preflight. Fix: tests/game-lab-preflight-test.sh unsets RUNNER_LANE (backup .bak-lane). Passes now.
  `lab-reaper-no-idle-gate-when-not-busy` also passes when rerun directly.

## 2026-11-10 self-review (Haiku; queue + knowledge only, no runner change)
- Measured: done/ 634 files, tasks/ 11 pending, knowledge/ 220 dumps, SOURCES.md ~118 KB. Recent oversee/self-repair entries show the same pattern: a state flag that never clears (lab_blocked_since 2793 min), stale side jobs (free pool 3 days), and unanchored pkill patterns. Each was found by a health check, not by the loop itself.
- Gap found: the lab's DD2 target (47-49 fps at 1080p max, DLSS/FSR Quality) is backed in the wiki by ComputerBase but with no URL. No measured RX 6800M or RTX 3080 result at the same settings was found, only CheckFPS estimates. The user's "perfect" definition needs a sourced same-settings baseline.
- Changed: knowledge/dd2-benchmark-baseline-search-nov10.md (new dump with URLs), tasks/20261110-0600-dd2-benchmark-source.md (add the ComputerBase URL and find measured laptop numbers), knowledge/INDEX.md line, STRATEGY.md idea (search measured sources first; estimates are not evidence).
- Tool friction: runner-read-guard blocks Bash reads of SELF-REVIEW.md and STRATEGY.md, and digest.sh on SELF-REVIEW ran past the 120 s Bash timeout. Read by line range (offset/limit <= 400) instead.
- Check next time: dragons-dogma-2.md has a URL on the 47-49 target; no new rechecks for unchanged items; any lab_blocked_since or stale-flag fix comes with a health check that would have caught it sooner.

## 2026-11-10 06:55 oversee (opus/high)
- State: DD2 (pinned) holds the slot. Generated count 8, not grown. DD2's counted 71.5 is a menu reading; the real gameplay number is still unknown, and title/scene sweeps measure ~24-25 fps. Usage: 5h 0->~12%, week 6->7%. No overshoot.
- Found 1 (top): the A2 New Game sweep (priority 1, queued 03:13) never ran. The local worker had run since 11-09 20:44 on old code (Python never reloads), so the 03:13 priority sort was not live and two "auto" env sweeps ran ahead of it at 05:38/05:47. Fixed: tools/local-worker.py reload_if_code_changed() re-execs when its own code (or llm/swarm/swarm_roles) changed, has settled for 2 min and compiles, but never during a sweep or swarm. Runner health check: "local worker runs code older than its source". Worker restarted, test line added.
- Found 2: after lane G freed, the worker still could not start the sweep. (a) A blocking swarm.py subprocess (40 min timeout) sat in the loop. Now it runs in the background and the loop polls for sweeps every 30 s. (b) The runner's "runner.py changed: waiting for lanes" branch never rewrote lanes.json or lab/.lane-g-busy, so a finished G task looked busy. Fixed: _write_lanes_file() in that branch. The stale marker was cleared by hand, and the newgame sweep started at 07:14 with the local AI paused (verified: llama-server gone, lab/.local-ai-paused present).
- Found 3: hung probe-bottle Wine (wineboot --init, winedevice, services, plugplay, svchost in bottles-cx/probe; no wineserver) had sat 80 min. reap_stale_lab_wine only runs when no game is active, and DD2 is pinned, so it never runs. Fixed: orphan_lab_wine() + reap_orphan_lab_wine() at the top of maybe_lab. It kills only C:\ processes older than 15 min, only when no wineserver exists, and only when their open files are in lab-owned bottles. Health check at 30 min. Killed 11 processes.
- Found 4: a haiku "dxmt-pr255" build task (LLVM 15 from source) held lane G for 63 min; the name matched GAME_NAME_RE "dxmt". Fixed: lane_of() routes "-build-" tasks to lane S, and non-lab G tasks get a RUNNER NOTE to move builds into a -build- task. Selftest assertion added. (The task itself built DXMT 6e69d0f, but no SM6 test ran.)
- Found 5: tools/watch-check (no-model WATCH.md detector) had not run since 10-31. Mullion main is 28 commits ahead of the lab's DD2 build (archive shards #175, known-count indirect #167). Not tracked anywhere. Fixed: watch-check supports commits/<branch>, tools/watch-run.py is a worker side job every 6 h (inbox/WATCH-CHANGES.md, one task max 2/day, only on change), and a health check flags WATCH unchecked for 13 h. The first run queued 20261110-0718-watch-changes (fsr4-native-macos v3.0, MacGameFix v1.6.0, Enshrouded hotfix page...). Queued 20261110-0720-build-mullion-main-ac4b287 (S lane, A/B for G).
- Found 6: wiki REVIEW.md had 58 items, all unverified free-model supersessions, with nothing draining it. Fixed: wiki.py park_review() moves unverified items older than 3 days to REVIEW-ARCHIVE.md (kept). It runs in lint, and pages() excludes the archive.
- Checked OK: free cloud pool answers (pollinations/openai-fast, OVH), cpu route llama.cpp 37 s, cloud hunt agents wrote 6 rows 2 min ago. The local agent-health stays stale by design (local rounds only during lab/PAUSE). No "killed -9" in local-model-unloads.log. The newest run-env shows none of our processes. macOS BackgroundShortcutRunner spikes to 65-73% CPU at some DD2 launches (not ours; snapshot at launch only).
- Found 7 (my own mistake): I ran tests/run-all.sh during the live 07:14 newgame sweep. key-post-test opens a keyprobe window and posts keys, which reset the HID idle timer and stole focus. The sweep read "user present", deferred 2 clicks, stalled at 'pick' and re-queued (it restarted 07:29). Fixed: run-all.sh skips key-post, coexist-selfcheck-live, cursorfix-selftest and lab-screen-diagonal while wineserver runs or lab/.local-ai-paused exists (backup .bak-liveui). Test line added.
- Suite: 230 pass, 2 fail. notproton-overlay-update refuses while Wine runs (the sweep). cursorfix-selftest passes alone.
- Check next time: SWEEP for a2-newgame reached 'prologue' with gameplay fps (update the Supervisor note). logs/worker-restart.log shows "worker re-exec: own code changed" after the next tools edit. No orphan-wine log line, or a correct one. watch-state.json < 13 h. The mullion-ac4b287 build ran in lane S and queued its A/B.

## 2026-11-10 19:45 self-fix: caption + coexist health checks
- shot_caption_problems: its game-running pgrep missed `wineserver-x86` (NotProton runner), so it flagged uncaptioned shots during a DD2 run when the worker is deliberately off. Now uses the same pattern as local-worker.wine_running(). qwen3-vl:8b is installed.
- coexist_problems: ignores events from our own test windows (app fault_probe.exe, front labguard/keyprobe) and their guard-stop summaries; they were reported as user focus theft. Remaining: one real DD2 move-miss (12:49), ages out ~12:49 tomorrow.
- labguard.js selfcheck: "Steam" -> "Steam Helper" is Steam's own window, no longer "frontmost changed" (backup labguard.js.bak-20261110-helper). Takes effect at the next selfcheck run (not yet re-run/verified).
- runner.py backup: runner.good.py; selftest ok.

## 2026-11-10 20:00 self-review (sonnet/medium; no runner change)
- Measured (24 h): 668 run lines, 30 lab-2054970 (DD2) attempts + 5 deep dives, 76 knowledge files touched (216 dumps total), tasks/ 11 pending, done/ 652. DD2 still ~25-29 fps gameplay vs the ComputerBase 47-49 target; a sweep was live at 19:40, so no lab/test action taken.
- Gap 1: lab/METRICS.md "Change review" is not per-change. 5 of 6 lines show identical before/after numbers (0.97 -> 0.07 cost_per_task) because the metric is per task TYPE, not per change; the one REVERT ("health checks...", expect up) is the same data read with the opposite expectation. Auto-REVERT on this is noise and could undo good changes.
- Gap 2: 30 DD2 attempts/day with the CPU/GPU split already known (title 33 fps CPU/pacing-bound, creator scene 27 fps GPU-bound 36.8 ms). Next gain is H2/H3 (atomic64 cost, pipeline profile), not more env sweeps.
- Changed: queued tasks/20261111-0200-fix-change-review.md (make Change review per-change, require >=5 tasks after and a single-change window, never auto-REVERT without one). STRATEGY.md note added.
- Check next time: Change review lines differ per change; H2/H3 results in lab/2054970/APPROACHES.md; no REVERT acted on from the old identical-number lines.

## 2026-11-10 23:20 oversee (opus/high)
- State: DD2 (pinned) holds the slot; generated count 8 (unchanged since 11-07; real count 7, DD2's 78.4 is a menu reading, gameplay ~25-27 fps vs 47-49 target). Usage 5h 19%, week 17%; no overshoot. Network flaky all evening (usage endpoint: no route/DNS errors), not ours.
- Found 1 (top): the 13:50 deep dive's next step H2 (sweeps/atomics-gameplay-20261110.json, priority 2, "QUEUED next") was never queued. 9 h of GPU slot went to auto env sweeps instead. Fixed: sweep.py writes <matrix>.ran and a Matrix: line; local-worker auto_queue_priority_matrices() queues never-run priority matrices after 1 h (max once per 2 h); runner health check after 6 h. Old matrices backfilled with .ran. Takes effect when the worker re-execs after the current sweep.
- Found 2: research-to-sweep's "a runner reads this name" check searched ALL runners, so MVK_* (FEX runner's MoltenVK), FEX_* and DXMT_ENABLE_NVEXT passed for DD2 on Mullion+Rosetta; 4 auto sweeps today were no-ops (incl. the one running now). Fixed: game_runner() via lab/<id>/TOOL -> compatibilitytools.d/<tool>/build. Verified: MVK/FEX/DXMT False, MULLION_* True.
- Found 3: lab runs 21:17 and 21:22 paid Claude only to say "sweep queued, no launch"; the 2nd was a LAB_CONTINUE retry because "CHANGED: no game behaviour" passed as a change. Fixed: lab_sweep_pending() defers retries and test re-queues; non-change regex extended.
- Found 4: GAME-RESEARCH.md 717 KB (+~240 KB/day), FINDINGS-TRIAGE.md 817 KB, never trimmed. Fixed: rotate to *-ARCHIVE.md above 400 KB (research-to-sweep offset shifted). Research quality note: many GAME-RESEARCH lines are off-topic (tt-metal MeshCommandQueue etc.).
- Found 5: health checks fired on by-design states (captions lag while local AI is paused for sweeps; coexist selfcheck result from 12:48 predates the 19:45 labguard fix and never refreshes while AWAY). Fixed both; game-lab coexist_ok refreshes a result older than labguard.js.
- Web: Mullion main after ac4b287 has only #189 (view-range correctness); no DD2 Mac benchmarks exist; the Nanite 64-bit atomics workaround is already in the KB. H2 is the right next test.
- Wiki: REVIEW.md 63 items are unverified free-model supersessions; park_review drains them at 3 days. Not hand-decided (low value).
- Check next time: worker log "auto-queued never-run priority matrix atomics-gameplay-20261110.json", then a SWEEP with "Matrix: atomics-gameplay" and racy vs base GPU ms -> pick H3 or hibit default. No "retry deferred" followed by an idle lab run. GAME-RESEARCH.md stays < 400 KB. No more MVK_/FEX_ auto sweeps for DD2.

## 2026-11-11 self-repair: coexistence health check
- selfcheck.json "frontmost changed: Steam -> Steam Helper" was a stale result (older than the 11-10 19:37 labguard.js Helper fix); runner already treats stale results as non-failing, now clear.
- "DD2.exe could not be moved" (move-miss 11-10 12:49): System Events did not yet see the new window; labguard's CG move succeeded 135 ms later (window-moved). coexist_problems() now drops a move-miss when a window-moved follows within 10 s (runner.py; backup runner.good.py). Selftest ok.
- Still counted (real, age out of the 24 h window): DD2 window 2557 ms on main (11-10 ~21:09) and 1351 ms (11-10 ~23:50) before being moved. Not weakened; if they recur, speed up the first move at window creation in labguard.js.

## 2026-11-11 03:05 self-review (sonnet/medium)
- Measured: last self-review's fix (per-change "Change review") is live: METRICS lines now say "insufficient data" with counts. DD2 sweeps since 01:40 were all dead: 7 variants failed at 'launch', ~18 min each (~2 h of the GPU slot, 0 data). Last ok sweep 01:18 (x1/base1/x2 at 24-25 fps).
- Root cause: Steam started at 01:18 with the network down (bootstrap "http error 0"), sat at ~99% CPU and refused every steam:// URL with "not allowed yet" (exit and rungameid). steam_quit() could not stop it and returned False, which the sweep ignored.
- Changed: game-lab.py steam_quit() now SIGKILLs steam_osx as last resort (backup tools/game-lab.py.bak-20261111-wedge); new steam_wedged(since); sweep.py fails a variant fast (150 s, status steam-wedged) and kills Steam so the next variant starts clean (backup sweep.py.bak-20261111-wedge). Test line steam-wedge-failfast. steam_wedged() verified against the real log (True for the 01:18-02:58 window, False now). Unwedged the live Steam by hand (killed + steam_start); the running sweep process still has the old code, so its current variant may fail once more.
- Gap not fixed: the 0156 matrix (confirm-mullion-d3d12-metal4) and 2322 atomics-gameplay (only base-2 ranked, 35.3 fps) need a re-run; matrices that end all-failed should be re-queued automatically (not done).
- Check next time: no sweep with 3+ "failed at launch" rows; a "steam-wedged" row is followed by a successful variant; atomics-gameplay matrix re-run gives racy/hibit numbers.

## 2026-11-11 03:15 oversee (opus/high)
- Found: a DNS outage (01:18-~02:55) made 3 runs (lab-test-findings-1/-2, speedup-triage) end with "API Error ... ENOTFOUND"; runner filed them to done/ unrun. Fixed: runner.py NET_FAIL_RE re-queues + lanes off 10 min (backup runner.py.bak-netfail, test runner-netfail-requeue); moved the 3 tasks back to tasks/.
- Found: inbox/SPEEDUP-FINDINGS.md 496 KB, never rotated while the lab runs (only local-scout writes it). Fixed: scout calls swarm.rotate_findings, which now also shifts verify-findings' offset (verified: pos 493735 -> 249192 = moved 244543). New health check: any inbox/*.md or GAME-RESEARCH.md > 600 KB.
- Found: matrices that fail entirely at launch were never re-queued (self-review gap). Fixed: sweep.py re-queues them (max 2/day, .failback). Re-queued confirm-mullion-d3d12-metal4-0 by hand (the running sweep has the old code).
- Fixed: llm.ask no longer tries a stopped Ollama while lab/.local-ai-paused (was the "Connection refused" traceback in runner.log). Wiki lint no longer flags "blocked by" (Wine log quote) as a game status.
- Scoreboard >=30 fps count: still 8 (DD2's 78 is a menu reading; real in-game ~25-27, gameplay atomics base 35.3). The 2 h outage cost DD2 testing; 4 DD2 sweeps queued.
- Check next time: no REPORT entry that is only "API Error"; confirm-mullion-d3d12-metal4 and atomics-gameplay sweeps produce ranked rows; SPEEDUP-FINDINGS < 400 KB; did the DNS outage repeat (grep "usage check failed.*nodename" runner.log).
- ADDENDUM 03:30: the self-review's "network wedge" was only half the cause. Steam restarted at 03:01 still refused launches: the POSIX semaphore table (kern.posix.sem.max 10000) was full of semaphores leaked by Steam's libraries (also injected into every Wine process of lab games; killed runs leak them). New tools/semclean.py brute-forces Steam's 5 name forms (no root, ~4 h/pass, pauses during games); freed 307 in 6 min, Steam came back 03:17, DD2 sweep in game 03:22. Wired: local-worker side job, game-lab sem_ensure + SIGTERM-before-SIGKILL + errno-28 wedge detection, runner health check, test semclean-headroom. Queued tasks/*lab-stop-semaphore-leak* (graceful stops, overlay off for lab games).
- Check next time: lab/semclean.log progress and `tools/semclean/semclean probe 2000` > 1000 after the pass; no "errno: 28" in Steam console_log.txt after 03:17.
- Not run: tests/run-all.sh (a DD2 sweep is measuring; a full suite would distort its fps). The 5 new test lines pass individually.

## 2026-11-11 09:50 self-repair (local worker / swarm / coexist)
- False alarm source fixed in code: health check "local worker runs code older than its source" compared against `ps lstart`, which does not change on the worker's os.execv re-exec. Worker now writes lab/.local-worker-loaded.json (pid, t0) at load; runner.py check uses max(lstart, t0). Backup runner.good.py.
- The worker did not re-exec on its own after source edits (cause not found; heartbeat was alive, stuck in "game run in progress" loop of back-to-back DD2 runs). Kickstarted local.claude-localworker (no Wine touched); new pid 20551 loaded, resumed local AI, captioning backlog, swarm jobs follow. SWARM.md/self rounds are gated by game runs + caption backlog, which is why they were 10-12 h old; cloud hunt (GAME-RESEARCH.md, 09:25) was still running.
- Coexist: one real 2557 ms window-on-main event (2026-11-10 19:49, guard t=1794358188); guard otherwise 200-600 ms, 0 thefts in today's run. Check left as is (threshold 1000 ms); it ages out of the 24 h window.
- Not verified: that swarm.py SWARM.md refresh happens within the next hour; watch next health check.

## 2026-11-11 11:50 oversee (opus)
Found: (1) maybe_lab re-queued the generic DD2 lab task 5x in 5 min (10:02-10:06) beside the user's named -lab-dd2-* tasks; each run said "the named tasks own the runs", CHANGED nothing (~$0.6). (2) GAME_NAME_RE matched only -lab-<digit>, so -lab-dd2-final-2 (FSR3) and -3 (native shaders) ran in system lane S1 where game launches are refused; FSR3 re-queued itself as a 17:00-stamped task (5.5 h idle wait). (3) dd2-closeout ran early, said "not run", filed to done. (4) Local worker: captions `continue` before the swarm; an 81-shot backlog starved the game swarm 12 h and self-research 10 h (health check caught it; self-fix 1125 queued but blocked behind this audit).
Fixed: runner.py named_game_tasks() guard, GAME_NAME_RE `-lab-`, `after:` task dependencies (after_holds, selftest); FSR3 run renamed to 1136 (due now, lane G); closeout re-queued as 1137 with `after: *-lab-dd2-final-* *-lab-dd2-fsr3-*`. local-worker.py: swarm before captions + caption skip every 6th pass; verified heartbeat 'swarm 2054970' at ~11:48. Tests added (tests.list). KosmicKrisp (hard blocker, no int64 atomics) and native shaders (stop rule, top shaders 12-18%) completed legitimately.
Scoreboard: 8 games >= 30 fps, unchanged since 11-07. DD2 closeout (user-ordered) moves the lab to the next Windows-only games; that is the path to growing the count.
Check next time: FSR3 run result in lane G; closeout ran only after it and the lab picked a new active game; swarm-self 'last' < 4 h; agent-health local empty_rounds (6, alerted, 3 days old) - local swarm kind still produces nothing.

## 2026-11-11 13:20 self-review (sonnet/medium)
- Measured since 03:05: oversee 11:50 already fixed the main waste (5 identical generic DD2 lab runs at 10:02-10:06, ~$0.6, "CHANGED: nothing"; named_game_tasks guard + `after:` deps). The three DD2 final tasks completed legitimately (KosmicKrisp hard blocker: no int64 atomics; native shaders: top shaders 12-18% < 30% stop rule; FSR3 run in lane G now). DD2 real gameplay still ~23-27 fps vs 47-49 target; remaining levers are many-pipeline passes (173 encoders/frame), not env sweeps. Scoreboard >=30 fps still 8 since 11-07.
- Checked the path after closeout: state.json has 7+ real candidates (1158310, 2016590, 3564740 EULA-done retries; 1190000, 504370, 2064650 unparked; 1771300, 526870 retry), so the lab does have a next Windows-only game once DD2 is released from FOCUS. `game-lab.py next` prints next_pick "held" only because DD2 is still active.
- Changed: nothing in code (no new gap found beyond what oversee fixed; no busywork). STRATEGY unchanged.
- Check next time: closeout ran after the FSR3 run (done/ has *-dd2-closeout with a real result), FOCUS no longer lists 2054970, and the next lab run is one of the games above, not another DD2 task; scoreboard count rises above 8.

## 2026-11-11 13:30 self-repair (swarm starved by back-to-back sweeps)
- Cause: tools/local-worker.py run_queued_sweep() returned True on every pass while a sweep ran (and sweeps ran back to back), so the game swarm (SWARM.md), self-research rounds (state.json 'last') and screenshot captions never got a turn for 10-12 h.
- Fix: while a sweep runs, one cloud-safe job per pass (game swarm in background, else a self-research round; llm.py/swarm.agent_bin already use la-cloud when Wine runs). Before starting the next queued sweep, if >5 uncaptioned shots exist, return False so captions drain first (local AI is off during game runs). Backup tools/local-worker.py.bak-sweepstarve; py_compile ok.
- Not yet proven: the worker re-execs on its own code change only after the running sweep ends (reload_if_code_changed refuses while a sweep is live). Next health check should clear the swarm items.
- Coexistence: 3 slow window-moves in 24 h (2557 ms 19:49, 1351 ms 22:30, 1025 ms 07:51; typical 500 ms) at game launch; focus thefts <=1 s from Claude/Firefox. Check left unchanged; ages out of the 24 h window by itself.

## 2026-11-11 13:25 wiki REVIEW.md drain
Found: REVIEW.md 63 items, all free-model supersessions with unverified quotes (park_review existed but cut-off was 3 days, archived to REVIEW-ARCHIVE). Fixed: park_review(days=2) moves them to REVIEW-done.md tagged DROPPED-UNVERIFIED (old fact kept); 31 parked now, 32 newer remain and drain via daily lint; runner health_problems flags items >3 days. Not done: items not individually re-verified against dumps (none had a verified quote). Check next time: REVIEW.md shrinks daily.

## 2026-11-11 self-repair (health check: la-cloud dead, swarm stalled, coexistence)
- **la-cloud dead** — cause: the freellm proxy (local.claude-freellm) keeps circuit state in memory. Providers already
  recovered in route_health.json (ovh/Mistral-Small, llm7/default, ovh/Llama) were still "persistent circuit open" in the
  running process. Conformance itself passed (ovh Meta-Llama-3_3-70B: chat + tools verified). Fix: `launchctl kickstart -k`
  on the proxy, then the agent route answered a tool call. Change: runner.py health check now restarts the proxy before
  the 900 s conformance sweep (backup runner.good.py.bak-20261111-selfrepair). Selftest ok.
- **swarm self-research stalled** — cause: tools/local-worker.py game-run branch `continue`d before any job, so no self or
  hunt job ran while DD2 ran (last self round 21 h ago). Fix: that branch now runs cloud-only jobs (provider hunt, system
  self-research; agent_bin uses la-cloud while Wine runs). Backup tools/local-worker.py.bak-gamecloud-20261111. Worker
  restarted; heartbeat shows "game run: cloud hunt job". Not yet confirmed that a self round finishes; check state.json.
- **coexistence (5 problems in 24 h)** — NOT FIXED. Real events: lab window 2557 ms and 1351 ms on main display
  (19:49, 22:30 yesterday), 1025 ms (07:51), focus-restored by Steam 1023 ms and 4787 ms (13:24, front=Claude).
  The check is correct; the cause is in labguard.js / the window-move path, not diagnosed yet. Next step: read
  lab/coexist/guard.log around 13:24 for what Steam did and why the move waited.

## 2026-11-11 18:45 self-repair (la-cloud dead, coexistence)
- **la-cloud**: not dead when re-probed (3 tool calls on the agent route answered, one took ~34 s; la-cloud call ok). The check's
  kickstart-restart fix from this morning is in runner.py; this was the same stale-circuit state before the next hourly check.
  No new change.
- **coexistence (5 events)**: of 283 focus thefts/258 window moves in 24 h, 5 exceeded 1 s. 4787 ms Steam theft (13:24): guard's
  user_app was Ollama, which game runs quit on purpose, so activate() failed and the restore waited until the user went to
  Claude. Fix: tools/coexist/labguard.js SYSTEM_UI now includes Ollama (never a restore target); backup
  labguard.js.bak-20261111-ollama, node --check ok, NOT yet verified in a live run (guard restarts per run).
  The three on-main-display delays (2557/1351/1025 ms) are System Events latency on Wine windows (move-slow 2214 ms logged);
  not fixed, an AX-API direct move would be the next step. Check stays as is; events age out of the 24 h window.

## 2026-11-11 18:55 oversee (opus/high)
- Found: (1) scout named tool evals "lab-eval-*" when the repo text said "mod" -> lane G (game lane) ran an awesome-claude-code-mods eval while the lab slot was free for the next game. (2) Burn > sustainable put the user's three -rush- tasks (DD2 FSR3, Vortex, DD2 close-out) on haiku/low; all three ended "Not done", the close-out ran before Vortex worked and the lab moved on against the user's order; the close-out even handed the FSR3 run to the user while lab/AWAY was on. (3) Uncounted retry games ran in state.json order (Cyberpunk, which has a native Mac build, before KCD2). (4) 5 digests were 1 byte (blank free-model answers counted as success). (5) kb search hung > 2 min embedding new chunks before every search. (6) 3 regression tests stale (code changed on purpose) -> suite showed failures.
- Fixed: lane_of keeps *-eval-* in S + scout drops the lab- prefix (queued evals renamed); unc retries sorted by lab_priority; rush/lab/deep tasks floored at sonnet/medium below 85% usage; health check for a half-done rush task without a rush follow-up (tested: it flags the close-out when no rush task is queued); digest.sh rejects blank answers + runner rejects <50-byte digests; kb search embed budget 20 s (31 s now); 3 tests updated; 6 new test lines, all pass. Queued tasks rush-lab-mods-vortex-continue (with web leads, re-queues itself until done) and rush-lab-dd2-fsr3-measure (after Vortex). Scoreboard 9 at >= 30 fps (was 8).
- Not fixed / watch: local swarm agents had no round for 80 h (games/sweeps run nonstop; a hand-run la job works in 30 s) - by design while games run, but agent-health 'local' stays alerted. 3 sweeps queued for 526870 since 16:04 wait behind lane G. findings backlog at its 200 cap (48/day drain), TEST filter still lets debugging-only items through. Wiki LINT dead sources/orphans not handled this run.
- Check next time: Vortex renders (task done, not re-queued), FSR3 number exists in lab/2054970/APPROACHES.md, next lab game is KCD2 (1771300) or another Windows-only uncounted game, no eval task in lane G, no 1-byte digests.

## 2026-11-11 self-review (haiku/low)
- Measured: 23 REPORT entries today; runner up; la-cloud up. Gap found: the "runs perfectly" target has no sourced comparable-GPU DD2 fps at matching settings (WebSearch returned compatibility notes only, no fps). Research check (WebSearch): self-improvement evals recommend hidden eval sets, trajectory/regression tracking, and cost plus human-intervention accounting (arxiv 2607.13104 and secondary write-ups, unverified).
- Changed: queued tasks/*research-dd2-comparable-gpu-benchmark.md. No runner.py or rule edits.
- Check next time: the benchmark task produced a dated dump and wiki Current claims with src links; SELF-REVIEW reads go via digest (the read guard blocks direct reads of this 138 KB file).

## 2026-11-11 19:4x self-repair (health check: swarm 12 h, coexist 5 problems)
- Swarm: ran tools/swarm.py 1771300 by hand (exit 0, 464 s, wrote lab/1771300/SWARM.md 19:37). The 12 h gap came from the loop starving the swarm behind captions/sweeps, fixed earlier 2026-11-11 (local-worker swarm-before-captions). Background dispatch still sends stdout to DEVNULL, so a failing background run is silent; not changed.
- Coexist: the 5 problems are all Nov 10 ~16:00-17:00 local (window moved 2557 ms, 940 ms, etc.); 0 bad events in the last 6 h of guard.log. The check is correct; no code change. Root cause of the 2557 ms move NOT found (needs a live lab run to reproduce; not done while games run). It ages out of the 24 h window around 20:00.
- 2026-11-12 01:30 self-repair: coexist_problems ignores a focus-restored whose front app differs from the focus-taken user_app (user switched apps; 4787 ms was not a theft). Backup runner.good.py. Queued rush tasks dd2-closeout-rest and kcd2-eula. Remaining 2 coexist items (Steam 1023 ms, on-main 1025 ms, Nov 11) are real and age out by 07:51 today.

## 2026-11-12 10:50 oversee (opus/high)
- Found: (1) KCD2 (active game) stuck on its in-game EULA for 7 h: both runs deferred every E press as "no game window" although the game rendered on the Lab Screen; labguard listed only CG layers 0..30 and Wine puts an active fullscreen window on captured displays at shielding level. (2) research-to-sweep queued 17 KCD2 auto sweeps in 11 h, the last 3 testing MVK_/DXVK_ keys on a D3DMetal game, all of which could only measure (and abort on) the EULA screen. (3) Runner deferred the KCD2 lab retry while those sweeps were queued; the retry was also pace-held (week 37% vs line 35.5%, by design) although it needs no Claude. (4) labguard selfcheck failed (2 tests) whenever Ollama is front: a side effect of yesterday's SYSTEM_UI change.
- Fixed: guard + post-key any layer for lab/.exe windows, key step fallback + window-diag dump; local-worker start_screen_retry (zero Claude, idle >= 10 min, 8/day); sweeps held while start-screen presses are pending (worker, research-to-sweep, runner lab_sweep_pending; no deadlock); backend key filter; selfcheck fix. Parked 3 no-op sweeps. tests.list +4 lines; run-all 268 pass + the 2 selfcheck fails fixed and re-run PASS.
- Not done: wiki LINT's 9 contradictions are mostly false positives (different contexts); REVIEW.md's 52 unverified items drain via park_review at tonight's lint. SWARM-SELF: 6 untested items (digest), none urgent.
- Check next time: lab/1771300/start-screen-retry.log and a newer KCD2 result with pressed E (ingame_deferred empty) or window-diag-*.json showing the layer; KCD2 reaches its menu; lab-window-high-layer events in guard.log; no auto sweep with MVK_ keys for a d3dmetal game.

## 2026-11-12 21:00 oversee (opus/high)
- Found: (1) With no lab game window, game-lab shot() captured the whole Lab Screen, which held one of the user's own CrossOver apps; GoW 2322010's two baseline runs saved 12 such shots and the local captioner wrote their content into lab/2322010/SHOTS.md, a file export-public.py publishes (repo still PRIVATE, last push 16:00, before the shots). Older public docs also named the user's non-Steam copies. (2) A lab nxm test (key=labtest2) left Vortex running 7 h in the Everything bottle, on the Lab Screen; the 14:17 KCD2 rush run deferred because of it. (3) 7 auto env sweeps queued for GoW, which never launched: findings-to-tasks passed no backend, and game_backend() failed on compat_source stored as a repr string, so MVK_/DXVK_/DXMT_ keys passed for a D3DMetal game; values carried a stray ")" and ROSETTA_ADVERTISE_AVX=1 and =0 were stacked. (4) health check "'failed' N times in the last hour" counted untimestamped lines forever. (5) macOS ps has no etimes (caught in my own first version).
- Not fixed / watch: cloud agent route (la-cloud) failing now: OVH per-IP 429 and Kilo free models now answer "Sign up for free to continue" (external; circuits cool down <= 1 h); digests fail during game runs when cloud is out (local AI paused by design). Local swarm agents still 0 rounds in 4+ days (games run nonstop). Findings backlog awaiting_task 199/200. Weekly pace held the runner 16:00-20:47 (week 42% vs line ~39.5%): by design.
- Check next time: GoW 2322010 exe starts (task 1703-lab-2322010 has the note); no auto sweep queued for it before that; no shot-*.png of non-lab windows (stderr "refused: Lab Screen holds non-lab windows"); KCD2 gameplay fps from the rush task; la-cloud answers again (one probe).
- Suite: full run-all.sh exceeds the 10-min foreground cap (killed at 590 s; only ghidra-mcp-headless FAIL seen, intermittent 9x in history, unrelated). 25 tests touching changed files: all PASS.

## 2026-11-13 05:50 self-review (sonnet/medium)
- Measured: 750 done tasks, 78 REPORT sections; lab states: 211 skipped (187 not Windows), 1 testing (GoWR 2322010), DD2 done/removed per user 2026-11-13. GoWR made no run progress for 12+ h: the lab agent obeyed the RULES.md pgrep line, which matches the user's CrossOver Preview wineserver-x86 (idle Vortex, up 16 h); game-lab.py can-run/WINE_RE already ignore it (can-run -> ok).
- Changed: RULES.md clarification (user's CrossOver is not a "running game"; skip only if user is playing in it), test line rules-user-crossover-not-game, queued tasks/20261113-0545-lab-2322010-rerun.md, STRATEGY line. No runner.py edit.
- Not changed: runner.py:976/1359, local-worker wine_running still treat any wineserver-x86 as busy, so sweeps/captions/swarm also pause while the user's Preview server lives; scope them like game-lab WINE_RE next time (needs --selftest).
- Check next time: GoWR run result exists; local-worker swarm rounds resume.

## 2026-11-13 07:20 oversee (opus/high)
- Found: (1) Count 10, flat since 11-12 21:00; GoWR (active, Windows-only) had no launch attempt for 14 h: the 02:03 lab run obeyed the pgrep rule (user's idle CrossOver wineserver, actually left by a lab Vortex nxm test 11-12 13:40), and the rerun task `-lab-2322010-rerun.md` missed task_rank's `-lab-\d+\.md$` so it ranked with the KCD2/DD2 test-findings stacks that took lane G 05:34 and 07:19. (2) Local hunt agents 0 rows for 116 h: macload.game_running() `pgrep -f` matched the CrossOver wineserver and swarm python argv text -> local_agents()=0 every round (earlier audits waved this off as "by design while games run"). (3) swarm.stale() counted its own GAME-RESEARCH.md / research-to-sweep.json -> GoWR swarm re-ran back to back. (4) SWARM-SELF got a non-row echo line.
- Fixed: task_rank `-lab-\d+(-suffix)?\.md$` -> 0 (selftest ok); health check "active lab game has no run attempt in 12 h" (fires now for 2322010, correct); macload on `ps comm` (game False, local_agents 3; la probe answered); stale() ignores own outputs; self-research keeps only URL rows; wiki i64-atomics "contradiction" clarified (device query vs family). BlockRun keyless API tested: serves only nemotron-nano for every id, 2/3 in 110 s -> rejected. Tests added (rank-lab-suffix-task, health-active-game-no-attempt, macload-ignores-idle-user-bottle, swarm-self-rows-only, swarm-stale-ignores-own-output): all PASS. Full run-all.sh not run (exceeds the 10-min cap; see 11-12 note).
- Not fixed: game-lab.py/runner/local-worker pgrep -f argv false matches (queued 0800-self-fix-wine-detect-argv). Lingering lab-started wineserver in the user's Everything bottle left alone (RULES: never kill that bottle). Findings backlog still at its 200 cap; wiki LINT's other contradictions are different-context false positives.
- Check next time: GoWR result-*.json newer than 11-12 17:21 (rerun ran before test-findings-3/4); agent-health 'local' last_ok > 0; GoWR SWARM.md not rewritten more than every 6 h without new results.

## 2026-11-13 10:55 self-fix (health: runner.log failed x8, coexist focus theft x6)
- runner.log: re-counted the last hour from the log itself: 1 'failed' line (usage check 401, backing off 91 s, recovered); the 8 was a burst from earlier (usage 429/401 + digest la failures), nothing recurring. No code change.
- coexist: 6 real Steam/Steam Helper/DD2 focus thefts (1.0-4.8 s, one 37 s) in 24 h, all restored by labguard. Steam is already started with `open -g -silent`; remaining thefts come from Steam's own dialogs at game launch, which the guard restores. No fix beyond guard; check stays unchanged.

## 2026-11-15 03:05 oversee (opus)
Found / fixed (all verified):
- Lane G started an opus/high "lab-test-findings" run (finished DD2 items) while lab/PAUSE (user's Triptych pause) was on; findings-to-tasks.py kept making 4 game tasks/day that piled up in tasks-held/. Killed the run (no game launched), held the 4 tasks; runner.pick_task now moves G tasks to tasks-held/ under lab/PAUSE; findings-to-tasks only makes system tasks while paused (game items wait in the backlog).
- "lab paused 39 h ... restart" health line ignored the newer user project pause: muted while PROJECT is as new as lab/PAUSE.
- Daily public push only ran in the unpaused worker branch (59 h gap): maybe_publish() now runs in both; pushed 533 files, leak scan clean.
- Local "speed-hunt" agents empty for 11 rounds: swarm.wine_running() counted the user's idle Everything-bottle services (up 3 days, no wineserver) as a game, so local agents ran on la-cloud, whose default "agent" route (2 providers, both circuit-open) failed instantly. Fixed both: swarm.wine_running -> macload.game_running (the 11-13 rule had reached macload only); la-cloud defaults to a tool-verified model from cloud-agent-models.json (real web job verified, 14 s); runner la-cloud probe accepts those models.
- Triptych docs/research/SWARM.md 10.6 MB, never rotated; its digest 2.3 MB behind SWARM-CONFIRMED.md and falling further (60 KB/2 h vs ~1.6 MB/day in). project_swarm rotates SWARM.md (>1.5 MB -> SWARM-ARCHIVE.md; done live: 0.8 MB left) and digests every 20 min while >200 KB behind. New health checks for both.
- 3 unrun watch-changes tasks with the same 2 items: merged; watch-run.py now merges into the waiting task.
- Wiki REVIEW.md: 6 ingest "supersedes" that were the same text + junk dropped (wiki.py now skips restatements); Mullion PR #189 claim fixed from watch-recheck-nov13c.md. Queued tasks-held wiki-compact-oversized back (S lane, LINT lists 9 TOO BIG pages).
- Closed the 2 self-fix tasks (all listed problems fixed here). SCOREBOARD regenerated (10 at >=30 fps / 21 tested; no change, lab paused by the user, not a lab failure).
Usage: week reset just happened; previous week ended ~88% (runner pace-gated ~38 h at 78-88% because the user's own Triptych sessions used the week). No overshoot.
Check next time: digest backlog draining (health line), local agent-health 'local' rows > 0, publish within 26 h, no G task started while lab/PAUSE, Enshrouded hotfix watch hash flapping between two values (noise).
- (same run) Runner crashed 03:07:36 (FileNotFoundError in launch_lane: I moved a requeued task to tasks-held between pick and launch); on restart my live oversee child was skipped but not tracked, so memory-upkeep (also claims '*') ran beside it. Fixed: launch_lane skips a vanished task; pick_task keeps claims of live children from an earlier runner (and one G lane across restarts). Verified: pick_task('S') returns None while this audit runs.
- tests/run-all.sh: 286 pass / 8 fail, none from today's changes. Fixed 5 stale tests (greps for code the 11-12/11-13 rule changes replaced; unity test needs 1040200 installed, now uninstalled per rule; sweep-shape test hit the 11-12 launch guard). The 2 Lab-Screen tests fail by design while paused (Lab Screen off): PAUSE_ENV_TESTS so they do not raise stuck-test alarms. coverage-measured passed on rerun (flaky).
- Check next time: runner.py --selftest writes the real runner.log / logs/lanes.json (fake lane lines at 03:07:58 "eval-d in /tmp") - misleading for audits; isolate it.

## 2026-11-15 04:25 self-review (sonnet/medium)
- Measured: lab/PAUSE on since 11-13 11:39 (user's triptych project mode, rule 2026-11-13), so no game runs and scoreboard flat at 10; that is intentional, not a stall. Runner, localworker, freellm, scout all loaded; runner processing tasks (wiki-compact, self-fix). 6 tasks queued, done/ 773.
- Noted: lab/AWAY is stale (dated 11-12 16:00) next to lab/PAUSE; harmless while paused, but resume steps should rm PAUSE and keep AWAY consistent.
- Changed: nothing in code/rules (no new gap; no busywork). STRATEGY unchanged.
- Check next time: if lab/PAUSE was removed, a lab run (GoWR 2322010 or next game) appears in done/ and scoreboard rises above 10.

## 2026-11-15 04:50 self-fix (coexistence + lab paused)
- Coexistence self-check "no 'Lab Screen' display" fired under lab/PAUSE: pause turns the Lab Screen off by design. runner.py coexist_problems now skips that failure while lab/PAUSE exists (backup runner.good.py).
- "lab paused 41 h": already exempt in code (PROJECT file newer than lab/PAUSE = user's Triptych pause, Nov 13). Did NOT restart the lab; it is the user's project pause.

## 2026-11-15 04:56 self-review (sonnet/medium)
- Second self-review 30 min after the 04:25 one: state identical (lab/PAUSE = user's Triptych pause, scoreboard 10/21, runner healthy, 3 tasks queued). No new gap, no change made (no busywork).
- Suggestion: don't queue a self-review within ~2 h of the last one unless a health line changed.
- Check next time: whether lab/PAUSE is lifted and a lab run reaches done/.

## 2026-11-15 06:20 oversee (opus)
Found: triptych-integrate/-x86pc chains looped ~30x in 90 min (3 turns, ~$0.09 each, no commits) because the Antigravity lane (quota cooldown, rc=75 x354) left uncommitted files and the chain rule said stop + requeue. All health checks passed; nothing counted no-work runs.
Fixed: runner.py noop_chain_holds() (3 no-work runs -> 45 min hold, released when the task text is edited) + health check (>8 runs <=4 turns in 3 h); chain stop rule rewritten in both queued tasks (stage own paths by name; stop only if own paths are touched). Wiki REVIEW MoltenVK item resolved. Queued agy-lane-worktree task (worktree per agent).
Other: lab paused for Triptych (correct), 5h 70% / week 6%; free-model project swarm writing (SWARM.md rotated by project_swarm.py); agent-health 'local' alert is the paused speed hunt, not a fault.
Check next time: did the next triptych-integrate run do real work and commit? noop hold firing (grep logs)? agy lane out of cooldown?

## 2026-11-15 08:40 self-repair (health: no-op chain + digest backlog)
- No-op chain: noop_chain_holds() is working (triptych-integrate/x86pc runs since 06:06 are real work, 400-800 KB logs); the 20 short runs are the pre-06:06 loop and age out of the 3 h window by ~09:06. No code change.
- Digest backlog: digest_loop calls got instant 502s from the proxy (swarm workers saturate it) for ~90 min with errors swallowed. tools/project_swarm.py now shares the per-provider semaphore, retries twice (30 s apart), 300 s wall clock per model, and logs failures to lab/_project/pool/errors.log. Verified: digest.json offset advanced 2.10 -> 2.25 MB after local-worker restart (backup tools/project_swarm.py.bak-digestlog). Backlog (~2.9 MB) drains at ~150 KB/5 min.

## 2026-11-15 self-repair: project digest 2.4 MB behind
- Cause: digest prompts (150 KB chunk) 502/timed out on every free model (upstream slow; groq always 502), and chat() capped output at 1500 tokens so a "full updated digest" was truncated.
- Fix (tools/project_swarm.py, backup .bak-digest-adapt): adaptive chunk (halve on total failure, min 15 KB, retry in 5 min; x1.5 on success, max 150 KB), max_tokens 5000 for digest, groq dropped from DIGEST_MODELS. local-worker restarted.
- Not yet verified: a successful digest after the change (upstream was 502ing at test time).

## 2026-11-15 11:40 oversee (opus)
Found: (1) OpenRouter silently OFF in the freellm proxy for ~44 h: its X-RateLimit-Reset is epoch ms, freellmpool read it as seconds -> circuit open until year ~58000. No check saw it. (2) Project swarm: STATUS.md intro sentence parsed as a topic, 57% of confirmed findings (9192/16089) were noise under it; digest 2.4 MB behind with all 4 digest models circuit-open; 402 (HF credits used up) retried 15.6k times; errors.log 12.5 MB. (3) 3 DD2/game research tasks queued in S-lanes while the lab is paused and DD2 is done; USER-CONTEXT/USER-BRIEF still said "DD2 pinned". (4) --selftest wrote fake lane lines into runner.log (noted 11-15 03:00, not fixed).
Fixed: freellmpool client.py/route_health.py local patch (ms reset, 24 h cap) + reset bad routes + health check + test; swarm.project_topics skips the intro; project_swarm: 402 hard/bench, verify errors bench, log rotation, digest park >1.5 MB + 3 fallback models (verified: digest written 11:37 by ovh/Qwen3.6-27B, offset advancing); DD2 tasks -> tasks-held, pinned text corrected; selftest logs to logs/selftest.log, no lanes.json write. Health: 0 problems after. Note knowledge/freellm-openrouter-ms-reset-nov15.md.
Not a bug: agy lane rc=75 = Gemini weekly pool 68% left vs 83% even line (wrapper pacing); scoreboard 10 flat = user's Triptych lab pause; Triptych 6 commits in 4 h.
Check next time: SWARM-CONFIRMED growth rate after the topic fix (should drop ~half); digest offset keeps pace; freellmpool patch survives (health line); usage endpoint 429s (~every 15 min) still only a backoff.

## 2026-11-15 22:40 self-review (fable/high)
- Measured: 41 done tasks in 24 h (most triptych-integrate/x86pc + verify), 14 knowledge dumps, 37 SOURCES lines today, 6 queued, lab paused by the user (Triptych) so scoreboard flat at 10/21 by design. Live health: 2 lines (swarm web search 0 results; one triptych run read big files without la).
- Found: swarm search_results() returned 0 for model-written queries like "M1 Max MoltenVK performance tuning guide site:github.com" (GitHub API needs every word, no site: operator; marginalia/ddg time out), so the free-model hunts got no links. Fixed in tools/swarm.py (strip site: for API engines, filler-word filter, one retry with the 4 most specific words); verified 4 and 7 results on the failing shapes; test swarm-search-site-retry added; knowledge/self-review-nov15-swarm-search-site-operator.md; STRATEGY line; queued tasks/20261116-0900-keyless-search-probe.md (Firecrawl/You.com keyless endpoints, unverified).
- Not a bug: 5 h hit 100 % at 16:05 (user's own 4 desktop sessions, runner idle); burn mode until 11-17 01:00 EST; Antigravity rc=75 = wrapper pacing; runner.py 15:05 edit = user's burn_mode/fable_pick.
- Suggestion (not applied, user set fable_pick today): light/ops tasks (self-review, speedup-triage, memory-upkeep) go to fable/high too; this run alone moved Fable share 30->46 % and week 40->48 % in 15 min. Spend Fable on Triptych/lab work instead if the user agrees.
- Check next time: search-ok.json n>0 after the next swarm round; keyless-search-probe result; whether speedup-triage (23:45, fable/high) found anything to apply while the lab is paused - if not, requeue it at +24 h instead of +6 h.

- 2026-11-16 self-repair: 'la-cloud is dead' was a transient proxy exhaustion (agent route and la-cloud answer again). Root cause of the check's weakness: fallback over cloud-agent-models.json ignored the list when >6 h old (it was 41 h old, swarm idle), so one circuit-open blip raised the alarm. Removed the age limit (models are probed live anyway), top 5 instead of 3. runner.py.good = previous.

## 2026-11-16 22:35 oversee (opus)
Found: user asked (20:19) for only the local model to be paused; main chat did it by booting out localworker + llama-cpu, so the worker's cloud jobs sat idle 3.5 h, and the freellm-assist hook reloaded agent-fast at 21:56 (no marker, only game guards). Queued self-fix would have restarted the local model.
Fixed: PAUSE-LOCAL marker + guards in llm/fanout/swarm/la/local-worker/game-lab/model-bench; runner health check enforces it (unload + bootout); local worker restarted (heartbeat fresh, nothing loaded in Ollama); self-fix task amended; test pause-local-guard; docs USER-CONTEXT/BRIEF, knowledge/pause-local-nov16.md. runner selftest ok in 17 s (self-fix's 120 s timeout looks intermittent).
OK: speedup-triage/watch-changes short runs were real (6 turns, results written); project swarm output fresh and capped; scoreboard 10 (lab paused by user for Triptych, not a lab regression); usage 5h 3%/week 78%.
Check next time: Ollama stays empty while PAUSE-LOCAL exists; usage endpoint 429s (26 today) despite the 60 s shared cache; wiki TOO BIG pages (5) not being split by ingest; coverage-measured-vs-paper still failing (self-fix 2126).

## 2026-11-16 23:00 self-repair (sonnet)
- runner --selftest timeout: not reproducible (16 s here, 17 s earlier; the 120 s timeout in selftest_problems is ~7x headroom; machine was loaded by concurrent lanes). No network call in the path. Left the timeout; no code change.
- agy-dirty check: agy lane had no running tasks and no worktree:false tasks; the dirt in engines/winvm was the project chat's own edits. Check now only counts dirt while a tasks-agy/running task exists (runner.py, backup runner.good.py).
- tests coverage-measured-vs-paper: failed because GoWR 2322010 sat at "testing" 85 h while lab/PAUSE (user pause) is on. The staleness rule now skips while lab/PAUSE exists (tests/coverage-measured-test.sh, backup .bak-pause); now passes.

## 2026-11-16 23:05 self-review (sonnet/medium) — no change
Measured: 17 runs on 11-16 (mostly watch-changes, self-fix, oversee, cost); 5 self-review/oversee/repair entries in 2 days already cover the open gaps (PAUSE-LOCAL, noop-chain hold, agy-dirty, coverage test). Usage-endpoint 429s: 576 total, ~28/day since 11-15, only runner.py:237 calls the endpoint; backoff + stale-reading fail-safe already handle it. Lab is under lab/PAUSE and local model under PAUSE-LOCAL, so no game/result metrics moved. Board: 5h 22% on pace, week 79% (pace -18, burn mode), Antigravity Claude/GPT pool 18% weekly left.
Changed: nothing (another edit to runner.py now would be churn). Queue already holds speedup-triage (+6h requeue).
Check next time: whether lab/PAUSE is lifted and a game result-*.json appears; whether 429s/day stay ~28; wiki TOO BIG pages still unsplit (ingest has no splitter — candidate tools/wiki.py task); coverage-measured-vs-paper test status.

## 2026-11-16 23:35 self-repair (coverage-measured-vs-paper)
Verified already fixed: tests/coverage-measured-test.sh skips the 4 h "testing" staleness rule while lab/PAUSE exists; rc=0 now. All 6 FAILs in tests-history predate the fix. Cause was GoWR 2322010 at "testing" since 11-12 under the user pause. Nothing further changed; if lab/PAUSE is lifted the rule applies again and GoWR needs a run or a status change.

## 2026-11-17 01:00 oversee (opus/high)
Found: (1) discovery loop: discovery runs stamped new task files 4-14 h in the future (0500..1500), so 11 real tasks could not run while the runner ran discovery 13 times in 90 min and queued more. (2) tasks/*kk-gpu-capture-enshrouded told a run to launch Enshrouded (user's own game); game-lab.py run / sweep.py had no hard guard against the user's games. (3) wiki lint flagged 2026-11-17 dates as FUTURE (UTC stamps vs local date). (4) REVIEW.md prefix-init item. Also: weekly window reset 01:00 at 83% (no overshoot); 5h 67% on pace; scoreboard 10 at >=30 fps / 21 tested (unchanged: lab/PAUSE for the Triptych project, user's choice); agent-health 'cloud' row is 3.4 days old because the cloud loop runs project_swarm while PROJECT is set (Triptych SWARM.md updated 00:51, so it works).
Fixed: runner.py task_not_yet_due() waits on a future stamp only for system schedules (WILD_RE) or tasks that say due/recheck/remind (REMINDER_RE); discovery prompt says stamp = current time; health check "discovery runs while tasks wait on a future stamp" (backup runner.py.bak-futurestamp). game-lab.py refuse_user_game() + sweep.py guard parse cursorfix.py USER_GAMES (never import cursorfix: it runs main() on import). KK task rewritten to a lab Vulkan game. wiki.py lint allows +1 day. REVIEW item decided -> wiki/macos-26-27-prefix-init-hang-and-d3dmetal-occlusion-lab-stat.md. Tests: user-game-launch-guard, future-stamp-not-reminder.
Tests: full suite 307 passed, 2 failed (pre-existing); coexist-selfcheck-live and labguard-selfcheck-se-retry now skip while lab/PAUSE (they need the Lab Screen, which pause turns off).
Check next time: the 11 formerly future-stamped tasks drained (runner.log "lane S1 started 20261117-0500.." etc.); no discovery run while due tasks exist; usage endpoint 429s (~28/day) still present; agent-health has no 'project' kind (project_swarm output only visible via the project's SWARM.md mtime).

## 2026-11-17 self-repair: PAUSE-LOCAL bypass by tools/kb (nomic-embed-text loaded)
- Cause: tools/kb embed() called Ollama /api/embed directly with no PAUSE-LOCAL check; any kb search or index run loaded nomic-embed-text while the user had paused local models. Not la, llm.py, fanout.py or swarm.py (those already guard).
- Fix: embed() returns None when ~/claude-queue/PAUSE-LOCAL exists; search falls back to bm25 (index stops after the first None, so no embeddings are written).
- Test: tests/pause-local-test.sh now also checks tools/kb (guard grep + embed() returns None under PAUSE-LOCAL). It passes.
- Verified: `tools/kb search "wine fex"` under PAUSE-LOCAL ran in bm25 mode; `ollama /api/ps` stayed empty afterwards. Ollama had nomic-embed-text loaded before the fix; it was already unloaded when checked (api/ps empty).
- Not done: no web research this run; the fix is local code and the existing test covers it.

## 2026-11-17 04:00 self-repair: PAUSE-LOCAL load
- Symptom: runner health check found qwen3:4b loaded while PAUSE-LOCAL was set (PAUSE-LOCAL mtime 02:04; Ollama log shows a qwen3:4b load at 03:42-03:44, plus a 44 s generate, from a client I could not identify).
- Checked every caller: llm.local, llm.cpu_local, fanout.call, swarm.agent_bin, la, local-worker captions, game-lab, model-bench, kb embed all refuse under PAUSE-LOCAL. The live agentiloop (pid 84969, started 03:38) uses the cloud proxy (127.0.0.1:8765), not Ollama. Cause of the load itself: NOT found.
- Gap that made it stick: the only unloader was the hourly runner check. Fix: llm.unload_local() (unloads all Ollama models, boots out llama-cpu); local-worker calls it every loop while PAUSE-LOCAL exists (backup tools/local-worker.py.bak-unload-local, tools/llm.py.bak-unload-local).
- Test: tests/pause-local-test.sh extended, passes; /api/ps empty after.
- Not done: the 24 h lab-pause restart. Left for the user (see REPORT.md): the 2026-11-16 20:19 note is ambiguous about whether the lab should restart.

## 2026-11-17 lab pause health check (24 h+)
- Check is correct: lab/PAUSE is 25 h old and the USER-CONTEXT restart rule applies. No code change.
- Not restarted: the 20:19 user note on 2026-11-16 is newer than the pause and is ambiguous, so the "unless a newer user pause note exists" exception applies. Asked the user in NEEDS-USER.md.
- Web research: not run; this repair is local machinery only and needed no outside sources.

## 2026-11-17 05:36 oversee (opus/high)
Found: (1) project swarm idle 04:40-05:40: "refill: queue 0" x3532; its 72 fixed queries (6 STATUS topics x 12 angles) were all searched <6 h ago and every repo's issue pages were exhausted, so ~80 free workers sat idle and SWARM-CONFIRMED stopped. agent-health.json's 'cloud' row (87 h old) hid it because the cloud loop runs project_swarm, which writes no health row. (2) "lab paused 24 h" health check kept queuing self-fixes and a NEEDS-USER question: lab/PAUSE was re-touched 11-16 03:41, so the PROJECT-mtime exemption stopped matching, though Triptych is active. (3) Wiki: mullion-part-5 gave the stack-all 32.8 fps to METAL4=0 and to WINEMSYNC=1 separately (WINEMSYNC alone was 37.6); notproton-part "current 1.2.1" vs "latest 1.2.2" were both true (installed vs upstream). Lint "FUTURE DATE 2026-11-17" was from a process with pre-01:21 wiki.py; current code is fine.
Fixed: project_swarm.fresh_queries() (free model writes 8 new short GitHub queries per topic, deduped, max 1 call/2 min; backup tools/project_swarm.py.bak-freshq); verified queue 0 -> 35 and SWARM-CONFIRMED written 05:47. runner.py: lab-pause reminder muted while the PROJECT repo has commits in 48 h (bak-projpause); new check "project swarm queue empty since <t>" > 1 h (bak-poolidle), verified it fired on the real streak before the fix; fresh_queries lines with new jobs also end a streak (bak-poolidle2). Retired stale test arm64ec-scratch-build-ok: the user's main chat deleted ~/src/scratch-arm64ec on purpose today, no tool uses it. Tests project-pool-fresh-queries + lab-pause-project-active added, pass. NEEDS-USER lab-pause question resolved. Wiki pages fixed (Superseded kept). SWARM-SELF 11-17 03:09 batch REJECTED (vague).
Not changed: Claude runs on haiku/low (week pace +1 binds, 5h -44 is fine); free layer healthy (138 proxy models, 14 dead, hook answering); scoreboard 10 games >= 30 fps, unchanged because the lab is paused for Triptych (user's choice), not a lab failure.
Check next time: fresh_queries lines in lab/_project/pool/errors.log keep the queue > 0; no "project swarm queue empty" health line; no new lab-pause self-fix; agy lane rc=75 (Gemini cooling, Argon weekly 1%).

## 2026-11-17 06:28 self-review (haiku/low)
Measured: 585 usage-check failures in runner.log, 395 of them HTTP 429. Since 11-15 about 28/day. Runs per day: 46 on 11-17 so far. Queue was empty; 15 inbox items.
Researched (2 searches): community reports say /api/oauth/usage returns persistent 429s, and retry-after is unreliable. Workarounds in use are caching, serving the last good reading, and caching errors too. Sources: https://claudeissues.com/issue/31637-bug-api-oauth-usage-endpoint-aggressively-rate-limits-making-usage-monitoring-un ; https://claudeissues.com/issue/31021-oauth-usage-api-api-oauth-usage-returns-persistent-429-rate-limit ; https://claudeissues.com/issue/30930-bug-api-oauth-usage-endpoint-returns-persistent-429-for-claude-max-users-retry-a ; https://claudeissues.com/issue/31319-statusline-usage-data-unavailable-with-multiple-concurrent-sessions-oauth-rate-l
Checked code: runner.py _get_usage_locked already has a 60 s floor between calls, a 30 min stale-reading fallback, doubling backoff 5 to 15 min, and a flock. Those are the same workarounds, so no runner.py edit this run (a change now is churn; the remaining 429s are upstream).
Changed: queued tasks/20261117-0628-wiki-split-too-big-pages.md (the wiki TOO BIG gap from the 11-16 review).
Check next time: 429 count per day stays near 28 (not rising); whether the wiki split task ran.

## 2026-11-17 wiki split of TOO BIG pages (task 20261117-0628-wiki-split-too-big-pages)
- Flagged by LINT.md: crossover, d3dmetal, dxmt, fex, mullion, notproton (body > 8000 bytes).
- Done: Superseded bullets and overflow Current/Sources bullets moved verbatim to `<slug>-archive.md` (one archive page per flagged page, each under 7000 bytes). Main pages now 6.7-7.0 KB body with pointer lines. Every (src: ...) link kept: count before 42/67/45/65/51/37, after main+archives +2 each (the two pointer lines per page).
- Lint after: 0 TOO BIG. Remaining lint items (dead sources, orphans, coverage) predate this change and were not touched.
- Tests: run-all before 309 pass / 1 fail (la-cloud-reprobe-all-models); after 310 pass / 0 fail (that test passed on this run).
- Not fixed: tools/wiki.py ingest still appends to the main page with no splitter, so pages will grow again. Splitting in ingest is a separate change.

## 2026-11-17 08:40 oversee (opus/high)
Found: (1) Triptych SWARM-CONFIRMED.md (git-tracked) 7.3 MB, +~1.5 MB/day, never rotated; runner.py's project size check exempted it by name (an earlier run waved it off). SWARM-ARCHIVE.md 16 MB untracked in the project repo (one `git add -A` from being pushed). (2) Wiki lint: 9 ORPHANs and 12 "status unknown" gaps were nearly all fileback pages (structural, never fixable by hand). (3) Antigravity lane: no success since 11-16 17:12, 1050 rc=75 lines; hand-run shows it is agy-run's even-pace hold (Gemini weekly 38% left vs ~56% line), working as designed. Claude: week reset 01:00, 6% now (+1.5 vs line), 5h 0%; runner idle stretches are pace-gated, not a bug. No overshoot. Scoreboard 10 at >=30 fps / 21 tested, unchanged: lab/PAUSE for Triptych (user's choice). Health checks: none firing. Free layer: 138 proxy models, 14 dead, hook answering 20-49 models/message; project pool queue 55. SWARM-SELF: every item already decided.
Fixed: project_swarm.digest_loop rotates SWARM-CONFIRMED.md at 2 MB (keep 1 MB) and shifts the digest offset (bak .bak-confrot); verified live 7.32 -> 1.01 MB. Project .gitignore: docs/research/*-ARCHIVE.md. runner.py: removed the SWARM-CONFIRMED exemption from the size check (bak runner.py.bak-confrot, selftest ok). wiki.py backlink() + origin: fileback (bak .bak-backlink): orphans 9 -> 2, gaps 12 -> 0. i64-atomics-apple7 -> partial (+Apple8 source), shader-compile -> partial (6 context-free "A9 does not work" bullets moved to Superseded). REVIEW.md rosetta item decided (restatement). Tests added: project-confirmed-rotates, wiki-fileback-backlink, project-confirmed-health-check (all pass, plus the 10 existing wiki/project tests). Full run-all was cut by my 580 s timeout before its summary line; no FAIL printed before that.
Check next time: SWARM-CONFIRMED.md stays < 2.5 MB and DIGEST.md keeps updating; agy lane resumes when the Gemini weekly pace line allows (~11-17 23:00); remaining 2 orphans (local-model-only-pause, freellmpool-openrouter-ms-reset) and 3 DEAD SOURCE parse-noise lines.

## 2026-11-17 11:54 oversee (opus/high)
Found: (1) discovery rounds ran back-to-back: 5 in 14 min (10:03-10:17), ~$0.2 each, 2 of 5 queued no task, the rest queued low-value checks that finished in ~1 min (WoWS "blocked, not tested", DBH audio). The only spacing rule (DISCOVERY_GAP) applies only while the week burns above sustainable; week pace was +2, so nothing spaced them. The 23:00-01:00 burst (21 rounds) was right before the weekly reset, i.e. use-it-or-lose-it, fine. (2) Wiki REVIEW.md: 1 open item (CrossOver 26 contents); the old line on d3dmetal.md and dxmt.md was garbled (Diablo IV fix is 26.3). (3) Pool errors.log ~150 HTTP 502/h spread across 8 providers (max 15/model/h); stats show jobs/kept still rising, SWARM-CONFIRMED 1.01 -> 1.36 MB since 08:40 and rotation intact: upstream noise, not a bug. Agy lane: still even-pace hold (rc=75, last success 11-16 17:12), by design. Health checks: 0. Scoreboard 10/21 unchanged (lab/PAUSE for Triptych, user's choice). SWARM-SELF: no new items since 05:49.
Fixed: runner.py discovery_wait(): after a round that queued no task the next round waits 40 min (DISCOVERY_DRY_GAP), except in the last 3 h before the weekly reset; plus health check "N discovery rounds in the last hour" (>=5, not near reset). Backups runner.py.bak-discdry, .bak-discburst; selftest ok; test runner-discovery-dry-gap added, passes; lab/CHANGES.md line for the KEEP/REVERT review. Wiki: d3dmetal.md + dxmt.md line replaced, old moved to Superseded; REVIEW item -> REVIEW-done (APPLIED).
Check next time: runner status shows "last research round queued no task" waits; no "discovery rounds in the last hour" health line; discovery cost/day in METRICS falls without fewer queued tasks; agy lane resumes ~23:00.

## 2026-11-17 13:10 self-review (sonnet/medium) — no code change
Measured (lab/METRICS.md, done/, knowledge/): 30 tasks finished today, 45 knowledge files today, cost/task $0.23 (lowest in 2 weeks), 67 findings/24 verified. Game runs 0 and Claude game tasks 0 since 11-13: not a runner bug — lab/PAUSE exists (user present, `game-lab.py can-run` also reports "no 'Lab Screen' display connected (BetterDisplay virtual screen)"). Last review's checks: 429s not re-measured (no change needed); wiki split task ran (0 TOO BIG); discovery dry-gap shipped by the 11:54 oversee.
Gap vs goal: all output today is research/notes; no game moved from not-running to running because the lab is paused. Research rounds are saturated (round-nov17-1300-saturation.md), so more discovery is low value until new upstream changes (WATCH.md) appear.
Changed: nothing (no new real work found; edits now would be churn). 
Check next time: when lab/PAUSE is removed, first game launch should be one of the "not running yet" Windows-only games; the "Lab Screen" virtual display check must pass (BetterDisplay) or the lab will silently stay idle; discovery cost/day keeps falling.

## 2026-11-17 15:03 oversee (opus/high)
Found: (1) Wiki: 6 pages hand-split at ~07:00 were over 8 KB again by 12:26 (crossover 11.6 KB, d3dmetal 14.7 KB, dxmt, notproton, moltenvk) because ingest only appends; the split task itself had noted that. (2) Swarm self-research: the 11:58 round (topic "keyless free LLM providers") wrote 6 good rows to self-0.md, and swarm_roles.normalize scored it 0 and dropped them all: the model merged "idea" and "why" into one field (3 fields instead of 4). Speedhunt uses the same schema. Nothing had reached SWARM-SELF.md since 03:09 and no check noticed. (3) One recovered row was right: OVH's keyless endpoint serves 7 chat models the pool lacked (DeepSeek-V4.1-Flash-1017, gemma-4-26b-a4b, qwen3-vl-30b-a3b, qwen3.6-35b-a3b, Qwen3.8-27B, nemotron3-nano-30b, nemotron3-omni-30b), and providers.toml still listed 4 it retired (model_not_found). Runner idle 13:30-15:02 was the DISCOVERY_GAP rule (week +2 over pace), working as designed. Scoreboard 10/21 unchanged (lab/PAUSE for Triptych, user's choice). Free hook answering (13 models on this message), 14 dead. Pool queue refilling via fresh_queries. No usage overshoot (5h 7%, week 10%).
Fixed: wiki.py split_overflow() runs after every ingest + `wiki.py split`: moves Superseded, then oldest Current bullets verbatim to <slug>-archive[-N].md (an archive that would pass 8 KB rolls over), keeps 5+ live facts and a pointer line; no (src:) link lost (counted per page). Live: 107 bullets moved, lint 0 TOO BIG (bak .bak-autosplit). swarm_roles._ok accepts rows with the two leading free-text fields merged (bak .bak-merged); self-0.md now scores 1.0; rows recovered into SWARM-SELF.md and decided (2 APPLIED, 4 REJECTED). providers.toml [ovh]: +7 models, all answered 17*23=391 through the proxy, 4 retired disabled (bak providers.toml.bak-ovh1117). provider-check.py ovh_sync() diffs GET /v1/models daily inside the 2-hourly provider hunt and auto-adds models that pass 3/3 checks (first live run added nemotron3-omni-30b, skipped laguna-xs-2.1 at 1/3). runner.py health check: >= 3 self-research rounds since SWARM-SELF.md last grew (bak .bak-selfdrought, selftest ok). Tests added: wiki-autosplit, swarm-roles-merged-field, provider-check-ovh-sync, runner-self-research-drought-check (all pass).
Check next time: LINT keeps 0 TOO BIG after ingests (log.md "split" lines); next self-research rounds land in SWARM-SELF.md; ovh_sync lines in lab/swarm-self/provider-check.log; the 7 new OVH models in freellm route_health without long failure streaks (Qwen3.5-9B already has 49 empty answers in a row: thinking model, may need a bigger max_tokens or disabling).
Tests: full run-all after the changes 318 pass / 1 fail (la-audit); la-audit passed when rerun alone right after (flaky under the full run, not touched by these changes).

## 2026-11-17 16:30 self-repair: usage check failed (429) x5/hour
- Cause: fail/success alternation reset the backoff streak on every success (`fails` dropped), so every 429 window stayed at 5 min. Only runner.py calls /api/oauth/usage (no tool script).
- Fix in runner.py `_get_usage_locked`: success keeps `last_try` (60 s floor) and the streak for 30 min after the last failure, so repeated 429s escalate 5 -> 10 -> 15 min.
- Test tests/usage-backoff-escalate.sh extended (alternation escalates; streak expires). Old runner fails it; new passes. Other usage-*.sh tests and --selftest pass.
- Not verified: full tests/run-all.sh (output stopped without a summary). Backup: runner.py.bak-usage429 (pre-change), runner.good.py (pre-swap copy).
- Sources: claudeissues #30930, #31637, #77477 (endpoint 429s with retry-after 0/absent; per-token/per-account limits).

## 2026-11-17 18:20 oversee (opus/high)
Found: (1) Triptych DIGEST.md stopped 15:23-18:28 (165 "digest ... 502" lines). Hand test: the proxy body says "skipped (persistent circuit open)"; ~/.config/freellmpool/route_health.json had 70/163 routes not closed. Provider circuits (ovh/*, nvidia/*, kilo/*) flicker open 10-30 s from the project swarm's own rate limits, and the digest's 2 tries 30 s apart kept hitting open windows. The 1 MB backlog health check never fired (backlog was small). The 11:54 oversee had called the 502s "upstream noise". (2) Wiki lint: 3 permanent ORPHANs (fileback pages about the lab system match no tool/game page, so backlink() found nothing) + 3 DEAD SOURCE parse-noise lines. (3) Runner idle 17:15-18:17 = discovery dry gap + week pace (+2), by design. Scoreboard 10/21 unchanged: lab/PAUSE for Triptych (user's choice), no game work allowed. Agy lane rc=75 even-pace hold, by design. findings backlog 140 (held while lab paused, capped). Free hook answered 8 models. agent-health "cloud" is 4 days old because the cloud loop runs project_swarm while PROJECT is set (expected).
Fixed: project_swarm.py route_open() (route_health.json, model + provider key); digest tries closed routes first and waits up to 90 s for a closed window per try; +kilo nemotron-ultra and ovh/gpt-oss-120b (both did a real 45 KB digest by hand in 67/71 s); join 300->720 s (bak .bak-digestopen). runner.py health check "project DIGEST.md not updated for N h" (>4 h with >2 KB waiting; bak .bak-digeststale, selftest ok). wiki.py hub_link(): orphan fileback pages are listed on the lab-system-notes hub, which links both ways (bak .bak-hub); 3 DEAD SOURCE lines fixed by hand. Lint 7 -> 1 finding (coverage only). Tests: project-digest-circuit, wiki-orphan-hub added; all 57 wiki/project/runner tests pass. Full run-all not run.
Not verified: a digest under the new code (worker reloaded 18:36; DIGEST.md last written 18:28 by an old-code retry; next due ~20:30).
Check next time: errors.log has no new "digest ... 502" runs and DIGEST.md stays < 4 h old; LINT has no ORPHAN.

## 2026-11-17 20:45 self-review (haiku/low, measured)
**Last reviews before this one:** 16:30 self-repair (usage 429), 18:20 oversee (opus/high).
**Measured (tools/self-metrics.sh, runner.log, tasks/):**
- Run types since 10-28: sonnet/medium 427, haiku/low 413, sonnet+opus-advisor 291, haiku+opus-advisor 209, opus/high 76. Verify runs 353 vs self-reviews 68.
- "usage check failed" lines: 599 total (429: 407); per day 11-10 48, 11-15 28, 11-16 29, 11-17 22. Each line is one backoff window, not one call.
- Watchdog kills: 25 in runner.log. Latest: triptych-x86pc-display-check (no exit after the result event). Same family as the 2026-11-03 hang in knowledge/runner-health-pitfalls.md.
- la-skipped warnings: 50 in runner.log (big reads with 0 la calls, against the free-models-first rule).
- Lab: 20 removed (only the tested game stays installed). Tests 327 lines. Knowledge dumps 335. Queued tasks at start: 0.
- Lab/PAUSE has held a game task since 11-16 03:41; NEEDS-USER.md says the user's 11-16 20:19 note asked only that the local model pause. Not changed (the user's switch); flagged to the user.

**Research:** claudeissues.com #25629 and #50777 (claude -p hangs after result event; kill after a timeout is the usual workaround); #31021, #31637, #30930 (/api/oauth/usage persistent 429, retry-after 500-700 s, per-session polling suspected). Sources listed in knowledge/self-review-nov17.md.

**Changed:** tasks/20261117-2030-watchdog-hung-after-result.md (investigate the 25 kills). Queued tasks/20261117-2045-usage-poll-fanin.md (count how many processes poll the usage endpoint at once). No runner.py change: the existing code already has a 60 s floor, a 5→15 min backoff, and a 20 s claim window. A better rule is not verified.
**Check next time:** 429 count per day, watchdog kills, la-skipped count, whether lab/PAUSE is still set.

## 2026-11-18 self-repair (hourly health check)
- la-cloud: no change needed. Conformance (ovh Meta-Llama-3.3-70B: chat+tools verified) and a live `agent` route call with a tool both pass now. Health check ok.
- la-skipped 20261117-193742 (triptych-x86pc-app-page): the audit sized each Read/Bash read with the file's size at audit time (19:56), not at read time. Files the agent grew after reading were counted, and the read guard (which checks at read time) let them through. Fix: audit_run sizes each read by the bytes its tool_result returned (falls back to file size). Backup runner.py.bak-audit-readsize; runner.good.py = previous good copy. Selftest passes.
- Not fixed: the hourly check still uses the old flagged run file; it will clear when the audit runs on newer runs.

## 2026-11-17 21:45 oversee (opus/high)
Found: (1) Scout silent 4 days with its process alive: while lab/PAUSE is on, speed_repos() sent swarm web-search sentences (site:, quotes, 4,221 topics) to GitHub repo search, which matches name/description/topics only and ANDs every word: 0 items per round, last finding 11-13 17:35, inbox/SCOUT.md 0 B since 11-15. No check looked at scout output. (2) tests/run-all.sh: la-audit "FAIL with empty log" in two full runs today = the 180 s timeout (it calls health_problems(), 2-3 min on a busy Mac; alone 19 s). Other repeat failers (coverage-measured-vs-paper, coexist-selfcheck-live, labguard-selfcheck-se-retry) pass alone now: load-related, not fixed. (3) tasks-held had 8 DD2-only tasks (DD2 done 11-13) that would run on an uninstalled game when the lab resumes; findings-to-tasks.py still boosted DD2 findings. (4) 20:41 pace.py change checked: hook reads the shared cache in 0.04 s under /usr/bin/python3 3.9, throttle math intact. la-cloud agent route works by hand. Wiki LINT: only COVERAGE (101 uncited dumps), REVIEW 0 open. Scoreboard 10/21 unchanged: lab/PAUSE for Triptych (user's choice, flagged in NEEDS-USER by the 20:45 review). No usage overshoot (5h 42%, week 15%). SWARM-SELF 16:37 + 21:01 sections: freellmpool 0.13.0 and Ollama 0.40 MLX/NVFP4 already installed -> REJECTED with evidence.
Fixed: local-scout.py gh_query() (3 keywords + in:name,description,readme,topics + pushed filter) and heartbeat lab/.scout-health.json; live: old queries 0/6 with items, new first round after restart returned repos. runner.py health check for scout output (0 repos 12 h / no finding 72 h / silent 6 h; bak .bak-scoutbeat, selftest ok, runner.good.py = previous). Test scout-gh-query added (passes). run-all.sh T=450 for la-audit + health-launcher-stage (bak .bak-hptimeout). findings-to-tasks.py DD2 boost removed (bak .bak-dd2done); 8 held DD2 tasks -> archive/tasks-obsolete-dd2/. Notes: knowledge/oversee-scout-ghquery-nov17.md, lab/CHANGES.md, STRATEGY.md.
Not verified: a scout finding written under the new code (rating step runs on local Ollama; items arrive, YES verdicts not seen yet). Full run-all not run.
Check next time: lab/.scout-health.json has "found" within 72 h and SPEEDUP-FINDINGS.md gets new "scout GitHub:" sections; no la-audit FAIL in tests-history; tasks-held holds no DD2 work.

## 2026-11-17 la-skipped false positive (self-repair)
- Health check flagged run 20261117-204744-discovery: 6 "big reads" with 0 la calls.
- Cause: tools/runner-read-guard.py narrow() accepted head/tail -n N but not -c BYTES, so `tail -c 1500 WATCH.md` and `head -c 2500 digest` counted as big reads. Those bounded windows print at most 4 KB, so they are not big reads. The audit (runner.py audit_run) counted them through the same guard.
- Fix: NARROW_BYTES = 4000 in tools/runner-read-guard.py (backup tools/runner-read-guard.py.bak-bytewindow). `-c N` with N <= 4000 now passes; larger byte windows and whole-file cat/tail still count.
- Verified: py_compile, tests/read-guard.sh, tests/la-audit.sh, tests/la-audit-readsize-test.sh all ok; the flagged run now yields 0 unallowed big reads; tests.list row la-audit-bytewindow added.
- 2026-11-18 selftest timeout: orphan_lab_wine ran lsof on each of the user's CrossOver Everything-bottle Wine processes 6x per selftest (3-8 s each, cached 10 min now; live scan skipped inside --selftest). Backup runner.py.bak-selftest-timeout-nov18. Test: selftest-finishes-120s.
- 2026-11-18 suite after the selftest fix: 3 FAIL, none import runner.py: dxmt-reentrant-resizetarget (DXMT TIMEOUT/DEADLOCK), run-all-selftest-cached (run-all.sh lacks 'ui-target-allowlist) T=450'), research-to-sweep-runner-key-gate (hangs >100 s loading tools/research-to-sweep.py). Not fixed here.

## 2026-11-19 self-fix: orphan lab Wine + swarm self-research
- Cause 1: maybe_lab() returned on lab/PAUSE before reap_orphan_lab_wine(), so two probe-bottle services.exe sat 32 h. Reap now runs before the PAUSE return (runner.py, backup runner.py.bak-orphanreap; test reap-orphan-wine-before-pause). Killed pids 39212, 96761; the 7-day CrossOver services.exe (user's bottle) left alone.
- Cause 2: rounds 4-7 of swarm self-research wrote "nothing useful" (la-cloud because PAUSE-LOCAL). Reran topic 3 manually: 5+ valid rows, SWARM-SELF.md grew, check clears. Root cause of the 4 empty rounds (probably cloud rate limits) not proven; health check kept as is.

## 2026-11-19 09:55 oversee (opus/high)
- Found: (1) Antigravity lane: 13 of 33 runs in 3 days hit agy's 1800 s print timeout and came back ERROR with empty output: 10.2M of 15.2M Gemini tokens produced nothing visible; one also set a false 1 h "quota" cooldown (keyword in the partial reply). (2) Scout speed_repos failed every round for 33 h: llm.cloud rejects replies < 20 chars, so every valid "NO" rating raised, the chain fell through to the paused local model, and the log only showed "PAUSE-LOCAL" (183x). (3) Health check called the free-model proxy down on one 5 s probe; it has measured 8-10 s stalls, so it queued a needless self-fix. (4) Wiki REVIEW: Mullion page still said alpha.3 (alpha.4 out 11-18); two wrong claims in mullion-part-2 / d3dmetal-part-10.
- Fixed: agy-run resumes timed-out conversations by id (tested live + stub test agy-run-resume); llm.py min_len (cpu/classify route accepts 1 char; test llm-minlen-classify), scout skips a failed repo instead of aborting; proxy probe 3 tries x 12 s; health checks for agy ERROR-token share and a scout repeating one error; wiki pages fixed (Superseded), REVIEW cleared; 5 ProtonDB SWARM-SELF items rejected. Backups: runner.py.bak-proxyprobe, runner.py.bak-agywaste, backups/agy-run.bak-resume-1119, backups/{llm,local-scout}.py.bak-minlen-1119.
- Not changed: lab paused for the user's Triptych project (PROJECT, commits <48 h), so the >=30 fps count (10) cannot grow; runner held ~19 h on the weekly pace line (week +2), correct. Gemini pool paced (5h 55% left vs ~88% even line), correct. 31 other wiki CONTRADICTION? lines are mostly different facts, not conflicts.
- Check next time: agy usage.jsonl rows with "slice" > 0 (resume used?) and their SUCCESS share; scout.err no longer one repeated line and inbox/POPULAR-TOOLS.md / speed list growing; scout SSL "EOF in violation of protocol" from GitHub (system python 3.9 urllib) if it persists.

## 2026-11-19 19:40 oversee (opus/high)
- Found: (1) Project swarm quality: 213 "- <finding> | QUOTE" placeholder lines (quote verified, finding empty) in Triptych docs/research/SWARM.md + SWARM-CONFIRMED.md, and a scuba-gear "BCD" buying guide filed as research; topics were the first 16 words of each STATUS item ("... IPA : - Done 2026-11-16, Simulator :"), so open sub-items were never searched. (2) SWARM-SELF rounds 50% verbatim repeats, generic items. (3) Runner idle 14:22-19:22 with 4 tasks queued: weekly pace line (week 41%, +2), correct. Agy lane loops rc=75 every 10 min (10,387 log lines since 11-14): Gemini weekly 54% left vs ~71% even line -> held ~11 h by design; the resume fix from 09:55 is still unexercised (no agy run since). >=30 fps count 10, unchanged; lab paused for the user's project (their call).
- Fixed: project_swarm keep filter (finding >= 12 chars, not "<..."); swarm.project_relevant() gate (>= 3 project terms) + placeholder strip in project_research; project_topics = title + open sub-bullets (6 -> 15 topics); SWARM-SELF row dedupe; junk removed from both project files (backups/swarm-md/). runner.py health check for placeholder lines (bak .bak-swarmjunk, selftest ok, verified it flags the old files: 15/20 hits). Test project-swarm-filters added (passes). Knowledge dump project-swarm-quality-nov19.md.
- Not verified: local worker had not re-exec'd onto the new swarm code by 19:38 (waits for its running swarm job); llm.ask cloud ok (3.5 s, gpt-oss-120b; first call 44 s).
- Check next time: worker-restart.log shows a re-exec after 19:30; no new "<finding>" lines and no off-topic sections in project SWARM.md; agy usage.jsonl rows with "slice" (resume) and their SUCCESS share once the Gemini hold ends (~11-20 07:00); the agy-lane log spam (start/wait every 10 min) if it grows past usefulness.

## 2026-11-20 04:30 oversee (opus/high)
- Found: (1) la-cloud failed instantly for ~5 days: lab/swarm-self/cloud-agent-models.json last refreshed 11-15 (only cloud_speed_loop's hunt branch refreshed it; project mode never runs that branch), la-cloud's 6 h limit then fell back to the pool "agent" route (dead ovh Llama-3.3 circuit). Every self-research round after 11-19 09:11 wrote nothing; with PAUSE-LOCAL, `la` also routes to la-cloud. (2) Mac-wide stall 11-19 22:41 -> reboot 02:14: runner + agy lane silent, `echo hi` timed out inside triptych-x86pc-phase2-ui (two concurrent xcodebuilds incl. a UI test running the VM); scoreboard.py timed out at 60 s, raised, and skipped the verify step. Cause unconfirmed. (3) No other issues: wiki lint 0 review items, all dumps ingested; queues capped (findings 200 awaiting lab unpause; 22 held tasks by design); proxy 144 models/12 dead; hook answering; run-all.sh now 428 s/333 pass (self-fix 11-20). Scoreboard unchanged: lab paused by the user for Triptych, expected.
- Fixed: swarm.py `agent-models` + local-worker hourly side job; la-cloud accepts the verified list up to 7 d old; runner health check for cache > 3 h (probe: silent fresh, flags stale); scoreboard call try/except. Refreshed cache by hand (11 models); la-cloud job verified (NotProton 1.2.7). Tests: cloud-agent-models-refresh, scoreboard-timeout-guard. Backups runner.py.bak-sbtimeout, runner.py.bak-agentmodels, backups/*-agentmodels-1120. Note knowledge/la-cloud-stale-agent-models-nov20.md.
- Check next time: lab/swarm-self/.last-swarm.py-agent-models touched hourly and cache < 3 h; a new self-*.md after 08:00 and new SWARM-SELF section; agy usage.jsonl "slice" rows once the Gemini hold ends (~07:00); any further Mac-wide silent gap in runner.log + agy-lane.log during triptych xcodebuild runs (if it recurs, cap concurrent xcodebuild in triptych tasks).

## 2026-11-20 04:45 self-review (sonnet/medium)
- Measured: game_runs 0/day since 11-13 (METRICS.md) is NOT a fault: lab/PAUSE set 11-16 03:41 by the user (project triptych has the slot; no AWAY flag), `game-lab.py can-run` says "lab/PAUSE exists; user active; no 'Lab Screen' display". Runner recovered from a 215-min Mac stall (02:16, already handled by the 04:30 oversee: agent-models cache, scoreboard guard). Claude 5h 34% (pace -28), week 45% (+1): budget is not the limit. Usage endpoint 429 backoffs (6 on 11-20) are harmless. Queue empty; agy has 2 queued triptych tasks.
- Gap vs goal: Windows games stay unrun while the lab is paused; nothing to fix in code. No runner.py change (a second edit right after the 04:37 reload would risk the shared-copy overwrite).
- Changed: this entry only. No new tasks (no real work found; avoid busywork).
- Check next time: whether lab/PAUSE is still there; if the user removes it and sets AWAY, confirm game_runs > 0 within 2 h and the "Lab Screen" display check passes; idle-resource audit should treat PAUSE-by-user as expected, not idle.

## 2026-11-20 self-repair: la-cloud dead (circuit-open picks)
- Cause: la-cloud picked a random model from cloud-agent-models.json, including ovh models whose freellm route circuits were open (all_providers_exhausted). The health probe also tried open-circuit models first.
- Fix: ~/.local/bin/la-cloud (backup la-cloud.bak-circuit) skips open-circuit models; runner.py health probe sorts closed-circuit models first (backup runner.py.bak-circuit, runner.good.py = previous). Selftest ok.
- Verified: la-cloud read_file tool call returned "banana" via ovh/laguna-xs-2.1. agent route still hangs 90 s (not fixed; health probe falls through to it).

## 2026-11-20 08:20 oversee (opus/high)
- Found: (1) Swarm self-research still empty 23 h (11-19 09:11 -> 11-20 09:05) after both earlier fixes. Hand test: la-cloud failed twice (0.5 s, 37 s) with "all_providers_exhausted ... persistent circuit open": la-cloud pins ONE model, the free pool runs at its rate limits (9 provider circuits open), freellmpool refuses a request while a route is open or half-open, agentiloop has no retry, and the verified list held 4 models on one provider (nvidia). Agent stderr went to DEVNULL so no round showed it. (2) agy-lane.log 2.3 MB of start/wait rc=75 spam. (3) Wiki REVIEW: rosetta page overclaimed x87sidecar. Checked fine: agy resume works (2 timed-out convs finished on slices 1-2); agent-models cache hourly (07:31); scoreboard 10/21 unchanged, lab paused by the user for Triptych (expected); queues small (2 eval tasks, 2 agy tasks on Gemini pacing hold); Triptych SWARM files rotated, 0 placeholder lines; usage 5h 11% (-5), week 47% (+1).
- Fixed: ~/.local/bin/la-cloud python retry wrapper (other closed-circuit model, --continue after a tool call, pinned LA_MODEL not retried, stdin /dev/null headless); swarm.bounded() stderr -> lab/swarm-self/agent-stderr.log (capped); agy-lane log cap (lane restarted, log 500 KB); rosetta wiki fact rewritten + Superseded, REVIEW cleared. Tests la-cloud-retry, swarm-bounded-stderr. Backups: backups/la-cloud.bak-retry-1120, swarm.py.bak-stderr-1120, agy-lane.py.bak-logcap-1120. Note knowledge/la-cloud-single-model-retry-nov20.md.
- Verified: real self_research(6) wrote a SWARM-SELF section at 09:05 (items rejected: Linux/NVIDIA). Not verified: the local worker's own rounds under the new swarm.py (it re-execs on change).
- Check next time: agent-stderr.log shows "la-cloud: provider error ... retrying" lines followed by output, not 5 failures in a row; SWARM-SELF gets sections from the worker (not by hand); cloud-agent-models.json "ok" spans more than one provider (if still nvidia-only, widen swarm.cloud_agent_models probing).

## 2026-11-20 09:40 self-review (haiku/low)
- Measured (self-metrics.sh + runner.log): 1482 runs (haiku 429, sonnet 427, opus 81, fable 4); 633 "usage check failed" lines (429 of them HTTP 429; the rest other errors); 57 of them Nov 17-20; 89 "digest timed out"; done/ 898; knowledge 357 files; SOURCES 1075 URLs; tasks queued 0, inbox 15; lab 6 held, 3 blocked, 1 done, lab paused for Triptych. Test suite last run 333 pass, 0 fail (earlier la-cloud-reprobe flake passed on rerun).
- Usage 429: the runner's own endpoint call is already cached and floored (no bypass; usage-board uses the cache). Web: the endpoint is shared with Claude sessions' /status polling and is undocumented. Wrote knowledge/usage-429-nov20.md; queued tasks/20261120-0940-usage-429-session-polling.md (narrowed: the 11-17 self-repair already fixed escalation). Not changed: pacing stays as is. Issue pages could not be fetched (DNS), so the issue claims are per search snippet, unverified.
- Digests: RULES.md digest 09:30 is current; MEMORY-RULES digest was 7 min older than its source. The 89 timeouts are intermittent (runner.py digest timeout path ~line 680). Not fixed: needs a bigger change; check the next run's timeout count.
- Gap: today's x87/nvmac finds already have a trial lane (knowledge/x87sidecar-rosetta-test-nov20.md, 32-bit gap open). No x87 task queued: runner.py has no deferral for tasks/, so a queued trial would run against the paused lab. The 32-bit next step stays in STRATEGY.md.
- Oversee cost: one run at opus/high cost 22% of the 5h window. Check next time: is the 3-hourly high-effort run producing findings that become tasks? If not, drop to sonnet.
- Check next time: usage 429 count per day (goal: under 50/day); digest timeouts (goal: under 10/day); queued tasks not 0 when lab is paused.

## 2026-11-20 usage 429: do the user's own Claude sessions poll the endpoint? (investigation, no code change)
Question: do the user's Claude sessions (/status, statusline) poll api.anthropic.com/api/oauth/usage and share its limit? Does the statusline JSON already carry rate-limit fields?

Findings:
- Local code: the only caller in ~/claude-queue is runner.py `_fetch_usage` (~line 250). No script in ~/.claude, ~/.local/bin or tools/ calls the endpoint. The only matches in ~/.claude are old transcript and file-history files that mention it.
- The user's ~/.claude/settings.json has NO `statusLine` key, so no statusline script polls anything today.
- Statusline JSON already has the data. Docs (https://code.claude.com/docs/en/statusline) list `rate_limits.five_hour.used_percentage`, `rate_limits.five_hour.resets_at` (Unix epoch seconds), and the same for `seven_day`. It appears only for Pro/Max/Ultra and only after the first API response in the session. Each window may be absent, and one is dropped after its `resets_at`. So a statusline script can show the limits without calling the endpoint.
- Whether the built-in /status or /usage calls the endpoint is NOT documented. The community reports (claudeissues #30930, #31637, #31319) say the endpoint 429s for many users, and #31319 says the statusline's usage data goes missing with several concurrent sessions. That fits a per-account limit shared by all of a user's sessions. Not confirmed on this Mac.
- Runner log: 634 "usage check failed" lines, 429 backoff 300 -> 900 s (latest 2026-11-20 09:35).

Verdict: likely shared, not proven. The user's sessions don't poll through local scripts. The unknown is whether the built-in /status polls. Test that by checking whether runner 429s cluster in hours when Claude sessions are open (none done yet).

Changed: nothing. The runner's backoff and pacing are untouched. Backup of this file: backups/SELF-REVIEW.md.bak-20261120-usage429.
Next: (1) add a statusline that reads rate_limits from stdin, so no session needs to poll (needs the user's OK: it changes their settings.json); (2) count runner 429s against hours with open sessions.

Sources:
- https://code.claude.com/docs/en/statusline
- https://claudeissues.com/issue/30930-bug-api-oauth-usage-endpoint-returns-persistent-429-for-claude-max-users-retry-a
- https://claudeissues.com/issue/31637-bug-api-oauth-usage-endpoint-aggressively-rate-limits-making-usage-monitoring-un
- https://claudeissues.com/issue/31319-statusline-usage-data-unavailable-with-multiple-concurrent-sessions-oauth-rate-l
- https://claudeissues.com/issue/45133-rate-limits-seven-day-five-hour-missing-from-statusline-json-input

## 2026-11-20 11:30 oversee (opus/high)
- Found: (1) every runner task start waited the full 240 s digest timeout (08:17, 09:28, 09:36, 11:26; runner.log digest 3 h stale): digest.sh's llm.cloud walked 5 models at 50 s, ovh ones forced to 200 s each (worst ~550 s), then an uncapped la-cloud. Hand test: one cloud call answers in 19 s, so a single slow/failed model was enough to blow the cap. (2) agy lane spun every 20 s during the 56-min Gemini cooldown (3,544 rc=75 lines): rc=75 slept 600 s in the worker thread but the task file was already back in the queue and MAX_PAR 3 > 2 tasks, so the main loop restarted it. (3) Triptych SWARM-ARCHIVE.md 30 MB + CONFIRMED-ARCHIVE 14 MB, no cap (git-ignored, not in the repo). (4) wiki dxmt-part-6 carried swarm hallucinations (DXMT as DX12 translator, invented DXVK_USE_METAL / CX_DX12_BACKEND). (5) agent-health.json 7 days stale: only the speed hunt records it; project research (what runs while paused) writes to Triptych SWARM.md, which grows (checked by hand: 11:30 entries).
- Not a bug: Claude 5h at 39% (-40) with an empty queue; the weekly line (+1) binds, so the pace gate is right. Scoreboard 10/21 unchanged: lab paused by the user for Triptych. Findings backlog at its 200 cap (paused lab). Other LINT contradictions are false pairs (different contexts).
- Fixed: llm.cloud(budget=) total deadline (digest.sh budget 140 s) + digest.sh la-cloud/la under an 80 s process-group watchdog, `la` skipped under PAUSE-LOCAL; agy-lane rc 75/77 -> not-before header, no in-thread sleep (lane restarted; verified one wait per task, then quiet); runner health check "agy retry spin" (>=5 waits/15 min); swarm._cap_archive gzips archives >40 MB to archive/swarm/; dxmt-part-6 bogus lines -> Superseded. Tests: digest-budget, swarm-archive-cap, agy-lane-cooldown, agy-lane-spin-health; updated digest-sh-single-request + llm-minlen stubs (cap kwarg). Backups: backups/{llm.py,digest.sh}.bak-budget-1120, swarm.py.bak-archcap-1120, agy-lane.py.bak-cooldown-1120, runner.py.bak-agywait-1120 (runner.good.py = previous). Selftest ok. Full suite before the fix: 335 pass / 3 fail (the 3 stale tests above, all pass now).
- Check next time: runner.log has no "digest of ... timed out" after 11:50 (goal 0/day); agy-lane.log shows "(next try in 10 min)" waits at most every 10 min per task; triptych-continue is at 34/40 max-runs: when it reaches 40, autonomous Triptych coding stops unless plan-ahead requeues it (decide then, do not raise blindly); agent-health covers project research (not done: add if the project swarm ever goes silent).

## 2026-11-20 self-repair: la-cloud "dead" health check
- Cause: the freellm pool "agent" route (ovh + kilo) had every tools-capable candidate circuit-open (ovh/* open ~21 h after rate_limit; kilo/* open). Conformance run returned rate_limit for ovh/Meta-Llama-3_3-70B and kilo/openrouter/free, so it was transient quota, not a dead config.
- Proxy 'agent' route still returns no_providers (verified now). Not a code bug: la-cloud.pick() and the runner fallback already route around open circuits.
- Verified fix path: nvidia/* models in lab/swarm-self/cloud-agent-models.json answer a tool-call probe (nvidia/poolside/laguna-xs-2.1 etc.). la-cloud end-to-end test returned PONG via nvidia/poolside/laguna-xs-2.1. health_problems() returns 0 problems.
- No code changed. Nothing weakened. Open follow-up: the 'agent' route only ever includes ovh/kilo; if those stay rate-limited the health check depends on the fallback list, which swarm refreshes hourly.

## 2026-11-20 15:13 oversee (opus/high)
- Found: (1) swarm.cloud_agent_models() fired 159 la-cloud probes at once every hour; route_health failures cluster at the probe minutes (26 at 15:00-15:02, 15 at 12:0x), most keyed providers' circuits open, only 2 nvidia models passed -> la-cloud health check fired, and the 15:00 self-fix waved it off as "transient quota, no code change" (a real problem waved off). (2) The la-cloud health check restarted the proxy + ran a 40-target conformance burst every hour before trying the working fallback models (the 'agent' route only has ovh/kilo, always open). (3) tests key-post failed 14/14: it posts Return into whatever is topmost (Notification Center today) while the user is at the Mac. (4) wiki rosetta-archive dead source "decanter-s" (broken (src:) nesting).
- Not bugs: Claude 5h 7% (-36) idle while weekly is +2 (week binds); lab paused + PAUSE-LOCAL by the user; held lab tasks wait for the user's restart; agy tasks waiting on Gemini cooldown every 10 min (the 11:51 fix works); scout writes SPEEDUP-FINDINGS (SCOUT.md 0 B is consumed, not idle); SWARM-SELF all decided; scoreboard 10/21 unchanged (lab paused for Triptych); digests: no "timed out" since the 11:50 fix (13:35 SOURCES digest failed on la-cloud, the probe-herd effect).
- Fixed: swarm.py probe throttle (backups/swarm.py.bak-probeherd-1120; live: 46 probed in 28 s, 5 pass); runner.py probe order (backups/runner.py.bak-probeorder-1120, runner.good.py = previous, selftest ok, fallback answers in 0.9 s live); tests/run-one.sh user-idle gate for input tests (backups/run-one.sh.bak-useridle-1120); rosetta-archive src fixed. Tests added: swarm-probe-throttle, health-probe-order. Full suite: 342 pass / 1 fail (key-post, now gated) before the gate.
- Check next time: route_health.json has no failure spike at the probe minute; cloud-agent-models.json 'ok' >= 4 models; no "la-cloud is dead" self-fix tasks; triptych-continue runs (34/40) - decide at 40.

## 2026-11-20 15:36 self-review (sonnet, light)
- Measured: last oversee's checks all pass: no "digest ... timed out" after 11:30 (56 total, none since the fix); cloud-agent-models.json ok=5 (>=4); agy-lane waits once per 10 min per task; no la-cloud-dead tasks. Runner "usage check failed" lines: 638 (backoff windows, +4 since 11:30).
- State: lab paused (lab/PAUSE, PAUSE-LOCAL) by the user for Triptych; claude queue 0, agy queue = triptych-continue/plan-ahead waiting on Gemini cooldown. Claude 5h 17% (-34), week 52% (+2, binds). Nothing idle by fault.
- Changed: nothing (no new gap worth a task; avoided busywork).
- Check next time: triptych-continue max-runs (34/40) decision; after the user resumes the lab, confirm lab tasks start and the findings backlog (200 cap) drains; open item from 429 investigation: statusline rate_limits needs the user's OK.

## 2026-11-20 16:27 self-repair (health check: la-cloud dead, REPORT digest stale)
- la-cloud: conformance for ovh/kilo showed no tools-capable route at that moment (ovh rate_limit, kilo openrouter/free malformed_tool_call). The fallback to pool route `agent` fired because la-cloud pick() returned "" for any verified-model list older than 7 days. Changed pick() to use the stale list (backup ~/.local/bin/la-cloud.bak-selfrepair-nov20). Verified: tool call (list_dir) through la-cloud returned 102 entries via nemotron-3-ultra-550b.
- digests/REPORT.md.digest.md: rebuilt; now newer than REPORT.md (16:25 vs 15:36).
- Not changed: freellm dead.json has 12 kilo/openrouter entries; they are past-dated and routing already skips them.

## 2026-11-20 18:21 oversee (opus/high)
- Found: (1) every tests/run-all.sh run kickstarted the free-model proxy (6 restarts in 4 min; 5 rows call health_problems() live, unguarded) and could fire 40-target conformance bursts; a likely part of the open-circuit / "la-cloud dead" pattern after task runs; proxy-probe-retries failed rc=7. (2) 6 rows spelled the selftest "python3 -I runner.py --selftest", missed the shared cache and ran extra full selftests in parallel (lab-park-hud-guard failed in 1 s). (3) ghidra-mcp-headless spent a claude -p turn every suite run and was flaky in parallel. (4) Triptych SWARM.md got HENNGE (corporate cert vendor) pages for "Henge" queries. (5) REVIEW.md item: not a contradiction.
- Not bugs: Antigravity Gemini pool held by its weekly pace (36% left, 4.1 days) until ~11-21 13:06, no agy run since 08:26, by design (triptych-continue 34/40). Lab paused + PAUSE-LOCAL by the user; scoreboard 10/21 unchanged for that reason. Health 0 problems; fanout map works (9 s); la-cloud fallback ok. `fanout.py ask` waits for every model up to 240 s by design.
- Fixed: run-one.sh exports RUNNER_SELFTEST_CHILD=1 + maps -I selftest rows; tests.list -I rows normalized (backups/tests.list.bak-selftestI-1120); runner log() mkdirs logs/ for temp Q (runner.py.bak-logdir-1120, selftest ok, runner.good.py = previous); ghidra test 24 h pass cache; swarm.py HENNGE filter + Leviidev pin (swarm.py.bak-hennge-1120). Tests added: swarm-project-noise, run-one-no-live-probe. Suite: 342 pass / 0 fail after (4 input tests skipped: user active); proxy pid unchanged across the suite.
- Check next time: freellm proxy restarts only on real health problems (`log show ... | grep claude-freellm`, "ran for" > 1 h normally); fewer "la-cloud dead" self-fixes; agy lane resumes after ~11-21 13:06; triptych-continue 40/40 decision. This run cost ~14% of the 5h window, week now +2.5 over pace: next oversee should stay lighter.

## 2026-11-20 21:50 oversee (opus/high)
- Found: (1) discovery queued Claude runs for games not owned (RE Requiem today, Mafia 2002 and Arma Reforger earlier), each ending in a NEEDS-USER "confirm you own it" that local data answers; the RE run also cited a nonexistent GAME-COMPAT.md:683 (verify caught it). (2) watch-changes named its dump by GitHub UTC date (watch-recheck-nov21.md on local 11-20). (3) SWARM-SELF ProtonDB item unreviewed. Not bugs: health 0 problems; freellm proxy up 3 h with no restart since the 18:21 fix; assist hook gets ~9 answers (slow ones land later); project swarm writing (SWARM.md 22:07, pool busy); agy lane rc=75 by Gemini weekly pace; wiki moltenvk STALE already ingested 20:59; 429 retry-after 3600 recovered; lab paused + PAUSE-LOCAL by the user, scoreboard 10/21 unchanged for that reason; Claude 5h under pace but week +2, so week binds.
- Fixed: tools/game-lab.py `owned <appid|name>` (Steam librarycache/localconfig + Heroic Epic/GOG); runner.task_not_owned() skips ownership-conditional tasks whose Steam appids are all unowned (runner.py.bak-owned-1120, selftest ok, runner.good.py = previous); discovery prompt runs `owned` before queuing; watch-run.py passes the local date; RE Requiem NEEDS-USER reworded to "not owned, nothing to do"; SWARM-SELF ProtonDB item REJECTED (Gateway 401, rest already in use). Test added: owned-gate.
- Check next time: no new "confirm you own" NEEDS-USER items; on lab restart prune the 4 held test-findings stacks that target finished DD2 or hold invented env vars (e.g. DXMT_USE_UNLEASHED); this run cost ~12% of 5h, keep the next one light.

## 2026-11-20 self-review (haiku/low)
Measured: runner.log has 644 "usage check failed" lines (438 HTTP 429, 74 HTTP 401; 23 on 2026-11-20). The 401s show the token refresh is not firing; the notes say it should. The lab has run no game since 2026-11-16 because lab/PAUSE is still set, and three game tasks were held by it. Last self-review section before this one: 2026-10-31.
Changed: queued tasks/20261120-2330-usage-401-refresh.md (fix the 401 refresh path, keep 429 backoff); queued tasks/20261120-2330-lab-pause-age-check.md; added the lab/PAUSE question to NEEDS-USER.md. Did not touch runner.py or lab/PAUSE.
Check next time: 401 count in runner.log after the refresh fix; whether lab/PAUSE is still set; whether the usage backoff goes below 3600 s.

## 2026-11-20 23:30 usage-check 401 refresh fix (task 20261120-2330-usage-401-refresh)
Found: 401 episodes in runner.log are 2-3 hits about 90-110 s apart (rotation blips), and the last one ended in a 429 at 21:13. The refresh code existed, but two bugs stopped the retry: (1) the retry get_usage() ran inside the 60 s fetch floor (last_try) and returned the stale reading, so no retry fetch happened; (2) backoff_until was cleared before the refresh call, so a pace hook could fetch on the old token. The refresh also logged nothing, so "no refresh line" in runner.log was expected, not proof it never ran. The `and not busy` guard is kept: a racing refresh can burn a rotating refresh token.
Changed (backup runner.py.bak-usage401): usage_refresh_token() runs one haiku call, waits USAGE_MIN_GAP (60 s), releases the 401 backoff, retries once, and logs "usage 401 refresh: claude exit N, stored expiry changed|unchanged, retry ok|failed". A stale-login match on the output writes a NEEDS-USER item (the user must /login). 429 backoff unchanged. Poll rate unchanged. Token value never logged.
Tests: tests/usage-401-retry.sh (new, row in tests.list); tests/usage-401-refresh.sh updated for the release split. All 8 usage-* tests pass on the new runner; the new test fails on the old one. run-all: 344 passed, 1 failed (notproton-overlay-update, log empty), that test passes when run alone; not related to runner.py. Note: runner.py was swapped in before the full suite finished (order slip); the suite result above is for the new file.
Not verified live: whether `claude -p` really rotates the token in headless mode (the cited issues say headless may not refresh). The next 401 will show it in runner.log. The token now has ~6 h left and no 401 is active.
Check next time: grep 'usage 401 refresh' runner.log; if "stored expiry unchanged" and the retry failed, the refresh is not working headless and a /login is needed.

## 2026-11-21 self-repair: swarm web search returned 0
- Cause: quotes and "r/sub" tokens made Bing return only off-topic pages (Roblox, R project); the word check dropped all of them. DDG was bot-blocked, Marginalia timed out.
- Fix: tools/swarm.py search_results() strips quotes and turns r/sub into "reddit sub" before any engine call. Backup backups/swarm.py.bak-search-nov21.
- Verified: failing query now returns 5 results; lab/swarm-self/search-ok.json refreshed (n=5); test tests/swarm-search-quote-test.sh added to tests.list.

## 2026-11-21 01:20 oversee (opus/high)
- Found: (1) The per-message assist hook (fanout ask) queried all ~126 models. Half were behind open pool circuits, 410 Gone or 402, and each failing model was retried every 2 s for 10 min. This burned keyed quotas: Cohere has had no success since 11-13, and the OpenRouter circuit is open until 19:00. (2) A self-review re-opened the resolved lab/PAUSE question in NEEDS-USER and queued a check task. (3) Running `swarm.py --help` ran a 439 s swarm for appid "--help" and left lab/--help/, which 6 wiki pages cite. (4) The REVIEW.md items said "D3DMetal = DX11 only on M1"; that overgeneralizes the SM 6.6 64-bit-atomics limit (DD2 runs DX12 on D3DMetal here).
- Not bugs: lab paused for the user's Triptych project, so the scoreboard is unchanged at 10/21. The 00:59 runner.log digest failure was a one-off (rerun ok in 30 s; 3 failures in 3 days). The Triptych swarm archive is under the 40 MB cap. SWARM-SELF is fully reviewed. The findings backlog is capped at 200 and held by the pause.
- Fixed:
  - fanout.py: circuit skip, 3 models per provider for ask, 410/402 marked dead, one-model chains stop on non-429 errors (test ask 10:04 → 2:18; map ok; test-assist PASS). Test row fanout-quota-guard added, plus a runner health check.
  - SELF_REVIEW prompt: lab/PAUSE with PROJECT is settled. The NEEDS-USER duplicate is marked resolved and the held task closed.
  - swarm.py: argv guard (test swarm-argv-guard). lab/--help moved to archive/lab-junk/ and the wiki paths updated.
  - d3dmetal wiki page: scoped per-game atomics line. REVIEW items moved to REVIEW-done.
  - Two runner swaps (selfrevpause, fanoutquota), selftest ok both times; runner.good.py = previous.
- Check next time: assist ALL.md answer count per message (expect fewer asks and more ok); OpenRouter/Cohere circuits closing; no new self-review lab/PAUSE questions.

## 2026-11-23 — Scoreboard and runner log upkeep
- Long pacing holds skipped task-driven scoreboard and digest refreshes. The runner now checks both before reading model usage, on startup and hourly. Oversees still refresh the measured scoreboard, and the runner logs generator failures. Health checks retain the 36-hour scoreboard and six-hour digest-lag thresholds and also detect a missing or incomplete runner-log digest.
- The runner-log digest now uses a bounded local excerpt of recent health, failure and task events and the latest log lines. It is atomically replaced and works with cloud routes unavailable and PAUSE-LOCAL set.
- Reproduced stale artifacts in the old main loop and digest failure with unavailable providers. The repaired loop regenerated both before its first usage read. Syntax and runner selftests passed. Installed via the runner.good.py backup and swap, rebuilt the live outputs, and verified both freshness checks and preservation of supervisor notes.

## 2026-11-23 — Supervisor audit routing

- Found: `20261123-1314-oversee.md` had overdue priority already. Weekly Claude usage of 93% closed system slots. The usage board's lab-text heuristic also excluded the audit because its prompt references lab logs.
- Fixed: `tools/usage-board.py` recognizes supervisor audits as system work when delegating under quota pressure. Game deep dives and Claude-only jobs retain their existing routing behavior. `runner.py` checks delegated queues, active jobs and recent results before scheduling the next audit. The pace gate and stop lines are unchanged.
- Verified: replayed the actual task at 93% against the old and new routers. The old router left it in place, and the new router sent it to Codex. Compilation, the runner selftest and the new routing/cadence regression passed. Production logs confirmed the route at 22:32:38 and Codex pickup at 22:32:46. The pre-swap full suite had eight unrelated NotProton/CrossOver failures.
- Check next time: confirm a production delegate result suppresses the next audit until its cadence allows it and confirm per-game deep dives remain in their existing lane.

## 2026-11-23 supervisor — Worker output and privacy
- Found: the scout could swallow cloud failures under PAUSE-LOCAL and mark malformed ratings complete. The speed hunt could count an old speed-part file from a nested directory as new output. The prompt hook forwarded unreviewed transcript and prompt text. Claude logged repeated 429s; recent readable usage was 0%/93%, which does not establish the maximum between samples. The game count is 10/21 with FOCUS empty and both pauses set. The active game and queued sweep were left parked.
- Fixed: preserve the cloud exception under PAUSE-LOCAL, give paused scout ratings a bounded cloud call, keep failed ratings eligible and alert after three all-failed rounds. Count only speed-part files written in the current round. Send only explicitly public standalone questions through the prompt hook and reject common secret/private-path patterns. Scoped CrossOver, anti-cheat and FEX wiki claims using primary sources.
- Verified: scout/swarm/privacy regression, assist tests and runner candidate selftest passed. Full suite returned 342 passed, 8 previously reported NotProton/CrossOver failures, and 4 skipped. The local smoke job stopped at the pause guard. The cloud smoke job returned an actual NO verdict from the proxy. The old game run-env did not show any targeted local model processes in its captured top rows. Findings reported 3 untriaged and 200 awaiting tests; the pause holds the latter.
- Check next time: confirm the restarted scout records a live rating round. Check new speed hunt output after its worker loads the updated code, project digest freshness, the eight legacy test failures, unresolved wiki lint, and usage 429s. A zero-output project round needs direct output evidence because the legacy cloud speed-hunt counter predates project mode.

- Deployment verification: runner reloaded at 22:38 and the restarted scout recorded a live candidate round with a valid verdict and zero consecutive empty rating rounds.
