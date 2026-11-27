# KCD2 in-game EULA key never pressed: guard window filter (2026-11-12 oversee)

- Runs result-20261112-032202 and -101746 (KCD2 1771300, D3D12 via D3DMetal on notproton-fex-rosetta-41073) rendered the
  Plaion EULA screen on the Lab Screen (shot-20261112-101746-03.png) but game_windows_seen = 0 and ingame_deferred =
  {"key: no game window": 10, "key: user present": 7}. (src: lab/1771300/result-20261112-101746.json)
- guard.log: window 58860 KingdomCome.exe 1920x1080 moved to the Lab Screen at 10:19:14, then never listed again
  (guard-stop lab_window_ids []). (src: lab/coexist/guard.log)
- labguard.js labWindows() kept only CG layers 0..30. winemac raises an active window to CGShieldingWindowLevel()+1 when
  displays are captured, NSStatusWindowLevel+1 (26) when only fullscreen (src: wine dlls/winemac.drv/cocoa_window.m
  minimumLevelForActive, local copy ~/src/ios-wine). Likely cause; NOT verified live (no game run in this session).
- BetterDisplay keeps a 1920x1080 window at layer 2147483629 over the Lab Screen; any-layer matching must exclude
  non-.exe owners (post-key.sh does). (src: window-diag test 2026-11-12)
- Fix + diagnostics: see lab/CHANGES.md 2026-11-12 10:50. The next KCD2 run writes lab/1771300/window-diag-*.json
  with the real layer if the guard still misses the window.
- Also found: research-to-sweep queued MVK_CONFIG_* sweeps for a D3DMetal game (FEX runner ships MoltenVK, so
  key_in_runner passed them) and 17 auto sweeps for a game still on its EULA screen. Both gated now.
