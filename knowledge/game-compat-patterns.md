# Game compatibility patterns (updated 2026-10-28)
Cross-game blockers and which layer works for what. Canonical per-game table (do not duplicate): ~/src/GAME-COMPAT.md.

## Current state
- GAME-COMPAT.md sections: installed games (9 appmanifests), CodeWeavers 26.x changelog, reference CX 26 titles, anti-cheat blockers, NotProton regressions, engine-wide DXMT bugs, MacGameFix per-game fixes (28 titles), Steam top-50 sweep, gaps. Backups ~/src/GAME-COMPAT.md.bak-*. Tracker for upstream items: ~/claude-queue/WATCH.md.
- Installed/owned: Enshrouded (blocker on stock CX), AION 2 (anti-cheat, "Installs, Will Not Run" 25.1.1), ESO (Steam-in-bottle works, standalone launcher fails), Megabonk ("Runs Great" 26.1.0), A Dance of Fire and Ice, Geometry Dash (native), Terraria/tModLoader/Necesse (native; Necesse/tModLoader unverified). Only 4 of 9 have a sourced status; Preview/NotProton columns unverified except Enshrouded. None of the MacGameFix 28, Deadlock, Lara Croft, top-50 games are installed -> untested locally.
- Ratings sources: CodeWeavers compat pages (403 to fetchers; use search snippets), AppleGamingWiki, MacGamingDB, CodeWeavers forum. Weak on r/macgaming/ProtonDB.

## Known bugs and fixes (patterns)
- Kernel/server anti-cheat = hard blocker; CodeWeavers does not fix it, only developer can. Blocked: Valorant (Vanguard), Fortnite/Apex/Rust/VRChat/WARDOGS (EAC; no Mac EAC runtime), PUBG/Tarkov/R6 Siege/DayZ (BattlEye), CoD MP (Ricochet), Delta Force (ACE), The Quinfall (XIGNCODE3), Dead by Daylight (EAC; Denuvo AC trials from 2026-09-02), Marvel Rivals (long bans reported). Ban risk: CS2 (VAC), Battlefield 6 (Javelin needs Secure Boot; bypasses lose accounts; do not bypass). ARC Raiders: Denuvo Anti-Cheat reportedly mandatory for all; no Mac report. Rule: no DRM/anti-cheat bypass.
- Layer fit: D3DMetal (Apple GPTK) for DX11/12-heavy AAA (GTA V Enhanced, RDR2, Palworld; needs D3DMetal 4 for UE5.6 -dx12 and GTA V Enhanced); DXMT for DX11 (Persona 5 Strikers; UE5 -dx11 has timestamp bug #230); MoltenVK for Vulkan (Enshrouded, needs local patches); DXVK reported best for TF2 (Whisky); native Mac builds preferred where they exist (Terraria, Geometry Dash, Slay the Spire 2, BG3, Valheim, RimWorld, Stardew etc.; top-50 native list partly unverified).
- Missing video codecs (GStreamer) -> black cutscenes/stuck loading (DMC3, Dynasty Warriors Origins, Beast of Reincarnation, NINJA GAIDEN 4, MK11): fix via MacGameFix proxy DLLs beside exe (works with CX, Preview, NotProton); MacGameVideoFix archived.
- Sync mode: RDR2 ESync not MSync; Palworld MSync.
- Chip-specific: Deadlock (NotProton) maybe M1-family; Overwatch 2 hangs on M1 Pro CX 26.0; Cyberpunk MetalFX fix needs M3+. This Mac is M1 Max.
- Engine fixes in changelog: Unity mouse input (CX 26.1.0); Death Stranding 2 workaround; Diablo IV, Helldivers 2 post-patch fixes; Epic/GOG/Battle.net launcher fixes.
- NotProton-only regressions vs CX: Deadlock #264, Lara Croft #270 (fixed on main), scroll wheel #263 (see notproton.md).
- Memory: 8 GB Macs hit limits (BeamNG); RDR2 Saint-Denis leak (restart ~1 h); GTA V Enhanced audio channel bug, Post FX High to avoid blurry cutscenes.
- D3DMetal 3.0 (stable 26.3) lacks fixes in 4.0b3 (Life is Strange DE freeze, CONTROL Resonant colors); MacGameFix flags "unneeded from 4.0b3".
- God of War: `d3d11.defuseFma` (#36/#37) leaves specks; unresolved.
- Open DXMT engine bugs affecting D3D11 titles: see dxmt.md (#246, #244, #228, #229, #141).

## Open questions
- Hands-on Preview/NotProton verification for owned games; Necesse Mac listing; ESO/ADOFAI ratings.
- Denuvo Anti-Cheat / Javelin on Mac; whether any EAC title gets Mac runtime.
- Remaining ~44k chars of CodeWeavers changelog unread.

## Key links
https://codeweavers.helpjuice.com/en_US/anti-cheat CodeWeavers anti-cheat policy
https://www.codeweavers.com/crossover/changelog changelog
https://macgamingdb.app/games/1203620 MacGamingDB (also per-game pages)
https://www.applegamingwiki.com/wiki/CrossOver AppleGamingWiki CrossOver
https://github.com/MathiasKowoll/MacGameFix per-game fix DLLs
https://steamcharts.com/top Steam top list used for sweep
https://macpaw.com/mac-gaming-guide anti-cheat/guide list

## Unattended launch-test attempt 2026-10-28 (no launches done)
- Result: NOT launched. `pgrep -f '[w]ineserver'` was empty, but `game-lab.py can-run` refused for 10+ min ("user active", HID idle 2-3 min, needs 20): the user is at the Mac, so opening a game window would interrupt them. Status of all 7 stays "paper".
- Of the 7 owned (105600 Terraria, 1169040 Necesse, 1203620 Enshrouded, 1281930 tModLoader, 228980 Steamworks redist, 322170 Geometry Dash, 3393110 AION 2): only Enshrouded (Vulkan/MoltenVK) and AION 2 (anti-cheat, expect fail; flags 6 = update pending/not fully installed) are Windows titles that go through Wine. Terraria/Necesse/tModLoader/Geometry Dash are native Mac (no DXMT/D3DMetal/DXVK layer); 228980 is not a game.
- Rerun when idle: `python3 -I tools/game-lab.py can-run && python3 -I tools/game-lab.py run 1203620 90` (then 3393110); `run` already logs wine log, HUD fps, screenshots; it takes seconds as a positional arg (90). Native games would need a plain `open steam://rungameid/ID` + process check, game-lab's alive-check only watches wineserver.

## 2026-10-28 additions
- Halo MCC (DX11): per Nightport matrix, D3DMetal ~60 FPS in Reach; DXMT 0.80 crashes in Reach (repro candidate for DXMT issue). Lumines Remastered reverse: DXMT 0.80 works, D3DMetal fails to launch (CodeWeavers review snippet).
- Per-game translator choice is the common wrapper strategy (Nightport, Soju): D3DMetal/DXMT/DXVK/wined3d benchmarked per title; Source/GoldSrc games default to wined3d.
- Halo MCC Reach DXMT crash: no upstream issue found (2026-10-28); see dxmt.md

## Round 2026-10-28 (web, per-game)
- CX 26.0 changelog (habr.com/ru/articles/995138): Wine 11, D3DMetal 3.0, DXMT 0.72, VKD3D 1.18; macOS game fixes for 20 titles incl. Silent Hill f, Helldivers 2, KCD2, FF7 Rebirth, GoW Ragnarok, Starfield, Darktide, Clair Obscur, Outer Worlds 2 — good candidates to smoke-test if owned.
- Monster Hunter Wilds on CX26: false "unsupported GPU" warning; CX26.1 GPU command-buffer timeout before menu (regression vs January working setup, D3DMetal+MSync). Source: CodeWeavers forum (403 to WebFetch, text via search only).
- Black Myth Wukong needs GPTK 2+ (old tip); M1 Max has glitches, M2+ clean; first run shader compile 5-10 min. Battlefield 6: CX rating "Will Not Run" (EA Javelin).
- CX27 Preview ARM64 build requires macOS 26.5+; earlier reports said no D3DMetal in test build (our probe shows D3DMetal does load in Preview 20261015).

## HD2 / FH6 retest (2026-10-29): neither owned
Steam library only has Terraria, Necesse, Enshrouded, AION 2, Geometry Dash, etc. Both games are paid, so no retest. Issue state: Obelisk#44 (HD2 D3DMetal SetRenderVertexBuffers 65535 slots, open, zip attachments posted); calimocho#10 (FH6 ~1.1 s hitches, Rosetta trap-heavy main thread, open). Rows added to GAME-COMPAT.md. Retest only if the user buys either.
