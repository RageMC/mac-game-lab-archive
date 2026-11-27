# WineHQ bug 56478: sub-1024x768 fullscreen requests on Apple Silicon (checked 2026-11-17)

## Result
- The claim is real but is a PROPOSAL, not a confirmed fix. Bug 56478 is open (UNCONFIRMED), component winemac.drv, severity P2. No patch, no "Fixed by" SHA, no keywords. Maintainer Fabian Maurer commented "Not a blocker"; the reporter disputed it.
- The reporter says sub-HD fullscreen requests (below 1024x768) break games on Apple Silicon, and proposes that winemac.drv IGNORE fullscreen calls below 1024x768 there. The "clamp" idea in the brief is the same family, but nobody in the thread implemented or endorsed it.
- The earlier WebSearch "2026" framing was wrong: the report is from Feb 2025 (Wine 9.5 era), filed as an aarch64 MacOS report.
- Related: bug 55629 (user32:monitor fails on macOS, 1024x768 mode returns bad-mode error), bug 47885 (games limited to virtual desktop size; patches proposed, merge status unknown).
- The original thread URL in the brief did not resolve; the working URLs are below.

## Test status: NOT RUN
- lab/PAUSE is on, so no Wine launch was made (the rule is no game/Wine work while paused).
- A probe was built only (no run): /tmp/clamp-probe/probe.c -> probe64.exe (x86_64 mingw, sha256 08b1d5bb75d7cea67777d7a9382b1296ced320e3667d0613cade6eb9ce5f9d11).
  It calls ChangeDisplaySettingsExA with CDS_FULLSCREEN for 640x480, 800x600, 1024x768 and logs the return code and GetSystemMetrics to C:\clamp-probe.log.
- To run later (lab prefix only, never the user's bottles): copy probe64.exe into a fresh lab prefix under lab/<id>/ or a dedicated probe prefix, run it with the NotProton fex runner, read the log. Clamping is confirmed if 640x480/800x600 return a non-zero code or metrics stay at a different size; a proposed fix would then be tested as an env/override on the same prefix.
- Expected result of a fix to test: a real game that fails at 640x480 / 800x600 starts after the change. Not yet tested on any game.

## Sources
- https://list.winehq.org/archives/list/wine-bugs@list.winehq.org/thread/WOSPHV53JGU6RPOGHBQFWOTDZOBHRPN2 (bug 56478 thread)
- https://list.winehq.org/mailman3/hyperkitty/list/wine-bugs@winehq.org/thread/WOSPHV53JGU6RPOGHBQFWOTDZOBHRPN2 (same thread, mailman3)
- https://list.winehq.org/hyperkitty/list/wine-bugs@list.winehq.org/2024/9/?page=205 (bug 56478 index page)
- https://list.winehq.org/hyperkitty/list/wine-bugs@list.winehq.org/thread/ILFKRRLGG7M5SG4G2PW6IOOU7Y6DP6WS/ (bug 55629)
- https://list.winehq.org/hyperkitty/list/wine-bugs@list.winehq.org/thread/ABJ2NFFGBRRMBD3CAETTKFS2TWIB37VT/ (bug 47885)
- https://bugs.winehq.org/show_bug.cgi?id=56478 (fetch returned 404 from the tool; the status above came from a page summary, re-check there)
