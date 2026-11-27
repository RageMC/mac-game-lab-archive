# Anti-cheat matrix (AreWeAntiCheatYet, fetched 2026-10-28)
Source: raw.githubusercontent.com/AreWeAntiCheatYet/AreWeAntiCheatYet/HEAD/games.json (1167 games). Status is for **Linux/Proton**, not macOS. No bypasses; informational only.

## Counts
- Status: Broken 636, Running 280, Supported 196, Denied 53, Planned 2.
- By anti-cheat (games listing it): EAC 373, VAC 150, nProtect GameGuard 131, XIGNCODE3 86, BattlEye 81, PunkBuster 65, X-Trap 50, Arkos 40, Anti-Cheat Expert 39, Nexon 22, EA anticheat 18.
- EAC by status: Supported 67, Running 108, Broken 188, Denied 9, Planned 1.
- BattlEye by status: Supported 22, Running 10, Broken 39, Denied 9, Planned 1.
- Vanguard: 4 Denied (Valorant, LoL, TFT, ...). Denied total by AC: EA anticheat 18, EAC 9, BattlEye 9, Vanguard 4, FairFight 4.

## Top 30 blocked (Broken/Denied; ranked by amount of notes/updates, a popularity proxy)
- Roblox — Denied — Hyperion
- Tom Clancy's Rainbow Six® Siege — Denied — FairFight/BattlEye
- Rust — Denied — Easy Anti-Cheat/VAC
- Fortnite — Denied — Easy Anti-Cheat
- Farlight 84 — Denied — NetEase Yidun
- Apex Legends — Denied — Easy Anti-Cheat/Hyperion
- Destiny 2 — Denied — BattlEye
- Plants vs. Zombies: Battle for Neighborville — Denied — EA anticheat
- iRacing — Broken — Easy Anti-Cheat
- Vampire: The Masquerade - Bloodhunt — Denied — Easy Anti-Cheat/Anti-Cheat Expert
- Deadside — Broken — Easy Anti-Cheat/BattlEye
- Honkai Star Rail — Broken — miHoYo Protect
- Lost Light — Broken — NetEase Anti-Cheat Expert
- Dungeonborne — Broken — Anti-Cheat Expert
- Teamfight Tactics — Denied — Vanguard
- Delta Force: Hawk Ops — Denied — Anti-Cheat Expert
- CRSED: Cuisine Royale — Denied — BattlEye
- Infinity Nikki — Broken — Anti-Cheat Expert
- Valorant — Denied — Vanguard
- PUBG: Battlegrounds — Broken — Zakynthos/BattlEye/UNCHEATER
- Phantasy Star Online 2 (JP) — Broken — nProtect GameGuard
- Post Scriptum — Denied — Easy Anti-Cheat
- Honkai Impact 3rd — Broken — Anti-Cheat Expert
- League of Legends — Denied — Vanguard
- Grand Theft Auto V — Denied — BattlEye
- Hood: Outlaws & Legends — Broken — Easy Anti-Cheat
- Block N Load 2 — Broken — Easy Anti-Cheat
- FiveM — Denied — Unknown (Custom)
- The Bornless — Broken — Easy Anti-Cheat
- Mecha BREAK — Broken — Anti-Cheat Expert/Seasun Protect

## User-mode-only EAC/BattlEye, still Broken/Planned on Linux (218 games)
Filter: lists EAC or BattlEye and none of Vanguard/Hyperion/EA anticheat/GameGuard/XIGNCODE3/Ricochet/Javelin/Arbiter. Most are "Broken" only because the publisher has not enabled Proton/Wine mode. Examples: Escape from Tarkov, iRacing, Deadside, PUBG: Battlegrounds, Due Process, Hood: Outlaws & Legends, Block N Load 2, The Bornless, ALARA Prime, Midair 2, Beautiful Light, Decimated, DUCKSIDE, FinalCypher, Revenblade.
Legit path: only the publisher/dev can enable it (Epic EAC and BattlEye Proton modes are opt-in per game). Never patch or spoof.

## Mac / CrossOver / NotProton
- Linux "Supported" EAC/BattlEye relies on Linux-side runtimes (PROTON_EAC_RUNTIME, Linux .so modules). Those do not exist for macOS Wine, so Linux Supported != Mac works.
- NotProton #187 (Sea of Thieves, PROTON_EAC_RUNTIME set): "Failed to load the anti-cheat module"; maintainer closed not-planned: "anti-cheat not supported on macOS; macOS is not Linux". 
- NotProton #43/#73/#184: CS2 VAC errors under NotProton, fine in CrossOver's Steam bottle (VAC is user-mode, not blocked per se).
- CrossOver: no CodeWeavers statement found on EAC/BattlEye; applegamingwiki says anti-cheat unavailable. XDefiant and Rocket League reports: blocked.
- Legitimate Mac path today: games where the publisher ships a Mac build or explicitly allows Wine/Mac; otherwise Boot Camp-free options are cloud gaming (GeForce Now) or a Windows PC.
- Open question: did any publisher enable EAC for macOS Wine (check Epic EAC docs, CodeWeavers compat DB per title).

## Links
- https://github.com/AreWeAntiCheatYet/AreWeAntiCheatYet
- https://github.com/NotProtonNot/NotProton/issues/187
- https://www.applegamingwiki.com/wiki/CrossOver
- https://partner.steamgames.com/doc/steamhardware/proton
- https://www.codeweavers.com/compatibility/crossover/forum/rocket-league?msg=351547
