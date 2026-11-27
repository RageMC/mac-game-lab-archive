
- 2026-11-11 20:50 auto-sweep queued: STACKED test of DXMT_SHADER_CACHE=0; WINEMSYNC=0; WINEPREFIX=~/.wine-game2) (auto-20261111-205017.json; results in SWEEP-*.md)

- 2026-11-11 20:52 auto-sweep queued: STACKED test of DXMT_SHADER_CACHE=1; DXMT_ENABLE_NVEXT=1; DXMT_SHADER_CACHE=0; D3DM_ENABLE_METALFX=1; D3DM_VENDOR_ID=4318; D3DM_DEVICE_ID=10370; WINEMSYNC=1 (auto-20261111-205245.json; results in SWEEP-*.md)

- 2026-11-11 21:20 auto-sweep queued: STACKED test of D3DM_SUPPORT_DXR=0; D3DM_ENABLE_METALFX=0; CX_GRAPHICS_BACKEND=dxmt (auto-20261111-212021.json; results in SWEEP-*.md)

- 2026-11-11 21:51 auto-sweep queued: STACKED test of WINEMSYNC=1); D3DM_ENABLE_METALFX=1 D3DM_VENDOR_ID=4318 D3DM_DEVICE_ID=10370) (auto-20261111-215153.json; results in SWEEP-*.md)

- 2026-11-11 22:20 auto-sweep queued: STACKED test of D3DM_NO_WINDOW=1 (auto-20261111-222021.json; results in SWEEP-*.md)

- 2026-11-11 22:50 auto-sweep queued: STACKED test of ROSETTA_ADVERTISE_AVX=1 (auto-20261111-225050.json; results in SWEEP-*.md)

- 2026-11-11 22:51 auto-sweep queued: STACKED test of ROSETTA_ADVERTISE_AVX=1 (auto-20261111-225108.json; results in SWEEP-*.md)

- 2026-11-11 23:23 auto-sweep queued: STACKED test of FEX_TSOENABLED=1; MULLION_AIRCONV_SKIP=cbuffer-bounds (auto-20261111-232302.json; results in SWEEP-*.md)

- 2026-11-11 23:26 auto-sweep queued: STACKED test of FEX_TSOENABLED=0 (auto-20261111-232633.json; results in SWEEP-*.md)

- 2026-11-11 23:50 auto-sweep queued: STACKED test of D3DM_VENDOR_ID=0x10DE (auto-20261111-235043.json; results in SWEEP-*.md)

- 2026-11-11 23:55 run 234344: no-launch, Steam shows Kingdom Come EULA dialog (Accept at ~1055,877 in 1920x1080 shot; Steam window). Click refused (user at Mac). Next run when user away: gclick/click Accept, log to lab/AGREEMENTS.md, then run 1771300 300. Also: steam restarted without login flag ("logged_on False") but dialog shows <private> signed in.

- 2026-11-12 00:51 auto-sweep queued: STACKED test of DXMT_METALFX_SPATIAL_SWAPCHAIN=1 (auto-20261112-005144.json; results in SWEEP-*.md)

- 2026-11-12 00:52 auto-sweep queued: STACKED test of MVK_CONFIG_USE_METAL_ARGUMENT_BUFFERS=1; DXMT_METALFX_SPATIAL_SWAPCHAIN=1 (auto-20261112-005234.json; results in SWEEP-*.md)

- 2026-11-12 02:22 auto-sweep queued: STACKED test of WINEMSYNC_QLIMIT=50 (auto-20261112-022202.json; results in SWEEP-*.md)
- 2026-11-12 03:15 KCD2: EULA accepted (see AGREEMENTS.md). Gotcha: game-lab.py click takes GLOBAL points; Lab Screen shot pixel (x,y) -> (x-1920,y-1080). Running 1771300 300 next.
- 2026-11-12 03:30 KCD2 runs 031518/032202: Steam EULA accepted; game launches under D3D12/D3DMetal (Rosetta tool) and renders at vsync-capped 30 fps (GPU 1.6 ms) but sits on Plaion in-game EULA (E=Accept). lab/1771300/ingame-keys (60 e, 90 e) was deferred ('no game window' x10, 'user present' x7). Next: rerun 'run 1771300 300' when the Mac is idle; after E, stack untried fixes and measure real gameplay fps.

- 2026-11-12 04:53 auto-sweep queued: STACKED test of D3DM_VENDOR_ID=4098 D3DM_DEVICE_ID=29631; D3DM_ENABLE_METALFX=1) (auto-20261112-045319.json; results in SWEEP-*.md)

- 2026-11-12 05:53 auto-sweep queued: STACKED test of DXVK_STATE_CACHE=1 (auto-20261112-055347.json; results in SWEEP-*.md)

- 2026-11-12 07:55 auto-sweep queued: STACKED test of MVK_CONFIG_SHOULD_MAXIMIZE_CONCURRENT_COMPILATION=1; MVK_CONFIG_FAST_MATH_ENABLED=1; MVK_CONFIG_SHADER_COMPRESSION_ALGORITHM=1; MVK_CONFIG_PREFILL_METAL_COMMAND_BUFFERS=1 (auto-20261112-075549.json; results in SWEEP-*.md)

- 2026-11-12 07:56 auto-sweep queued: STACKED test of MVK_CONFIG_SHOULD_MAXIMIZE_CONCURRENT_COMPILATION=1; MVK_CONFIG_FAST_MATH_ENABLED=1; MVK_CONFIG_METAL_COMPILE_TIMEOUT=5000000000; MVK_CONFIG_SHADER_COMPRESSION_ALGORITHM=1; MVK_CONFIG_PREFILL_METAL_COMMAND_BUFFERS=1 (auto-20261112-075658.json; results in SWEEP-*.md)
- 2026-11-12 10:25 run 101746: same as 032202. Launches under D3D12/D3DMetal (Rosetta), 24.7 fps avg (vsync-ish, GPU 1.27 ms), sits on Plaion in-game EULA (E=Accept visible on shot-04). ingame-keys deferred again: 'no game window' x10 (guard tracks no game window though frames are presented) + 'user present' x7 (user idle min 11 s). Next: (1) fix why game_windows_seen=0 (gkey needs a window/pid), (2) rerun when user away so gkey e passes. Then stack untried fixes on real gameplay.

## 2026-11-12 10:45 oversee: "no game window" cause (likely) + fix
- Runs 032202 and 101746 deferred every E press as "key: no game window" although the game rendered on the Lab Screen.
  The guard only listed lab windows at CG layer 0..30; winemac raises an active fullscreen window on captured displays to
  CGShieldingWindowLevel()+1 (cocoa_window.m minimumLevelForActive). Fix: labguard.js accepts any layer for lab
  processes (logs `lab-window-high-layer`), post-key.sh has a last any-layer pass for *.exe owners, and the key step falls
  back to a *.exe window at the Lab Screen centre and writes lab/1771300/window-diag-*.json once per run.
  Unverified in a live run: the next run must show either key presses or the window-diag file with the real layer.
- 2026-11-12 oversee: parked sweeps auto-20261112-075549/075658 (only MVK_CONFIG_* keys; KCD2 runs D3DMetal, no MoltenVK in the path). research-to-sweep.py now drops keys the game's backend never reads.

- 2026-11-12 11:31 auto-sweep queued: STACKED test of WINEMSYNC=0 WINEESYNC=0; D3DM_VENDOR_ID=0x106b D3DM_DEVICE_DESCRIPTION=Apple (auto-20261112-113139.json; results in SWEEP-*.md)

- 2026-11-12 12:06 auto-sweep queued: STACKED test of MVK_CONFIG_PERFORMANCE_TRACKING=1 (auto-20261112-120637.json; results in SWEEP-*.md)

- 2026-11-12 13:07 auto-sweep queued: STACKED test of MVK_CONFIG_PREFILL_METAL_COMMAND_BUFFERS=0; WINEESYNC=1 (auto-20261112-130737.json; results in SWEEP-*.md)
- 2026-11-12 14:02 (supervisor) MAIN MENU REACHED. The screen the lab called "EULA" at 13:58 was Plaion's optional Marketing Telemetry consent: denied with Esc (post-key.sh 53 -960 -540, delivered via HID to KingdomCome.exe; the window-layer fix works). Main menu at ~29.7 fps, GPU 14 ms, frame interval 33.6 ms (looks like a 30 fps cap: check the in-game framerate limit / vsync before any perf sweep). PROBLEM: KCD2 also put a fullscreen window (layer shielding+1) over the user's MAIN display (window 59472 at 0,0), not just the Lab Screen: fix before the next unattended run (force windowed/borderless on the Lab Screen via its user.cfg / r_Fullscreen=0, or display pinning). Next: New Game only on an empty slot, measure gameplay fps.

- 2026-11-12 14:17 rush follow-up (NOT executed: Wine running). A CrossOver wineserver for the user's "Everything" bottle (Vortex, pid 60260) is up, so per rule no KCD2 prefix edits and no launch this run. Read-only findings: (1) game dir is steamapps/common/1771300 (system.cfg there, no user.cfg yet); profile attributes.xml has vsync=1, fps=0, no fullscreen key. Plan: create common/1771300/user.cfg with r_Fullscreen=0, r_FullscreenWindow=1 (borderless; fall back to r_Width/r_Height + window pos on Lab Screen via CGWindowList check), and set vsync=0 in attributes.xml (vsync=1 is the likely 30 fps cap; also check whether the Lab Screen refresh is 30 Hz). (2) Verify with CGWindowList: no KingdomCome.exe window onscreen on the main display. (3) New Game only on an empty slot (saves dir currently empty), measure gameplay fps. Then re-queue the .held KCD2 sweeps (auto-20261112-045319/113139/120637/130737).

## 2026-11-12 20:50 rush follow-up executed (runs 204850 and ~205500)
- (2) 30 fps cap SOLVED: attributes.xml vsync=1 -> 0 (+ common/1771300/user.cfg r_Fullscreen=0, r_FullscreenWindow=1, r_Vsync=0, sys_MaxFPS=0; res_fs 2 -> 0). Menu now 231-234 fps, GPU 1.55 ms, p99 frame 16.7 ms. Backup: lab/1771300/bak/attributes.xml.20261112. res_x/y kept 1920x1080 (1600x900 test changed nothing for window placement).
- (1) NOT solved: even windowed, the guard logs a second KingdomCome.exe window (layer 2147483628/9, 1920x1080 at 0,0 on the MAIN display) for the whole run (on_main_ms 224-383 s, labguard 'move-miss'/'move-slow'). The titled window does move to the Lab Screen. This extra window is a winemac per-display surface, not the game window, so cfg cannot fix it. Next: labguard must move/hide windows by pid at any layer (CGS move), or a winemac option (CaptureDisplaysForFullscreen=n / Mac driver 'Allow the window manager to control windows'); only then run unattended.
- (3) New Game NOT done (E/Esc keys not exercised; menu only). Sweeps *.held left held: they would put the overlay on the user's main display unattended.
