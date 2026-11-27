# BG3 (1086940): launcher crash root cause and bypass (2026-11-05)
- Steam's only Windows launch entry is Launcher\LariLauncher.exe (.NET + WPF + CefSharp, v4.74.51.947). Under
  NotProton FEX 41073 it dies ~60 s in: runlog shows "bgc is an invalid culture identifier" (preferences load), then
  "Platform Steam", then wine `err:seh:call_seh_handlers invalid frame ... not in stack limits`. The game exe never ran;
  the lab's "xaudio" class was a false positive from regsvr32 XAudio2_* lines.
- Fix that works: a Steam launch-option wrapper (`CX_GRAPHICS_BACKEND=dxmt /path/wrapper.sh %command%`) that swaps
  `Launcher/LariLauncher.exe` -> `bin/bg3_dx11.exe` in argv. Steam on macOS does run a non-env prefix before the compat
  tool (`<tool>/run waitforexitandrun <exe>`), so this pattern works for any game whose launcher breaks.
  Script: lab/1086940/direct-dx11.sh. Result: full 300 s run, DXMT D3D11 FL11_1, ~58 fps on the in-game EULA screen.
- D3DMetal is not available on the FEX runner (NotProton drops CX_GRAPHICS_BACKEND=d3dmetal on aarch64-unix).
- In-game Larian EULA Accept / Explicit Content Continue: window-relative 960 1005 (1920x1080).
- Perf note: on the Explicit Content screen GPU 16 ms -> frame interval 33.3 ms (vsync halves to 30).
- game-lab.py bug fixed same day: set_launch_option stopped at a nested "cloud" brace, so accounts with cloud data never
  got launch options (test: game-lab-launchopt-nested).
Sources: pcgamer.com/baldurs-gate-3-disable-launcher, codeweavers.com/compatibility/crossover/tips/baldurs-gate-3/launching-the-steam-version-gog-and-others-similar-on-mac, gamingonlinux.com/profiles/3712/comments/page=6
