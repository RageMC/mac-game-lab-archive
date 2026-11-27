# Windows Steam on Wine 11.21 + DXVK-macOS (2026-11-17)
Src: https://github.com/ignasave/gravemac-keeper-2/issues/1
- GPTK cask Wine 7.7: current 64-bit Steam crashes in builtin bcrypt.dll; old 32-bit client web UI crash-loops.
- Wine 11.21 (Gcenx): Steam runs, window black but UI alive; sign in via screenshot of login page through Steam DevTools port + QR scan. Login persists.
- Game needs D3D11; Wine's own can't on macOS; D3DMetal not graftable to Wine 11; DXVK-macOS 1.10.3 async works (~70 fps Low, ~25 Medium+, M4 Pro).
- Steam Cloud syncs both ways when launched via Steam.
# Where Winds Meet / Hunt notes
- WWM (3564740): Steam install fails at ~165GB; use official installer under CrossOver retail (lite 68GB), then run Binaries/Win64r/wwm.exe with d3dmetal (CX26.3). Src: highball-db#1297.
- Hunt: Showdown: EAC OK on Wine 11/FEX but anybrainSDK.dll (Themida) crashes at init; anti-cheat SDK, no bypass. Src: Obelisk#35.
