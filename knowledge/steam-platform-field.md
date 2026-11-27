# Steam platform support check — learned 2026-10-31
- Endpoint: store.steampowered.com/api/appdetails?appids=<id>; read data.<id>.data.platforms {windows, mac, linux} booleans; check success=false (also 412 = not found/unavailable in storefront).
- Valve's own docs for this endpoint were not found; field names come from third-party wrappers.
Sources: https://apify.com/accountable_eel/steam-app-lookup/examples/steam-app-lookup-check-platform-support-before-recommending.md ; https://docs.rs/crate/steam-webapi-rust-sdk/latest/source/src/store_steampowered_com/appdetails.rs

## Audit of lab "not a Windows game" skips (2026-10-31)
- Sampled 20 of 192 skipped ids (random seed 7) via appdetails: 15 returned data, all `type` dlc/music (DLC, soundtracks) with platforms set; 5 returned `success=false` and their store page is "Welcome to Steam" (not found). None of the 20 was a Windows-only game with a real `type: game`.
- Root cause: game-lab.py treated any non-"game/demo" type and any failed lookup as "not a Windows game". Fixed via `scan_verdict()` in tools/game-lab.py: failed lookup → status "unknown"; non-game type → "not a game (store type=...)"; windows false → "not a Windows game".
- Search results: no Valve docs for `platforms`; community wrappers show `{windows,mac,linux}` booleans; 412 = not found in storefront. No source confirms `success:false` means throttling; 429 is the throttle signal. Sources: https://apify.com/accountable_eel/steam-app-lookup/examples/steam-app-lookup-check-platform-support-before-recommending.md , https://docs.rs/crate/steam-webapi-rust-sdk/latest/source/src/store_steampowered_com/appdetails.rs , https://github.com/GoFurry/steam-go/wiki/Rate-Limiting-Strategy
