# Dragon's Dogma 2 (2054970): reusable lessons, closed 2026-11-11

Status: lab research on DD2 is CLOSED, but the game is NOT at the "perfect" definition (see the fps table in lab/2054970/APPROACHES.md). Each item is tagged GENERIC (try on every DX12 / RE Engine / Mullion game) or DD2-ONLY. Tags on the lines below are the rule; `game-lab.py run` copies the GENERIC lines into lab/<appid>/GENERIC-FIRST.md when a game starts for the first time.

## Works / keep as the default DD2 launch setup
- GENERIC: Route = DX12 via Mullion (CX_GRAPHICS_BACKEND=dxmt, "Mullion D3D12 route", tool notproton-mullion-rosetta-41073). Best stable route measured; v103-lab GPU parts on (default). (src: lab/2054970/APPROACHES.md, 2026-11-10 A/B rows)
- GENERIC: Local AI fully off during game runs (game-lab.py pause_local_ai). Runs overlapping an unattended sweep make fps and screenshots invalid. (src: APPROACHES.md 2026-11-11 13:50)
- GENERIC: Never launch a game while another sweep or lab task holds the game lane; one run per lane G. (src: APPROACHES.md 2026-11-11 13:50)
- GENERIC: Changing the tool (Mullion vs D3DMetal) forces a full shader recompile: the first run takes 5-10 min. Use scene_timeout >= 1500 s. (src: APPROACHES.md, 2026-11-10 A/B note)
- GENERIC: steam_ensure restarts a logged-off or not-running Steam before a launch; a half-quit Steam was the cause of DD2's no-launch on 2026-11-08. (src: logs/system-context.md 2026-11-08 10:55)
- DD2-ONLY: Save safety: only ever use New Game on an EMPTY slot. Slot 1 (data001Slot.bin) is the user's save, never touched. (src: APPROACHES.md, 1b row)

## Ruled out (do not retry without a new reason)
- GENERIC: KosmicKrisp route (DX12 -> vkd3d-proton -> KosmicKrisp). Hard blocker: vkd3d-proton requires shaderBufferInt64Atomics for AtomicInt64OnDescriptorHeapResourceSupported; KK has no int64 atomics and Apple7 Metal has none. Spoofing the cap aborts the game in ~60-90 s. Only fix: lock-based int64 atomic emulation in Mesa's KK (not upstream). (src: knowledge/dd2-kosmickrisp-blocker-nov11.md; vkd3d-proton device.c:9521)
- GENERIC: Env-only A/Bs at the menu/title scene: WINEMSYNC, METAL4=0, METAL3_EVENT_WAIT=0, D3DM_SUPPORT_DXR, DXMT_ENABLE_NVEXT, MVK_CONFIG_USE_METAL_PRIVATE_API, PIPELINE_ARCHIVE=1 (stalls in shader compile), ComputeQueuePairing (25.4 vs 25.7 fps). All inside the ~2 fps noise floor; the apparent 32.8 vs 20.3 "wins" were menu-scene artefacts and were not confirmed. (src: APPROACHES.md 2026-11-09 to 2026-11-11 sweep rows)
- GENERIC: Per-shader native Metal replacement. Per-pass profile (frame 4896): top identifiable pass 6.1% of GPU time, the old bottleneck shader 054f6c09 is 5.9% at most; the top 10 passes are a long tail of ~100-pipeline passes at ~0.04 ms each. Replacing 1-3 shaders cannot pay off. No replace-by-hash hook was built. (src: APPROACHES.md 2026-11-11 final push 3/3)
- DD2-ONLY: REFramework mod loader hangs at "IntegrityCheckBypass: Scanning DD2" (black window). Do not pursue any anti-tamper bypass. (src: APPROACHES.md 2026-11-10 18:00)
- DD2-ONLY: ROSETTA_ADVERTISE_AVX=off looked +12% (23.2 vs 20.8) in one sweep; never confirmed in gameplay. Treat as unproven.

## Open (not done, the user decides)
- GENERIC: FSR 3 frame generation (built-in, Mullion route): NOT measured. Runs 13:36 and 14:00 got no Options screen (stale screenshot, sweep clash). Needs one clean run with clicks while the user is away, and a screenshot that moves. Frame gen is not the same benchmark setting unless the reference also used it. (src: APPROACHES.md 2026-11-11 13:50; done/20261111-1400-rush-lab-dd2-fsr3-retry.md)
- GENERIC: Upscalers on Mac (FSR4 native macOS): see knowledge/upscalers-on-mac.md and knowledge/upscaling-fsr4.md. Not tested on DD2.
- DD2-ONLY: Gameplay fps vs benchmark (47-49 fps at ComputerBase 1080p max, FSR Q, RT off). Best gameplay measurement: 27.2 fps (creator prisoner lineup, GPU-bound 36.8 ms). Menu runs of 57-59 fps are menu-only and unexplained. (src: APPROACHES.md 2026-11-10 first in-game measurement; ComputerBase settings from the DD2 benchmark row)

## Tools and patches to keep (never delete)
- GENERIC: lab/2054970 sweeps and sweep-close flow (tools/sweep.py, tools/sweep-close.py). OCR-gated clicks; never Player's save.
- GENERIC: game-lab.py shot deletes the old file first and waits for a newer one (fixed 2026-11-11).
- GENERIC: tools/steam-overlay.py off|on <appid> (OverlayAppEnable in localconfig.vdf, refuses while Steam runs, .bak-overlay backup).
- DD2-ONLY: Mullion patch set and runners (notproton-mullion-*). Keep the copies; overlay in knowledge/notproton-overlay.json.
- DD2-ONLY: DD2 config backups: lab/2054970/fg-backups/ (config.ini, win64_save/). Verified identical after the FSR3 attempt.
