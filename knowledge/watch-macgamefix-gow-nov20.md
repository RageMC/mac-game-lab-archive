# MacGameFix change check, 2026-11-20 (WATCH: "MacGameFix v1.5.8; #37 God of War specks")

Trigger: repo pushed 2026-11-20T03:20:16Z (was ...2026-11-20T13:43:26Z now per watch-check; latest commit b6bb27c4 merge of PR #126).

What changed upstream:
- Release v1.6.7 (published 2026-11-20T02:08:39Z): Ori and the Will of the Wisps shader warmer (macprotips/ori-shader-warmer, pinned by sha256; NotProton only, CrossOver refused); status bar for long installs; Forza Horizon 6 installs with a kept fix DLL; Wine modules catalog 1795144879 (CrossOver Preview 41303 2XKO shared-memory patch limited to Riot processes).
  Source: https://github.com/MathiasKowoll/MacGameFix/releases/tag/v1.6.7
- Recent commits (2026-11-20): 2XKO copy-on-write (0036), notarize.sh key file, PR #124-#126. No God of War commit.
  Source: https://github.com/MathiasKowoll/MacGameFix/commits/main
- Issue #37 "God of War: DXMT's d3d11.defuseFma leaves the specks; neither way is complete" is CLOSED (2026-11-01). Its fix docs (docs/fixes/games/god-of-war.json, fixes/gow-depth-fix.c) already exist; no GoW change since.
  Source: https://github.com/MathiasKowoll/MacGameFix/issues/37

Relevance to the lab:
- Lab FOCUS is empty (no pinned game). Nothing in v1.6.7 names God of War or a God of War catalog entry, so the watch's "act if" (new release / catalog entries for owned games) is not met for God of War.
- Ori, FH6, 2XKO are not lab games in lab/FOCUS.
- Decision: no build/test task queued. Re-check God of War only if issue #37 reopens or docs/fixes/games/god-of-war.json changes.

Web check: WebFetch of the v1.6.7 release page (no God of War mention); WebSearch "MacGameFix God of War Mac fix catalog 2026" found nothing about a MacGameFix GoW catalog entry.
