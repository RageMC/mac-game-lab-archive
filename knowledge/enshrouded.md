# Enshrouded on Mac (updated 2026-10-28)
Steam appid 1203620, Holistic Engine (Keen Games), Vulkan path used under Wine; the user's primary test game (M1 Max 64 GB, macOS 27) via NotProton + CrossOver Preview with patched MoltenVK.

## Current state
- Game 1.0 launched 2026-10-15; hotfixes 1.0.0.1-1.0.0.3 (10-15..10-21) general crash fixes, nothing Vulkan/Mac; installed 1.0.0.3 (build 26082781). First load converts old saves; first launch compiles shaders (looks like a hang). No hotfix after 1.0.0.3 found.
- CodeWeavers rating: "Installs, Will Not Run" (26.2.0). Works only with patched MoltenVK in Preview/NotProton. No official Mac 1.0 reports found (r/macgaming, AppleGamingWiki, ProtonDB searches empty).
- Perf: GPU-bound ~18 ms/cmdbuf. Baselines: ~/src/perf-run1-cap512.log 25-28 FPS (22 ms), perf-run2-cap128.log 28-32 FPS (17.8 ms). Peer numbers (M5 Pro, not this Mac): nivogli Wine+FEX+patched MVK 56.6 FPS vs KosmicKrisp 22.6; CX+patches 40 -> 77; enshrouded-mac-perfmod claims 39.0 vs 22.5 on M5/CX Preview 27 (precise-math patch, already in our tree as 3bf6ffe6).
- enshrouded-mac-perfmod (djnunocunhadev) v1.0.1 (2026-10-23): installer for CrossOver 26.3 (MoltenVK path lib64/); not needed here (own installer). Issue #2 M5 Pro patches (watch).
- Local MoltenVK = nivogli enshrouded-v19 @96793f1d + fixes (see moltenvk.md): Ultra Dynamic GI crash (3072-wide 3D atlas > Metal 2048 limit) fixed; swapchain-at-lower-res recreate loop in Wine virtual desktop fixed; indirect-draw caps (C4, MAX_DRAWS=128) with recovery on reused cmd buffers; tess scratch sized from reflection (Blueprints menu had 28 GB scratch OOM per #2892).

## Known bugs and fixes
- Ultra GI crash: FL (clamp). Display tab crash "SmallDynamicArray is out of elements 64" (92 monitor resolutions): fixed with Wine virtual desktop 1920x1080 in prefix user.reg.
- HDR off (local_settings.json). Graphics settings must not be changed (user instruction).
- Primitive-restart warning (11x/session) and "Could not allocate 513,802,240 bytes" at startup are harmless.
- Other reported: "Failed to allocate download buffer memory"; VK_ERROR_DEVICE_LOST at High on low RAM; Metal HUD hang (listed as research items in HANDOFF-overnight.md). Missing/black textures suspected from #2873 (merged). Flicker risk from C2/#2891 barrier changes.
- MoltenVK #2840 (shader compile crash) fixed; #2841 (Enshrouded cost) covered by nivogli branch.

## Local setup
- Prefix: ~/Library/Application Support/Steam/steamapps/compatdata/1203620/pfx. Game log: ~/Library/Application Support/Steam/steamapps/common/Enshrouded/enshrouded.log (+backup/, crash_dumps/). MoltenVK stderr: ~/Library/Application Support/notproton/launchers/1203620/notproton-wine.log ([mvk-perf], [mvk-warn]). NotProton log .../compatdata/1203620/notproton-run.log.
- Runner notproton-fex-41073 (FEX CrossOver + DXMT); NotProton 1.2.1 reduced-x87 default applies.
- Deploy/rollback MoltenVK: see moltenvk.md (`~/mvk-perf-install.sh`, `--restore`; prev dylibs in ~/src).
- Perf logging env on via launchctl (turn off after normal session).
- Env must go through LaunchAgents (NotProton 1.2.1 drops launch-option env); e.g. MVK_PERF_OPTIMIZE_PRECISE_MATH=0 for A/B needs launchctl setenv.

## Open questions
- User play tests (~5 min per build since 10-27) never reported: flicker/black textures/crash/Blueprints menu memory/FPS with MVK_CONFIG_USE_RESIDENCY_SETS=0 vs 1, MVK_PERF_OPTIMIZE_PRECISE_MATH 0 vs 1.
- athei Wine A/B (wine-builds-kosmickrisp.md). HDR on KosmicKrisp.
- Any Enshrouded 1.0 Mac-specific regressions.

## Key links
https://github.com/KhronosGroup/MoltenVK/issues/2841 Enshrouded perf thread
https://github.com/nivogli/MoltenVK/commits/enshrouded-v19 base fork
https://github.com/djnunocunhadev/enshrouded-mac-perfmod perf mod repo
https://enshrouded.com/en-US/news/category/hot-fixes official hotfixes
https://www.codeweavers.com/compatibility/crossover/enshrouded CodeWeavers rating
https://macgamingdb.app/games/1203620 MacGamingDB page
