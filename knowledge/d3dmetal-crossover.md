# D3DMetal, GPTK and CrossOver (updated 2026-10-28)
Apple's D3DMetal (Game Porting Toolkit) DX11/12-to-Metal layer and CodeWeavers CrossOver (stable 26.x, Preview 27) that bundle Wine, D3DMetal, DXMT, MoltenVK.

## Current state
- CrossOver stable: 26.0.0 (2026-02-10, Wine 11, ntsync), 26.1.0 (04-09; Unity mouse fix, Death Stranding 2 workaround, Battle.net fix), 26.2.0 (06-09; Helldivers 2), 26.3.0 (07-21; Diablo IV, Epic launcher downloads, GOG Galaxy). Changelog tops at 26.3.0. 26.0 listed macOS fixes for Helldivers 2, KCD2, Clair Obscur, AoE IV, Darktide, God of War Ragnarok, Starfield, FF7 Rebirth, CoH3, Silent Hill f, Outer Worlds 2 etc. Read only first ~100k of ~144k chars of changelog.
- CrossOver 27: Apple Silicon only (AppleInsider 2026-06-11); "What's in/out" blog 2026-06-11; first native Apple Silicon test build 2026-07-31 (blog "right to bear ARM64"). Sources conflict on whether 27 shipped; one report: early 2027. Stable 26.3 = last confirmed.
- Installed: CrossOver Preview 20261015 (bundles D3DMetal 4.0b3 per PlistBuddy; DXMT v0.80-279-g8f06be3; NotProton 1.1.8 added support for this build). NotProton runner = crossover-27.0.0.41073-fex. No newer Preview found; Preview Center (https://www.codeweavers.com/preview) needs user's login: user must check.
- GPTK 4: beta needs macOS 27 (reports 2026-07/10), no final; Gcenx/game-porting-toolkit builds; ithinkdiff headline: GTA V +66% perf with GPTK 4. Stable 26.3 ships D3DMetal 3.0.
- Rosetta end is approaching (AppleInsider 07-31 headline); first native ARM64 CrossOver Preview build in testing then.
- Wine 11.20 (2026-10-16) no winemac changes; 11.19 Linux Wayland; FEX-2610 (10-07) AVX-VNNI.

## Known bugs and fixes
- UE5.6 games (Satisfactory) in `-dx12` crash at startup on D3DMetal 3.0 (stable 26.3); fine on Preview 4.0b3 and NotProton. For 26.3: webmonarch/crossover-dx12-fix swap (README names D3DMetal 4.0 beta 2) or DXMT `-dx11` (see dxmt.md bug #230).
- GTA V Enhanced story mode: stable 25/26 fail (ERR_GFX_D3D_NOD3D12); works on Preview 20260717/20260821 with D3DMetal.
- Overwatch 2: hang on M1 Pro with CX 26.0 + D3DMetal; CX 27 DB3 + GPTK 4: text input fields broken.
- Spider-Man 2: T-pose fixed on 26.3 / D3DMetal 3 via MacGameFix; volumetric fog black blocks need D3DMetal 4.
- RDR2: use ESync, not MSync (MSync leaks RAM, stutters). Palworld: D3DMetal + MSync.
- Missing GStreamer codecs in stock CrossOver cause black/stuck video (DMC3, Dynasty Warriors Origins); fixed per game by MacGameFix proxy DLLs.
- Enshrouded on stock CX: CodeWeavers "Installs, Will Not Run" (26.2.0); patched MoltenVK needed.
- FSR4 hook depends on this stack: see upscaling-fsr4.md.

## Local setup
- ~/mvk-perf-install.sh handles CX 26.3 lib64/ and Preview lib/{x86_64,aarch64}/, rebuilds FSR4 D3DMetal copy after CrossOver updates; LaunchAgent local.mvk-perf-reapply (WatchPaths + 30 min).
- Env LaunchAgents: local.game-env -> ~/game-env.sh (DEVELOPER_DIR, D3DMETAL_FRAMEWORK_PATH, D3DM_ENABLE_METALFX=1, FSR4_*); local.sdl-joystick-mfi-off (SDL_JOYSTICK_MFI=0 fixes double controller input).
- Scratch bottles under ~/dxmt230/scratch (CX_BOTTLE_PATH) for tests; CX bottle "Everything" holds Steam-in-CrossOver games.
- Wine test: FEX: runner/CrossOver/lib/wine/aarch64-unix/wine.app/Contents/MacOS/wine + WINESERVER=bin/wineserver-arm64; Rosetta: `arch -x86_64 runner/CrossOver/lib/wine/x86_64-unix/wine` + wineserver-x86. Never test in the Enshrouded prefix while game runs.

## Open questions
- Newer Preview than 20261015? CrossOver 27 stable date? Final GPTK 4? Does CX 26.3 vs Preview differ for owned games (Preview/NotProton columns unverified)?
- #263 scroll wheel: Wine winemac `UsePreciseScrolling=n` untested (see notproton.md).

## Key links
https://www.codeweavers.com/crossover/changelog stable changelog
https://www.codeweavers.com/blog/mjohnson/2026/06/11/whats-in-and-whats-out-for-crossover-27 CX27 plans
https://www.codeweavers.com/blog/mjohnson/2026/7/31/crossover-preview-the-right-to-bear-arm64-on-mac ARM64 Preview
https://appleinsider.com/articles/26/06/11/crossover-a-windows-to-mac-gaming-tool-goes-apple-silicon-only CX27 Apple Silicon only
https://github.com/webmonarch/crossover-dx12-fix D3DMetal swap for 26.x
https://github.com/Gcenx/game-porting-toolkit/releases GPTK builds
https://www.mactech.com/2026/07/16/apples-game-porting-toolkit-4-beta-makes-the-mac-a-more-viable-gaming-platform GPTK 4 beta
https://codeweavers.helpjuice.com/en_US/anti-cheat anti-cheat policy

Probe results (HDR10 colour space, D3D12 vtable writability, Metro Redux FSR fix): d3dmetal-probes-oct29.md
