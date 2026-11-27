# Tower of Fantasy (2064650) on NotProton/FEX - 2026-11-01

- Web: no AppleGamingWiki or ProtonDB entry found. Sources: Gamer Journalist (no native Mac version), MuMu Player (Apple Silicon emulator listing, not Wine).
- Lab run 03:45 and 03:51: `wine_started: false`. Steam's launcher helper exited 0 and the game never started. Screenshot shows the game's EULA dialog (Accept/Cancel), not a launch failure.
- Gotcha: a finished install still shows Steam `StateFlags 4`. Check the appmanifest before blaming the runner.
- Next: after the user accepts the EULA, rerun `game-lab.py run 2064650 300` and measure FPS on the title screen.
