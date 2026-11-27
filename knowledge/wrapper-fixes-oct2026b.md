# Wrapper-derived fixes and facts (2026-10-28, round b)
- Steam client hangs with no window under Wine builds whose C:\windows\Fonts is empty (registry points there): steamwebhelper stack-overflows in font-init recursion. Fix: copy Wine's fonts into C:\windows\Fonts (reskate-mac). Check our NotProton/CX prefix if Steam window never appears.
- DS4 over Bluetooth detected but no input: HKCU winebus DisableHidraw=1 (use SDL/XInput path).
- Retina: RetinaMode=N + LogPixels=96 avoids wrong scaling.
- Freequay (Wine from CX 26.3 sources, macOS 27.0.1 on M1 Air): Fallout Shelter DXMT ok; FFXIV Dawntrail bench D3D11 runs 2679 pts; Black Myth Wukong bench (D3D12/D3DMetal) hangs loading; TABG (EAC) launcher crashes; Rockstar launcher downloads stall (service writes every piece) - GTA IV needs wined3d+FusionFix; Steam first start does 2 self-updates and may not respawn.
- Unwine advice engine: D3DMetal for DX12, DXMT for DX10/11, DXVK for DX9; 120fps mode for DXMT games requesting 60Hz; DXVK latency sleep for DX8/9.
- utmapp/d3dmetal-native shows D3DMetal needs a GFXT host interface (windows, events, registry, alloc, swapchains); D3DMetal stubs cross-process shared resources.

## Test result 2026-10-28 (NotProton runner, scratch bottle)
- Fresh `cxbottle --create` bottle has empty C:\windows\Fonts; most of our bottles too (only CrossOver "Everything" has fonts). Copying share/wine/fonts (67 files) did not stop Steam.exe exiting after webhelper "Starting message loop" (winedbg appears) - crash is a different cause. Needs winedbg/+seh trace. Launch tip: `CX_BOTTLE_PATH=<dir> $RUNNER/bin/wine --bottle NAME ...`; plain WINEPREFIX fails (wrapper wants a CX bottle). `pkill -f winedbg` is unsafe when other wine sessions run.
