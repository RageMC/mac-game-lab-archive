# New finds, 2026-11-20 round

- **Kelter** (github.com/blankfourdigits/Kelter, GPLv3): free front end. Installs Wine and the Windows Steam client, downloads prebuilt Wine/graphics layers from a config file (versions and checksums listed). Status 0.1: Steam, library and DX9-11 work; DX12 does not. Source: https://github.com/blankfourdigits/Kelter
- **DOOM (2016) GOG launcher** (github.com/truwa/doom2016-launcher): Wine plus KosmicKrisp on macOS 26+ (needs Metal 4). Ships notarized. Claims an M5 Pro / M4 performance video (https://youtu.be/xcSXmYcd-Fg, not checked). Source: https://github.com/truwa/doom2016-launcher . Older threads say Doom 2016 needed a MoltenVK fork under CrossOver 26.1 (M1 Max ~60 fps claim, MacGamingDB) (https://forums.macrumors.com/threads/doom-2016-or-doom-eternal-on-m1-macs-via-crossover.2276856).
- **MetalVR** (github.com/metalsharp/MetalVR): OpenXR runtime for Mac that takes Mullion's D3D output to a headset. Rift CV1 tested on hardware. Source: https://github.com/metalsharp/MetalVR
- **Lookalike warning**: github.com/representational-clupeidfish698/mullion copies Mullion's name with a download-the-release README. Treat as untrusted; the real project is github.com/dttdrv/mullion.
- Search-result noise, 2026-11-20: CodeWeavers forum reports that the GPTK 4.0 beta D3DMetal swap fixed a 007 First Light startup crash, with Denuvo still a blocker (https://www.codeweavers.com/compatibility/crossover/forum/007-first-light?msg=353253). Unverified user report.

Open questions: does KosmicKrisp run DOOM 2016 at a fair fps on macOS 26 (launcher claim vs benchmark)? Does Kelter's DXMT build differ from CrossOver's?
