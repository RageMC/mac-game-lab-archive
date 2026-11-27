# New Mac Wine/launcher projects found 2026-11-20

Sources are the GitHub repos listed in SOURCES.md (added 2026-11-20).

- Mafia (2002) runs at about 60 fps on M1 with Mach9 plus a d3d8.dll frame-limit proxy and a vblank helper. Source: https://github.com/vrizo/mafia-mac-kit . Mach9 is the athei engine: https://github.com/athei/mach9 (D3D9 on Metal, Wine built in).
- Crucible (ShrugalVinod) uses DXVK on macOS through Rosetta 2 and reads Wine output to diagnose crashes: https://github.com/ShrugalVinod/Crucible
- WYNIX claims D3DMetal 4 (GPTK 4) plus MetalFX for DLSS. Unverified: unsure until tested. https://github.com/yoske7062/wynix . Note: the 2026-11-20 M1-class GPTK 4 gain note found no gain on M1 (iphones.ru), so test this claim before believing it.
- M2WGame reports a 64-bit Unity game at 60 fps on M1 Pro, early alpha: https://github.com/ryanle1203/m2wgame

Open: the mafia-mac-kit fps claim is for the Russian GOG build only (per its README).
