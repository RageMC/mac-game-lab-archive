# GPTK 4 on M1-class chips (2026-11-20)
- iphones.ru test (RDR2, M1 Pro, CrossOver 26.3, macOS 27 beta + GPTK 4): no fps gain vs macOS 15 + GPTK 2 (~20 fps High); some scenes ~2 fps lower. Lighting glitches gone; long-session RAM-leak slowdown gone. Author expects gains only on M3+/M4/M5. (src: https://www.iphones.ru/iNotes/proveril-kak-rabotayut-windows-igry-na-macos-27-fps-silno-vyros-no-kakoy-cenoy)
- Conflicts with +66% GTA V / Wukong 60->80 fps reports (src: borncity.com GPTK4 article, chip unverified). Likely chip-dependent. Single-source for M1; unsure.
- Implication for M1 Max: don't expect fps from GPTK4 alone; D3DMetal swap tests on M1 Max still needed to confirm.
- macOS 28 keeps Rosetta only for older unmaintained games (src: https://forums.macrumors.com/threads/macos-28-and-rosetta-2-rosetta-functionality-will-be-available-only-for-certain-older-unmaintained-games.2485450/).
