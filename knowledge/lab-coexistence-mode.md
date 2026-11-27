# Lab coexistence mode: test games while the user works (built 2026-11-01)
Goal: lab launches no longer wait for 20 min idle / lab/AWAY. Pieces (all in tools/):
- **Lab Screen**: BetterDisplay 4.3.5 virtual screen "Lab Screen" (tagID 123, serial 253072346), 1920x1080 non-HiDPI,
  placed at (-1920,-1080): diagonal to the main display (PG32UCDP 1920x1080 pt), corner contact only, so the cursor can't
  wander onto it. CLI = the app binary: `/Applications/BetterDisplay.app/Contents/MacOS/BetterDisplay create -type=VirtualScreen
  -virtualScreenName="Lab Screen" -aspectWidth=16 -aspectHeight=9 -virtualScreenHiDPI=off -useResolutionList=on
  -resolutionList=1920x1080,1280x720`, then `set -name="Lab Screen" -connected=on`, `-resolution=1920x1080`,
  `-placement=-1920x-1080`; `get -identifiers` lists devices. `moveTo` is Pro; `placement` is not.
- **Guard** tools/coexist/labguard.js (JXA) run by tools/shot-daemon.sh while lab/coexist/guard.on exists: every 50 ms moves
  any on-screen window of a `/notproton/runners/` process off the main display (System Events `set position`), and if a lab
  process or Steam becomes frontmost without a user click/Cmd, sets the user's app frontmost again. Log lab/coexist/guard.log
  (JSON lines), live state lab/coexist/guard-state.json (lab_window_ids for screenshots).
- **TCC fact**: System Events checks Accessibility of the *sending binary*. /bin/bash and /usr/bin/osascript are allowed; a
  self-built binary (tools/coexist/labguard) was denied (TCC auth 0) and osascript spawned *by that binary* was denied too.
  So the guard must be osascript started directly by the daemon's bash. Never add binaries to TCC from scripts.
- **Self-check** (`game-lab.py coexist check`, cached 6 h in lab/coexist/selfcheck.json): a 200x150, alpha 0.03 probe
  window (labguard probe) opens on main and grabs focus twice; pass = off main < 1 s, focus back < 1 s, front app unchanged,
  `screencapture -l` of the probe works. Typical: 300-330 ms on main, 250-420 ms focus away.
- **game-lab.py**: can_run allows launches with the user active when the self-check passes and the front app isn't
  Steam/Wine/CrossOver; lab/PAUSE blocks; lab/coexist/OFF disables. run_once turns the guard on, launches with
  `open -g steam://rungameid/..`, records result["coexist"] (thefts, max_theft_ms, on_main_events, max_on_main_ms, idle).
  shot() = game window (`.wreq` -> screencapture -l) or the whole Lab Screen (-D index); full screen only with --full and
  nobody at the Mac (HID idle >= 120 s; AWAY can be stale). `click` / screen_click and `ui` keystrokes refused while the
  user is present. Steam restarts use `--args -silent` (no library window).
- **Launch-option chooser** (Icarus): a real click moves the user's pointer, so with the user present a `.pclick` request
  posts the click with CGEventPostToPid to the smallest on-screen Steam window at that point, with the window number in
  event fields 91/92 (the chooser sits behind the user's window).
- **Health**: runner.py coexist_problems(): focus away > 1 s, lab window > 1 s on main, guard errors (24 h), failing
  self-check. Tests: tests/coexist-test.py + live `coexist check` in tests/tests.list.
- Known gaps: game audio still plays; Steam's own dialogs (chooser, "preparing to launch") still appear on the main display
  behind the user's window; games that pause when unfocused show fewer frames than with focus.

## Wine process detection (2026-11-03)
- Wine game processes are not under /notproton/runners/: NSRunningApplication.executableURL is
  /var/folders/<..>/T//winetemp-<n>/<game>.exe and `ps -o comm=` gives the Windows path (C:\... or S:\steamapps\...).
  labguard.js isLab() now matches /notproton/runners|launchers/, /winetemp-, or a drive-letter path; window layer 0..30.
- Symptom when it fails: result has fps but game_windows_seen 0, shots are the empty Lab Screen, the game sits on the
  user's main display. runner health check lab_window_problems() reports it.

## Real-input idle and clicking into Wine games (2026-11-03)
- `ioreg -c IOHIDSystem` HIDIdleTime is useless on this Mac: virtual HID devices (Steam's "Valve Software" virtual
  controller, a user app VirtualHIDControl.app) reset it every ~0.2 s, so it reads 0 forever. Use
  `CGEventSourceSecondsSinceLastEventType(kCGEventSourceStateHIDSystemState=1, kCGAnyInputEventType=0xFFFFFFFF)` (ctypes
  in Python, `$.CGEventSource...` in JXA): it counts only keyboard/mouse/trackpad events. Our own CGEventPost clicks count
  too; game-lab.py excludes them via lab/coexist/synthetic.json.
- A fast click (move/down/up 80 ms apart, pointer warped back at once) on an inactive Wine/Unity window only activates it,
  and labguard gives focus back in ~0.3 s. Working recipe (shot-daemon `.click` with `game` mode): activate the window's
  app, wait 0.5 s, move, 0.3 s, down, 0.15 s, up, 0.6 s, warp back; labguard honours lab/coexist/focus-hold (epoch, <= 5 s).
  Verified: Underworlds 1022310 OFFLINE + confirm pressed, game reached its 3D main menu (run 20261103-183653).
