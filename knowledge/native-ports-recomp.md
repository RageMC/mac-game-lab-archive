# Native ports: decomp / static recomp / engine re-implementations (macOS arm64) — 2026-10-30
Method: lists (recompsoftware.com/games ~206 games, recompendium.com, amiibodoctor 2026-10-15, SubmitGame/awesome-decomp-games) + GitHub search + `gh api releases/latest` asset check. Owned = Steam librarycache names (377 appids via store appdetails) + 12 installed appmanifests.

## Owned/installed cross-check: NO owned game has a usable native port to build-test
Installed: Terraria, Necesse, tModLoader, Geometry Dash (native Mac already), Enshrouded, BG3, CK3, ICARUS, Space Engineers 2, CMS2021, AION 2.
Library (cache): Skyrim SE, Amnesia TDD/AMfP, Mass Effect LE, Dragon Age Inquisition, Hitman 2, KCD1/2, Hogwarts, RDR2, GTA V, Subnautica, Valheim, MSFS X, Company of Heroes 2, Source Filmmaker, TF2/CS2/Dota 2, Half-Life 2 Demo.
- Skyrim SE: jjgroenendijk/opensky (clean-room, Metal 4) 3 stars, pushed 10-30: not playable, ignore. Amnesia TDD: official HPL1 source (FrictionalGames/AmnesiaTheDarkDescent, 2020), Steam already has a Mac build. Others (ME, DAI, Hitman 2, KCD, Subnautica, Valheim, CoH2, CMS21): no port found on GitHub search.
- Therefore no build-and-test task queued (nothing to run without inventing work). Re-scan when new owned titles appear.

## Engine re-implementations with macOS arm64 release (need original game data; none shipped by the project)
| Game | Project | Status | macOS arm64 asset (latest rel) |
|---|---|---|---|
| Morrowind | OpenMW/openmw | playable | 0.51.0 macOS-arm64.dmg |
| RollerCoaster Tycoon 1/2 | OpenRCT2/OpenRCT2 | playable | v0.5.6 macos-universal.zip |
| Heroes of M&M II | ihhub/fheroes2 | playable | 1.1.17: only macOS x86-64 zip (arm64 via Homebrew/source) |
| Heroes of M&M III | vcmi/vcmi | playable | 1.7.5 macOS-arm.dmg |
| Diablo/Hellfire | diasurgical/DevilutionX | playable (shareware data ok) | 1.5.5 macOS-universal.dmg |
| Transport Tycoon Deluxe | OpenTTD/OpenTTD | playable (OpenGFX free base set) | 15.3 (no mac asset in release list; official macOS dmg on openttd.org) |
| Locomotion | OpenLoco/OpenLoco | playable | v26.09 macos-arm64.zip |
| Fallout 1/2 | alexbatalov/fallout1-ce, fallout2-ce | playable, stale (last push 2025) | macOS dmg (universal) |
| Descent 3 | DescentDevelopers/Descent3 | playable | v1.5.0 macOS-ARM.zip |
| Jedi Academy/Outcast | JACoders/OpenJK | playable | macos-arm64.tar.gz |
| Cave Story | doukutsu-rs | playable | 1.0.0 macos arm64.zip |
| C&C RA/TD/D2k | OpenRA/OpenRA | playable | release-20250330 dmg |
| Warzone 2100 | Warzone2100/warzone2100 | playable, free assets | 4.7.0 macOS universal zip |
| Jak & Daxter | open-goal/jak-project | playable (own disc) | v0.3.9 macos-arm tar.gz |
| Doom 3 | dhewm/dhewm3 | playable | macOS via source/Homebrew (release only Linux arm64) |
| Gothic II | Try/OpenGothic | playable (Metal) | build from source |
| Generals/ZH | TheSuperHackers/GeneralsGameCode | playable, Windows only | no |
| LEGO Island | isledecomp/isle | decomp, Windows 32-bit | no |
Also: Chocolate Doom, GZDoom, Quake3e, vkQuake (Mac Source Ports), Xash3D FWGS, ScummVM, CorsixTH, Julius/Augustus, daggerfall-unity, OpenTESArena, openage (exp.), Celeste64, SpaceCadetPinball, OpenSC2K, OpenDUNE.

## N64 / console recomps with macOS builds (own ROM/disc; never download)
- HarbourMasters: Shipwright (OoT, 9.3.1 Mac zip), SpaghettiKart (MK64, arm64 zip), Starship (SF64), Ghostship (SM64), 2Ship2Harkinian; Zelda64Recomp (MM, v1.2.2 macOS), perfect_dark (arm64 osx), sm64coopdx, Snap64Recomp (Pokémon Snap, mac).
- Others with Mac/Apple Silicon claims (young, mostly 2026-10, treat as experimental): griches/EternalDarknessRecomp (GC, v0.9.6 mac zip), ethannicholas/fzerogx-recomp, F0X (F-Zero X), dw1-silicon (Digimon World, Apple Silicon only), Ridge Racer Revolution recomp, Kula World, disgaea-d2-recomp (PS3), dcdecomp (Dark Cloud PS2), GT3 Revisited, pt-pc, jsrf-recomp (JSRF Xbox, macOS), burnout-revenge (X360, macOS 15+), pure-recomp (Wipeout Pure PSP), BOTWRecomp (Wii U, Metal), twilight-princess-hd-recomp, celosia (SotC PS2), Drakengard 3 Recompiled, ottsel (Jak iPad/Mac), OpenPopTB-MacOS, DefJamFFNY-recomp, Spider-Man: Edge of Time (1.0 on 2026-10-04), PS4Recomp (wie-project, macOS-first recompiler).

## Windows PC-game recomps to arm64 macOS (user supplies game exe; unrelated to owned list here)
- speedbreaker (NFS Most Wanted X360, 551★), NFSU2Recomp (TalhaMudo; NFSU2 PC → Apple Silicon, v2.2-2026.10.30), nfsmw-recomp (PC 2005), portal2-recomp (kanapitsas, Linux x86 binaries → arm64, 57★; repo has no releases), Fallout-NV-MacOS (thetheoryofR, 6★ BYO 32-bit x86 recompiler), itsdunintime104/MacRecomp (LEGO Hobbit/Marvel SH via Feral Mac ports, LEGO HP/Indy Windows; needs Ghidra export, Cg helper still needs Rosetta; DXVK on KosmicKrisp), Nancy Drew: Blackmoor decomp, TanookiStudios/decomp-buddy (setup helper), cm0102-bosman-edition.
- Not found: any macOS build of XenonRecomp/UnleashedRecomp (Linux/Windows; not verified further).

## Caveats
- "Fully playable" labels come from list sites; only release assets were verified here (names, not run). Nothing was executed. Many 2026-10 repos are AI-assisted and days old.
- Never ship/download game assets; ports load the user's installed copy.
## Key links
https://recompsoftware.com/games/ · https://recompendium.com/en · https://amiibodoctor.com/2026/10/15/all-decompilation-pc-ports-of-retro-games-listed/ · https://github.com/SubmitGame/awesome-decomp-games · https://github.com/CharlotteCross1998/awesome-game-decompilations · https://github.com/HaozheH3/awesome-rea-games/wiki · https://macnativegames.com/games/
