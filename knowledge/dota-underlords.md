# Dota Underlords (1046930)
- NotProton FEX + DXMT default works out of the box: menu ok, ~116 fps avg, p99 ~17 ms (2026-11-04).
- Windows build is dx11-only; native macOS build exists (Rosetta+MoltenVK) but unnecessary.
- gclick on menu buttons showed no visible effect (unverified; live match untested).
- Start `game-lab.py run` as `(nohup ... > out 2>&1 < /dev/null &)`; macOS has no setsid.
