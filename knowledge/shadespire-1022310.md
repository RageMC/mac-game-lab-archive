# Warhammer Underworlds Shadespire (1022310) on NotProton FEX 41073, M1 Max (2026-10-29)
- Unity 2019.2.15f1 D3D11 x64 (wuo.exe). With NO CX_GRAPHICS_BACKEND set the runner falls to wined3d/Vulkan and Unity fails: "d3d11: failed to create device and context (80004005)" -> UnityCrashHandler, exit.
- Fix: Steam launch option `CX_GRAPHICS_BACKEND=dxmt %command%` (localconfig.vdf apps/1022310/LaunchOptions). `launchctl setenv CX_GRAPHICS_BACKEND` does NOT reach the game (NotProton passes env only via launch options).
- With DXMT: D3D11.0 level 11.1 on Apple M1 Max, reaches "--- STARTING GAME ---", stayed up 150 s, no crash.
- Player.log oddities: 'Hidden/PostProcessing/Uber' + 'FinalPass' "Shader Unsupported: no vertex shader" (post-process maybe missing: needs visual check), "Steamworks is not initialized", Bolt UnitDeath MissingMemberException (likely game-side).
- Not measurable by lab: screencapture fails ("could not create image from display"), MTL HUD log gave no fps.
- Lab ended 2026-10-29: blocker = lab screencapture ("could not create image from display") so visuals/fps unmeasurable; uninstalled via game-lab.py. User check listed in NEEDS-USER.md.

## Re-run 2026-11-03 (lab run 20261103-110527, 300 s, same dxmt launch option, no change)
- stage "gameplay" reached; frame stats from the runner: 13878 samples, avg 52.3 fps, min 4.8 fps, p99 frame 41.7 ms, gpu avg 1.3 ms; failure_classes empty.
- Screenshots (00-05) show the user's desktop, not the game window, so visuals are still unverified; the 4.8 fps minimum is a single hitch, not explained yet.
- Known open items: post-process "Shader Unsupported" log lines; winebth driver error (harmless?).

## Research + review 2026-11-03 (no launch this pass)
- Screenshots 00-05 of run 20261103-110527 show only the macOS desktop (Ollama menu bar), no game window. So the 52 fps avg is NOT a measured game frame rate; treat the frame stats as unverified until a shot shows the game.
- preflight.json lists directx_primary "opengl" (wuo.exe x64 13 / x86 130 PE files), which conflicts with the D3D11 finding above. Check which renderer the game actually loads before choosing a backend.
- Web: no Shadespire-specific Wine/CrossOver crash report found. Steam Deck: listed "Playable" by Valve testing per a retailer page; Linux desktop status conflicts across sources. Sources: https://store.steampowered.com/app/1022310/ , https://www.wasdland.com/game/warhammer-underworlds-shadespire-edition-classic-1022310/ , https://steamcommunity.com/app/1022310/discussions/0/3800526046836038742 , https://forum.winehq.org/viewtopic.php?p=140089 , https://www.codeweavers.com/blog/mjohnson/2026/02/10/crossover-26-cures-artificial-incompatibility-with-windows-games-on-mac
- Unity 6 needs ID3D11Fence (itch.io report, unrelated title): check the Unity version in the game data before assuming D3D11 path works.
- Next attempt to try: CX_GRAPHICS_BACKEND=d3dmetal launch option, and confirm a game-window screenshot before trusting any fps.

## 2026-11-03 15:11 (supervisor)
- First real window shot: start-up "Online or Offline" dialog, DXMT D3D11 FL_11_1, ~50 fps. Prompt appears every launch;
  offline mode (2023 update) = bot matches + challenges only, progress not synced (steamdb patchnotes 11392425).
- All earlier fps (52.3 avg) were measured on this dialog, not gameplay.

## Deep dive 2026-11-04 (root cause of the "0.4 fps stall" + runner choice)
- fps_min 0.4 = the first presented frame (2367 ms at startup), not gameplay. tools/hud-hitches.py LOG drops frame 1 and lists
  hitches by wall time. FEX baseline 20261104-001854 without frame 1: 57.8 fps, p99 30.6 ms, 20 frames >100 ms, 10.9 s hitch total.
- The real hitch (17 s of 0.3-2 s frames, GPU <5 ms, CPU-bound) = Player.log "WUO Bootup test 1 -> 2": the OFFLINE->menu load.
- Player.log lives in pfx/drive_c/users/steamuser/AppData/LocalLow/Steel Sky Productions/Warhammer Underworlds_ Online/
  (CRLF + odd bytes: read with `tr -d '\r\000' | tr -c '\n -~' '?'`). users/crossover -> steamuser symlink.
- D3DMetal can't run on the FEX runner: NotProton's run script drops CX_GRAPHICS_BACKEND=d3dmetal on aarch64-unix. Use the
  Rosetta flavor (notproton-fex-rosetta-41073) for d3dmetal.
- Switching FEX<->Rosetta: the prefix ntdll arch (aa64 vs 8664) must match or NotProton pops a "rebuild the prefix" alert
  on the user's screen. Unattended: move pfx aside (not to compatdata/<id>/pfx.replaced.* -- that name triggers a recovery
  alert) and let the run build a new one. Backup: steamapps/compatdata-lab-backups/1022310-pfx-fex-20261104.
- "Shader Unsupported: Hidden/PostProcessing/Uber - Pass '' has no vertex shader" also appears in native Windows Unity
  2019.2 builds (discussions.unity.com/t/745439): not proof of a Wine bug; check post-FX visually.

## 2026-11-04 evening: fresh-prefix Rosetta+DXMT does not load DXMT (no frames)
- Game was reinstalled 17:17 (fresh prefix). Every run since 17:29 (FEX 172946/174325, Rosetta 175048/175750/180436/181902) fails: Player.log "d3d11: failed to create device and context (80004005)", wine log "Using the Vulkan renderer for d3d10/11" (wined3d, not DXMT). Last good run 00:18 (FEX, 57.6 fps) was on the old prefix, now gone.
- Ruled out: launch option (CX_GRAPHICS_BACKEND=dxmt present in wine env, verified with ps eww), defaults-rosetta file, launchctl setenv, copying lib/dxmt DLLs into system32 (no change; originals restored, saved in lab/1022310/sys32-orig). Prefix is now Rosetta-built (8664), mapping = notproton-fex-rosetta-41073.
- ensure_compat() flips the mapping back to the prefix arch each run: switching runner needs the old pfx moved aside (done: compatdata/1022310.fex-prefix-20261104b, broken FEX clone).
- Unexplained: CSC (1040200) gets DXMT on Rosetta with the same tool and launch option. Next: WINEDEBUG=+loaddll on wuo.exe to see which d3d11.dll loads; diff compatdata/1040200 vs 1022310 (Steam bridge dir, registry); check whether Steam's launch passes the option for this app (launch-type chooser).
