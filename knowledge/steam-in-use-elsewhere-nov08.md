# Steam "already playing on another computer" blocks lab launches (2026-11-08)

- Seen 17:44 and 18:12 on 2026-11-08 (OCR of lab/2054970/sweep-shot.png): "Error - Steam: You are logged in on another
  computer already playing Enshrouded. Launching Dragon's Dogma 2 here will disconnect the other session from Steam.
  Continue / Cancel". Every DD2 sweep variant since then stalled at stage 'launch' (SWEEP-20261108-1740.md).
- Pressing Continue would kick the user's own session: never. Quitting Steam dismisses the dialog.
- Forum reports: the lock is per account; it can persist after the other session ended (stale), reportedly cleared by
  restarting Steam on the locked-out machine or by starting and quitting the game on the other device
  (src: https://forums.factorio.com/viewtopic.php?p=133379, https://steamcommunity.com/app/236390/discussions/0/1727575977573751691,
  https://forums.factorio.com/viewtopic.php?p=376651).
- Code: game-lab.py STEAM_ELSEWHERE / mark_steam_elsewhere / steam_elsewhere_recent (lab/.steam-in-use-elsewhere, 45 min
  backoff, first_seen streak); sweep.py status steam-busy + matrix re-queue; local-worker and runner hold lab work; runner
  health check escalates after 6 h. Test: tests/steam-elsewhere-test.sh.
