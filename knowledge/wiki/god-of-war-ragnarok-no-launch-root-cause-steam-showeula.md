---
type: concept
title: God of War Ragnarok no-launch root cause (Steam ShowEula)
aliases: ["god of war ragnarok no-launch root cause (steam showeula)"]
tools: ["crossover", "d3dmetal", "notproton", "rosetta"]
games: []
status: unknown
origin: fileback
updated: 2026-11-13
sources: ["https://community.pcgamingwiki.com/files/file/3214-god-of-war-ragnarök-f16c-patch", "https://github.com/Open-Wine-Components/umu-protonfixes/blob/master/gamefixes-steam/2322010.py", "https://moontheripper.github.io/RipperMoonKit/docs/gowr.md", "https://www.applegamingwiki.com/wiki/God_of_War_Ragnarök,"]
---
# God of War Ragnarok no-launch root cause (Steam ShowEula)

## Current
- Steam console_log: `LaunchApp waiting for user response to ShowEula` on both lab runs (17:04, 17:15 Nov 12); no notproton run followed. game-lab.py only checked ShowLaunchOption, so every Steam-EULA game was filed "no-launch, cause unknown" (KCD2 hit the same on 11-11 and was fixed by hand). (src: query 2026-11-13)
- Fix: game-lab.py steam_waiting() + run-loop OCR Accept (claim_dialog_step reuse), launch_tail adds console_log app lines, no_launch_cause "eula". Test tests/game-lab-showeula-test.sh. (src: query 2026-11-13)
- New per-game file lab/<appid>/launch-env (KEY=VALUE per line) -> Steam LaunchOptions on each run's Steam restart (launch_env_tokens). GoWR: SteamDeck=1 (src: https://github.com/Open-Wine-Components/umu-protonfixes/blob/master/gamefixes-steam/2322010.py). (src: query 2026-11-13)
- Install script: installscript.vdf "PlayStation SDK 2.50" runs install_pspc_sdk_runtime.bat quiet -> msiexec PsPcSdkRuntimeManager.msi + PsPcSdkRuntimeInstaller.msi (514 MB). (src: query 2026-11-13)
- GPTK guide args for GoWR: -dxSkipDriverVersionCheck -disableNvStreamline -disablePSPCSteam -novalidation; GameInput.dll delay-load stub needed on GPTK3 Wine (0xc06d007e) (src: https://moontheripper.github.io/RipperMoonKit/docs/gowr.md). CrossOver 27.0.0.41073 ships builtin gameinput.dll exporting GameInputCreate (checked with llvm-objdump). (src: query 2026-11-13)
- AppleGamingWiki: CrossOver "Perfect" with the PCGamingWiki F16C patch; CrossOver 24.0.5 M1 Pro 1080p Medium 20-30 fps; CrossOver 25.1.1 M3 Pro verified (src: https://www.applegamingwiki.com/wiki/God_of_War_Ragnarök, https://community.pcgamingwiki.com/files/file/3214-god-of-war-ragnarök-f16c-patch). Our Rosetta tool defaults ROSETTA_ADVERTISE_AVX=1. (src: query 2026-11-13)

## Superseded
- (none yet)

## Sources
- https://community.pcgamingwiki.com/files/file/3214-god-of-war-ragnarök-f16c-patch
- https://github.com/Open-Wine-Components/umu-protonfixes/blob/master/gamefixes-steam/2322010.py
- https://moontheripper.github.io/RipperMoonKit/docs/gowr.md
- https://www.applegamingwiki.com/wiki/God_of_War_Ragnarök,
Related: [[crossover]] [[d3dmetal]] [[notproton]] [[rosetta]]
