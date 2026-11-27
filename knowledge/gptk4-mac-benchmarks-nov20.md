# GPTK 4 / Mac benchmark search, 2026-11-20

- No direct M1 Max + GPTK 4 + CrossOver 26.3 fps result found in search (checked RU/DE/EN queries).
- Conflicting data: iphones.ru (M1 Pro, CX 26.3, GPTK 4 on macOS 27 beta) found no gain over GPTK 2 on macOS 15 (https://www.iphones.ru/iNotes/proveril-kak-rabotayut-windows-igry-na-macos-27-fps-silno-vyros-no-kakoy-cenoy). borncity and Korben report large gains (GTA V +66%, Wukong 60->80 fps) on other chips (https://borncity.com/news/game-porting-toolkit-4-gta-v-laeuft-66-schneller-auf-dem-mac/ , https://korben.info/en/game-porting-toolkit-4-windows-games-smooth-mac.html).
- M1 Max older data: CrossOver 21 gave DS3 ~60 fps 1080p high, DMC5 ~60, Witcher 3 ~50 at 1200p high (https://www.notebookcheck.com/Apple-M1-Max-32-Core-GPU-Grafikkarte-Benchmarks-und-Spezifikationen.581795.0.html , https://www.ithinkdiff.com/gaming-on-m1-max-macbook-pro-gta-v-cs-go-and-other-games-tested/). Old, not comparable.
- M3 Max GPTK 4 Metal 4: 007 First Light ~35 fps avg (28-43) (source cited in search snippet, not opened).
- Open: a same-settings M1 Max GPTK 4 test is still missing. Tildes thread (twenty games GPTK 4) is the next page to read.
- Harbor (maxweilbuchner/harbor, GPL-3.0, v0.1): Wine + D3DMetal + DXMT, drop-in bottles (https://github.com/maxweilbuchner/harbor).

## Appended 2026-11-20: tildes thread + Harbor ARCHITECTURE.md (no per-game fps found)

Sources:
- https://tildes.net/~games/1uo7/huge_leap_for_windows_mac_gaming_gptk_4_twenty_games_tested
- https://github.com/maxweilbuchner/harbor/blob/HEAD/docs/ARCHITECTURE.md

Result: neither source gives per-game fps, resolution or settings. No row can be filled from them.

Tildes thread (OP "Narry" comment, read via WebFetch summary, not verified against the raw page):
- Hardware: MacBook Pro M3 Max, 48 GB, 40 GPU cores (src: tildes URL above). Red Dead Redemption 2 tested on a "MacBook Neo" (chip/RAM not stated).
- Wrapper: "CrossOver 26". GPTK: "the upcoming Game Porting Toolkit 4" (no build stated). macOS version: not stated.
- Games listed, all with fps not stated: Black Myth: Wukong, Red Dead Redemption 2, Overwatch, 007 First Light, Starfield, Uncharted 4, The Last of Us Part II, Clair Obscur: Expedition 33, Marvel's Spider-Man 2, Monster Hunter Wilds, Star Wars Jedi: Survivor, Hellblade 2, Marvel Rivals, Street Fighter 6, Tekken 8, FNAF: Secret of the Mimic, Star Wars Battlefront II, A Plague Tale: Requiem, Resident Evil 9.
- No comment links to a source. The linked YouTube video may hold the numbers (timestamps not in the page text).

Harbor ARCHITECTURE.md:
- Targets D3DMetal 4.0b3 (later "pinned as 4.0b3-2"); CrossOver 26.3 ships D3DMetal 3.0. Base Wine: Harbor build of CodeWeavers CrossOver 26.3 sources, runtime cx26.3.0-2.
- Target macOS 26 (built with 27.2 SDK); earlier verification on macOS 27.3 beta.
- No fps figures or per-game benchmark data stored. Per-game settings are only bottle.json, per-program overrides (graphics layer, Windows version) and store-titles.json.

Open: the Tildes game list and specs come from a small-model summary; re-check the raw page before relying on it. The fps data, if any, is probably in the linked video, which was not fetched.

Setting changes: none. Bottles and game settings were not touched.
