# Free repro candidates (no owned games needed) — 2026-10-28
Status col: V = verified from macgamingdb.app report page today (CrossOver only unless noted); U = my prior knowledge, NOT verified (check before use). AC = anti-cheat; K = kernel-level, u = user-mode only, - = none.
Notes: Whisky is discontinued; NotProton/AppleGamingWiki had no per-game data found for these. macgamingdb is the only per-game source used. Linux AC status: see anticheat-matrix.md.

| # | Game (free) | API | Mac/Wine status | AC | Src |
|---|---|---|---|---|---|
| 1 | Warframe (Steam/own launcher) | DX11 (DX12 opt) | CX 25-26: 4 reports, 3.8/5, D3DMetal/DXVK 60-144fps, severe stutters on M2 Max; heat throttle | - | V |
| 2 | Path of Exile 2 (Steam/GGG) | DX11/DX12/Vulkan | CX 25/26: 2 reports, Playable→Very Good, 80fps Ultra M5 Max | - | V |
| 3 | Counter-Strike 2 (Steam) | DX11 / Vulkan (Source 2) | CX 25-27b: 35 reports, 2.7/5 avg; D3DMetal best, 12-250fps, map-load shader stutter, DXMT/DXVK mixed; M1/8GB worst | u (VAC) | V |
| 4 | Marvel Rivals (Steam) | UE5 DX12 (also DX11) | CX 25-26: 9 reports, 2.3/5; shader-compile crash M4 Max, login-button bug, DLSS/FSR helps | u? (NetEase, unverified) | V |
| 5 | Dota 2 (Steam) | Vulkan/DX11 (Source 2) | Native-ish (Rosetta) 85-120fps Excellent; CX v26 120fps Good, audio crackle | VAC u | V |
| 6 | Overwatch 2 (Steam) | DX11 | CX 9 reports (CX26.1+macOS 26.5 needed), GPTK4 beta "finally playable"; M1 Pro/M4 base no launch; Parallels playable | u? Blizzard (Warden-like) | V |
| 7 | War Thunder (Steam) | DX11/Vulkan, Dagor | Native Mac build 60-120fps; CX 2 reports Unplayable (anticheat/crash) | EAC (opt-in, K) | V |
| 8 | Team Fortress 2 (Steam) | DX9→(Source 1) | CX 5 reports 4.2/5 D3DMetal/DXVK 60-120fps; TF2mt native Metal renderer | VAC u | V |
| 9 | Genshin Impact (own launcher) | DX11 | CX 26: 2 reports 4.5/5, 60fps Ultra M5 Pro; native Mac build exists | mhyprot (K on Win) | V |
| 10 | Lost Ark (Steam) | UE3 DX11 | 0 reports | EAC (K) | V |
| 11 | Fortnite (Epic) | UE5 DX12/11 | CX 26: Unplayable | EAC (K) | V |
| 12 | Apex Legends | Source/DX11 | blocked | EAC (K) | U |
| 13 | Rocket League (Epic) | UE3 DX11 | blocked (CodeWeavers forum) | EAC (K) | U |
| 14 | Brawlhalla | Adobe AIR/D3D | native Mac exists | - | U |
| 15 | Unvanquished/Xonotic/OpenArena (id Tech 3/DarkPlaces, open source) | OpenGL | native/Wine trivial; GL path test | - | U |
| 16 | Quake II RTX / Q2RTX (id Tech 2 fork, free demo) | Vulkan RT | needs RT; expect fail (MoltenVK no RT) | - | U |
| 17 | Doom 1/2 demos via GZDoom/Vkdoom (free) | OpenGL/Vulkan | easy; Vulkan test of MoltenVK | - | U |
| 18 | Godot 4 demo/export (Windows .exe, e.g. Platformer demo) | Vulkan/GL | Build your own export; Forward+ Vulkan stress | - | U |
| 19 | Unity IL2CPP sample (build a Windows player from Unity 6 free sample, e.g. Megacity Metro) | DX11/DX12 | self-built; IL2CPP+Burst; no reports | - | U |
| 20 | UE5 Lyra Starter Game (Epic Launcher, free; needs Windows editor to package) | DX12 SM6 Nanite/Lumen | cannot package on Mac; no Wine reports found (search 2026-10-28) | - | V(no hits) |
| 21 | UE5 city/Valley of the Ancient demo (Epic, free, Win packaged binary on Fab) | DX12 | not tested by anyone found; good Nanite/Lumen stress | - | U |
| 22 | (class) free demos with FMV (Bink/WMF) — pick one when a codec bug needs a repro | WMF/mf | none found | - | U |
| 23 | GOG Galaxy launcher (free) | CEF launcher | CX 25 supports GOG Galaxy | - | V |
| 24 | Epic Games Launcher + free weekly (launcher is Chromium/UE-based) | launcher | CX 25+ supports EGS | - | V |
| 25 | EA app / Battle.net / Ubisoft Connect launchers | launcher WebView2/CEF | Battle.net works in CX (OW2); others U | - | U |

Rows 22-25 are classes, not single titles: rank after 1-21.

## Top 3 without kernel AC (queued as game-lab tasks)
1. Warframe — DX11 + own launcher/updater, heavy shader stutter report; no AC. Differs from owned Enshrouded (Vulkan/UE-like).
2. Path of Exile 2 — selectable DX11/DX12/Vulkan in one game = cleanest API A/B (D3DMetal vs DXMT vs MoltenVK).
3. Counter-Strike 2 — Source 2, VAC is user-mode; 35 reports = best baseline to regress against; DXMT/DXVK/D3DMetal all reported.
Not picked: Marvel Rivals (UE5 DX12, best UE5 repro but anti-cheat status unverified), Dota 2 (has native/near-native path), Lyra (cannot be packaged on Mac).

## Links
- https://macgamingdb.app/games/{warframe,path-of-exile-2,counter-strike-2,marvel-rivals,dota-2,overwatch-2,war-thunder,team-fortress-2,genshin-impact,lost-ark,fortnite}
- https://www.applegamingwiki.com/wiki/CrossOver
- https://codeweavers.com/blog/mjohnson/2025/3/11/experience-next-level-gaming-on-mac-with-crossover-25

- Marvel Rivals: Steam shows a NetEase EULA before launch (wine_started False, failure class no-launch). User acceptance required; lab flagged NEEDS-USER.
