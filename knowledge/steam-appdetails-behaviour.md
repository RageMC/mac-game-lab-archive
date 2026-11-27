# Steam appdetails behaviour (checked 2026-11-01)
- HTTP 200 is returned even for invalid, delisted or region-blocked appids. The body is `{"<appid>":{"success":false}}`. Always check `success` before reading `data`.
- Verified: `data.type` is `game`, `dlc`, `music`, etc. `data.platforms` = `{"windows":bool,"mac":bool,"linux":bool}`. DLC (e.g. 1004220, 1033890) is Windows-true but type `dlc`, so it is skipped by type, not platform.
- `success:false` for 1113280, 1205550, 226320, 1238011 did NOT change with `&cc=us&l=en`. Treat these as delisted/unavailable until the store page says otherwise.
- Community reports of a ~200 requests / 5 min store limit (not official; a June 2026 wiki test saw 429 at ~220-230). Source: https://github.com/GoFurry/steam-go/wiki/Rate-Limiting-Strategy
- Source: https://dev.to/morinaga/four-undocumented-steam-store-api-behaviors-every-game-directory-builder-should-know-3f63
- Related: tools/game-lab.py scan_verdict(); lab/state.json reasons.

## Store page check (2026-11-01)
- A dead app's store page `store.steampowered.com/app/<id>/` returns 302 to `https://store.steampowered.com/` (no app page). A live app (1070910) returns 200. Use this with curl -sIL (no redirect follow) as a quick delisted test.
- Applied to 19 `unknown` ids (323370, 4628710, 4628740, 568880, 582880, 596350, 63220, 635, 640, 70010, 72310, 72780, 799520, 858280, 878760, 896660, 944490, 961940, 996560): all redirect, so marked `removed`. Region lock not separately confirmed.
