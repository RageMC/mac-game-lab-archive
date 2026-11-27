# Research round 3 (2026-11-17): CodeWeavers forum leads and multilingual sweep

Status: leads from search snippets only. CodeWeavers forum and tips pages return HTTP 403 to WebFetch, so no body text was verified.

## Findings
- Batman: Arkham Asylum (M2 Air): a user-reported fix adds an FEX setting to the NotProton run script and the game's Steam launch options so NotProton exports it to the game process. Workaround, not official. Source: batman-arkham-asylum forum msg=361622.
- Borderlands 4: black screen with NotProton 1.1.9 on CrossOver preview, stutter after about 30 min. Open. Source: borderlands-4 forum msg=362020.
- Metal Gear Solid V: a fix is reported to have shipped in CrossOver Preview 20260821. Unverified. Source: metal-gear-solid-v forum msg=362007.
- RuneScape: Dragonwilds: use D3DMetal in bottle graphics settings; other choices give a pink screen or a crash. Source: CodeWeavers tips page.
- RDR2 on M1 Pro 16 GB: about 25 fps at Full HD medium on CrossOver 25 with D3DMetal 2.1 (iphones.ru, older). Source: iphones.ru article.
- CrossOver 26 (Wine 11, D3DMetal 3.0, DXMT v0.72), release Feb 2026. Source: codeweavers blog 2026/02/10 crossover-26-cures-artificial-incompatibility.
- Bridgeplay (raymondchins/Bridgeplay, GitHub, ~997 stars) is a NotProton fork. The general web search did not find it, so GitHub is the only source.

## Dead ends
- Japanese, Russian search queries return mostly generic CrossOver reviews and older articles.
- mac-game-porter README is not on the main branch (404 raw).

## Open questions
- Does the FEX-in-run-script method (Batman) work on our NotProton? Needs a lab test.
- Is the Borderlands 4 black screen the same bug as the 1.1.9 NotProton change?

Sources: see SOURCES.md lines dated 2026-11-17 (round 3).
