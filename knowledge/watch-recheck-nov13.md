# Watch recheck 2026-11-13
## MacGameFix
Commits through 2026-11-12T12:23Z (PRs #68-#70) are all Forza Horizon 6 (launch instructions, frame spikes, fewer launch options, engine docs export). No owned-game/God of War catalog change; release now v1.6.2 (2026-11-12T11:42Z), FH6 content only per commits. Not relevant to the lab. (src: https://github.com/MathiasKowoll/MacGameFix/commits)
## zzoko, Mullion
Fetch errors (SSL timeout/EOF); transient, no state known. Left unchanged, retried by next watch-check.

## Second recheck 2026-11-13 (tools/watch-check CHANGED: MacGameFix, ARC Raiders, Mullion)
- MacGameFix: release v1.6.2 (2026-11-12T11:42Z), FH6 content only; already covered above. Skip. (src: https://github.com/MathiasKowoll/MacGameFix/releases)
- ARC Raiders macgamingdb page: hash changed, still ratingCount 3 / rating 0.0, no Mac CrossOver report (page markup churn only). Skip. (src: https://macgamingdb.app/games/arc-raiders)
- Mullion main head c0804bce (2026-11-13T15:38Z). Since 1593fd62: DXGI swap-chain fixes, d3d11 fixes (integer clear typed buffer view, release w/o ref), d3d12 "flexible pipelines only when asked" (#155), conformance tests, CI, README/icon. No atomics/dispatch/archive commits; DD2 is DONE (uninstalled 2026-11-13) so no ac4b287 A/B pending. No new release tag. Skip. (src: https://github.com/dttdrv/mullion/commits/main)
