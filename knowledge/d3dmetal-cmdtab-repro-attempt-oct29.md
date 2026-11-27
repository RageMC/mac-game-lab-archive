# D3DMetal Cmd+Tab crash (Apple 842758) – repro attempt, 2026-10-29, M1 Max, macOS 27.2
- Test app: ~/src/cmdtab-test/fs.c (D3D11, exclusive fullscreen via SetFullscreenState, vsync clear loop; `fs.exe w` = windowed). Built with x86_64-w64-mingw32-gcc.
- Run: CX Preview, bottle `probe` (CX_BOTTLE_PATH=~/dxmt230/scratch/bottles-cx), CX_GRAPHICS_BACKEND=d3dmetal. Created FL 11_0 device, FindClosestMatchingMode OK (1920x1080), SetFullscreenState S_OK, 172 s / 20k frames, Present S_OK.
- NOT reproduced, and the real trigger was NOT exercised: this session can't send keystrokes (osascript error 1002), and `open -a Notes`, `set frontmost` of Finder/Notes, `tell Finder to activate` never took focus from fs.exe (stayed frontmost). So no app deactivate/activate happened; 0 mode-list rebuilds.
- WINEDEBUG=+display produced no trace lines through the `wine` wrapper (365 stderr lines, all D3DMetal/fsr4) - env may not pass; try `WINEDEBUG=+display` via cxstart or the bottle's own wine64 directly.
- Needs the user: run `~/src/cmdtab-test/fs.exe` (bottle probe, d3dmetal) and press Cmd+Tab 10x by hand; also Mission Control during a D3D12 run for 852816.
- Proxy dxgi.dll NOT built (bug not reproduced; no evidence it is needed).
- Later: prepared ~/src/cmdtab-test/run-cmdtab.sh <d3dmetal|dxmt> [w] (logs to out-*/); not run (needs keyboard). Wrapper path to wine unverified.
