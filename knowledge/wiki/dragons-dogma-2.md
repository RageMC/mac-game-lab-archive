---
type: game
title: Dragon's Dogma 2 (Steam 2054970) - lab FOCUS game
aliases: ["dragon's dogma 2", "dragons dogma 2", "dd2", "2054970"]
tools: ["kosmickrisp", "mullion", "notproton", "rosetta"]
games: ["dragons-dogma-2-part"]
status: partial
updated: 2026-11-12
sources: ["lab/2054970/RESEARCH.md", "knowledge/mullion-main-pipeline-archive-hang-dd2.md", "knowledge/dragons-dogma-2-2054970.md", "knowledge/d3d12-proxy-over-d3dmetal.md", "lab/2054970/APPROACHES.md", "knowledge/lab-input-keys.md", "dd2-b1-b2-atomic64-fastpath-nov08.md", "lab/2054970/SWARM.md", "dd2-visibility-raster-atomic64-locktable-nov08.md", "dd2-mullion-env-knobs-nov09.md", "dd2-benchmark-baseline-search-nov10.md", "dd2-installer-winrt-typeload-nov10.md", "memory-upkeep-nov10.md", "mods-on-mac.md", "mullion-main-ac4b287-nov10.md", "dd2-kosmickrisp-blocker-nov11.md", "dd2-lessons.md", "lab/1771300/SWARM.md"]
---
# Dragon's Dogma 2 (Steam 2054970) - lab FOCUS game

## Current
Subtopic pages (moved verbatim, sources unchanged):
- [[dragons-dogma-2-part]] - Part
- [[dragons-dogma-2-part-2]] - Part (2)
- [[dragons-dogma-2-part-3]] - Part (3)
- [[dragons-dogma-2-part-4]] - Part (4)
- [[dragons-dogma-2-part-5]] - Part (5)
- [[dragons-dogma-2-part-6]] - Part (6)
- [[dragons-dogma-2-part-7]] - Part (7)
- [[dragons-dogma-2-part-10]] - Dragon's Dogma 2: Part (10) ac4b287 A/B, queued-sweep and swarm-suggestion history (compacted 2026-11-11)
- Archived lines (WinRT installer notes, unverified swarm suggestions, duplicates, full Superseded list): [[dragons-dogma-2-part-8]], [[dragons-dogma-2-part-9]] (moved verbatim 2026-11-11)
### Performance measurements and levers
- MULLION_D3D12_THREADS_AT_ONCE=1048576: 25.0 fps vs 18.4 base. ROSETTA_ADVERTISE_AVX=off: 23.2 vs 20.8 (listed superseded below by dd2-lessons). (src: lab/2054970/APPROACHES.md) (src: dd2-lessons.md)
- Baseline launch options: ROSETTA_ADVERTISE_AVX=0 CX_GRAPHICS_BACKEND, no in-game setting changes (2026-11-10). Baseline without REFramework: 29.8 fps avg, min 0.2, p99 frame 67.4 ms, GPU 17.8 ms (run 20261110-180721). (src: lab/2054970/APPROACHES.md) (src: mods-on-mac.md)
- First 3D measurement (creator prisoner lineup, 1080p, current preset, HUD): 27.2 fps, GPU 36.8 ms = GPU-bound. Title/menus 33 fps, GPU 14.6-15.3 ms, interval 30 ms (CPU/pacing-bound). PSO compile (SM50Initialize/newRenderPipelineState) = pacing, not shader cost. (src: lab/2054970/APPROACHES.md)
- Mullion main: 30 commits since 2026-11-05, none a perf change for this case (PR #167 Metal 4 validation workaround). (src: lab/2054970/APPROACHES.md)
- Open hypotheses: H3 profile top pipelines (MULLION_DIAG=profile, 480 s, rank with bench/dd2gpu.py); H4 slow DXIL->AIR codegen (dump AIR/MSL via Mullion shader dump); F4 ~30% GPU busy between passes, 130-195 encoders/frame, merge consecutive compute encoders. (src: lab/2054970/APPROACHES.md) (src: dd2-lessons.md)
- vkd3d-proton route fails (hardware limit): no 64-bit buffer atomics on Apple Metal (KHR_shader_atomic_int64 = false). (src: dd2-kosmickrisp-blocker-nov11.md)
- macOS Game Mode: NotProton compat_run.sh stages a loader in the bundle (launch-time flag); needs fullscreen/frontmost; expected gain small since bottleneck is GPU shader/pipeline cost. (src: lab/2054970/APPROACHES.md)
- FSR3 FG toggle is stored in the game's options save, not config.ini. The 2026-11-11 test failed because of the harness (stale `game-lab.py shot` image, overlapping runs), so whether the toggle exists/is greyed out is unknown; blind option navigation without OCR proof is not allowed. (src: lab/2054970/APPROACHES.md)
- Wine tried to load its Bluetooth driver () but failed with error c00000e5 (invalid parameter). "`00 (src: lab/1771300/SWARM.md)

### Mods / tooling
- RE Engine mods use REFramework via dinput8.dll override native,builtin (2026-11-09). With REFramework: 0 fps hang; log ends after thread suspend/unlock, black window, 0 presented frames in 300 s. Hypothesis: missing openvr_api.dll/openxr_loader.dll (praydog/REFramework#1045); some Proton nightly crash reports. Next: add the two DLLs, try nightly (2026-11-10). (src: mods-on-mac.md) (src: lab/2054970/APPROACHES.md)
- Fluffy Mod Manager (PAK mods) is a Windows .NET app, untested under Wine. Vortex: nxm registry plan dry-run works; whether Vortex sees the Steam prefix vs a separate bottle is untested; only bundled plugin is game-dragons-dogma (DD1), DD2 extension must be fetched via Vortex Extensions. Retry-scan click via CGEventPostToPid had no verified effect. DD2 files: ~/Library/Application Support/Steam/steamapps/common/2054970. (src: mods-on-mac.md)
- Harness: FEX_SERVERSOCKETPATH=/tmp/wine-chroot.FEXServer.Socket for auto-sweeps; game-lab.py stop_game sends TERM, polls 25 s/20 s then SIGKILL; sweep.py SIGKILLs steam_osx only after a failed Steam start; tools/steam-overlay.py off|on <appid> [--dry] edits OverlayAppEnable (refuses while Steam runs, backs up .bak-overlay). (src: lab/2054970/APPROACHES.md)

### PC reference fps (researched 2026-11-11; not yet matched to our settings)
- ComputerBase (test 2024-03, "maximale Grafikdetails, DLSS/FSR Quality" label, 7950X3D, no game version stated): RTX 3080 FE avg 91.6 (1080p) / 79.0 (1440p) / 57.5 (4K); RX 6800 XT avg 66.4 / 59.7 / 44.4. Upscaler per card not confirmed. (src: https://www.computerbase.de/2024-03/dragons-dogma-2-benchmark-test/2/ ; knowledge/2026-11-11-benchmark-dd2.md)
- Notebookcheck (RTX 4080 / RX 7900 XT only, i9-13900K): RX 7900 XT 1440p High 82.4 avg; 4K High 67.4. (src: https://www.notebookcheck.net/Dragon-s-Dogma-2-review-Laptop-and-desktop-benchmarks.818860.0.html)
- DropReference aggregate: RTX 3080 98 (12 GB) / 90 (10 GB); RX 6800 XT 99 avg. Resolution, preset, upscaler, date not shown, so not a usable target. (src: https://dropreference.com/en/benchmarks/dragons-dogma-2)
- GameGPU: "comfortable 60 fps" tiers only (RT 1080p: RX 6800 XT / RTX 3080); Max RT and Very high, March 2024, upscaler not stated. (src: https://en.gamegpu.com/test-gpu/rpgrolevye/dragon-s-dogma-2-test-gpu-cpu)
- Mismatches: no DD2 benchmark states game version; ComputerBase upscaler per card unconfirmed; CPU differs from the M1 Max; TechSpot, Hardware Unboxed, Guru3D: no DD2 numbers found.
- Estimates only (CheckFPS, PC Game Benchmarks, FrameCoach) are in the dump, not used as targets.

- Related: [[dd2-mullion-dispatch-parts-were-the-gpu-bottleneck-v102-36]] (Mullion v102 dispatch parts, +36%). (src: https://github.com/dttdrv/mullion)
- — the Direct3D-to-Metal translation flag is ignored on Apple Silicon, so the game cannot use the Metal-based D3D implementation. "ignored on arm64 Wine: D3DM_ENABLE_METALFX" (src: lab/1771300/SWARM.md)
Overflow moved verbatim (compaction 2026-11-15):
- [[dragons-dogma-2-part-11]] - Part (11)
- [[dragons-dogma-2-part-12]] - Part (12)

## Superseded
- Full list of superseded claims moved verbatim to [[dragons-dogma-2-part-9]] (2026-11-11 compaction). Key: 2026-11-09 Mullion lock parts 4096->1048576 threads superseded the 'GPU-bound atomic64' theory; WINEMSYNC=1 rejected (no gain). (src: lab/2054970/APPROACHES.md)
- FSR3 frame generation test failed because of the harness, not the game, due to shared game lane and overlapping runs. run` calls overlapped it ("Wine already running; not launching", stray DD2 launches, game killed at sweep end)." (src: lab/2054970/APPROACHES.md) - superseded 2026-11-11 by lab/2054970/APPROACHES.md
- D3D12 3D texture creation fails (format 72, 512x512x1, 7 levels, invalid argument) (2026-11-11). Installer crashes: missing Windows.Foundation.UniversalApiContract 14.0.0.0; Wine fails to load Bluetooth driver (c00000e5). (src: lab/2054970/SWARM.md) - superseded 2026-11-12 by lab/1771300/SWARM.md

## Sources
- lab/2054970/RESEARCH.md
- knowledge/mullion-main-pipeline-archive-hang-dd2.md
- knowledge/dragons-dogma-2-2054970.md
- knowledge/d3d12-proxy-over-d3dmetal.md
- lab/2054970/APPROACHES.md
- knowledge/lab-input-keys.md
- dd2-b1-b2-atomic64-fastpath-nov08.md
- lab/2054970/SWARM.md
- dd2-visibility-raster-atomic64-locktable-nov08.md
- dd2-mullion-env-knobs-nov09.md
- dd2-benchmark-baseline-search-nov10.md
- Related: [[dd2-hot-pipeline-visibility-buffer-sw-rasterizer-atomic64-lo]]
- dd2-installer-winrt-typeload-nov10.md
- memory-upkeep-nov10.md
- mods-on-mac.md
- mullion-main-ac4b287-nov10.md
- dd2-kosmickrisp-blocker-nov11.md
- dd2-lessons.md
- lab/1771300/SWARM.md
Related: [[dragons-dogma-2-part]] [[kosmickrisp]] [[mullion]] [[notproton]] [[rosetta]]
