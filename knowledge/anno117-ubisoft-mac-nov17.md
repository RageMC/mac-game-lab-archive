# Anno 117 + Ubisoft Connect on Mac (2026-11-17)
Sources: https://github.com/maxhenkentech/anno117-mac-crossover/issues/5 , https://github.com/abduzeedo/mapc-engine/pull/43
- Anno 117 (appid 1792618285 per reporter) runs on CX Preview 20261015 + GPTK4 b3 / NotProton using a community amd_ags_x64 shim (maxhenkentech/anno117-mac-crossover, v0.2.2-beta) that redirects composition swapchains.
- Problem A "Failed to initialize NVIDIA Streamline SDK, error 8 / -2001", no NVIDIA popup: fixed by env D3DM_ENABLE_METALFX=1 (NotProton: ~/Library/Application Support/notproton/defaults-rosetta). Not by DisableStreamlineSDK=true (that leads to ResizeTarget 0x80004005 + AV in amd_ags).
- Problem B crash ~3 s after black fullscreen switch (AV at amd_ags_x64+0x1aaf): cause = Ubisoft cloud saves/existing savegames. Fix: disable cloud sync in Ubisoft Connect (on NotProton while popup shows), back up and delete bottle/Program Files (x86)/Ubisoft/Ubisoft Game Launcher/savegames.
- Stretch after in-game res change: bottle High Resolution Mode; lowering macOS display res first is the only partial fix (maybe Wine SwitchResX issue).
- MaPC PR #43: Ubisoft Connect (upc.exe, Chromium) white window under CX-based engine fixed with --disable-gpu --disable-gpu-compositing --in-process-gpu (same trick as Steam/Social Club/EA app). Under Wine Staging+DXVK upc.exe spun 100% CPU. Unverified end-to-end by author.
- Open: is D3DM_ENABLE_METALFX=1 generally needed for any Streamline-using game (Streamline init failure)? Lab ideas: add upc.exe flags wrapper + env to overlay for Ubisoft titles.
