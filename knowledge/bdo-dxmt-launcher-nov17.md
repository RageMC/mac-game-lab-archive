# Black Desert Online on DXMT (2026-11-17)
Source: https://github.com/gauthierpiarrette/highball-db/issues/1271 (Apple M6, macOS 27, Sikarugir 10.0 r28, DXMT 331c552).
- Launcher (BlackDesertPatcher32.pae, Chromium) blank grey on DXMT: log "CreateSwapChain: cross-process swapchain not supported yet (set DXMT_ALLOW_CROSS_PROCESS_SWAPCHAIN=1...)". Fix: Documents/Black Desert/GameOptionLauncher.txt launcherGpu=0, launcherOffScreen=0 (untested alt: DXMT_ALLOW_CROSS_PROCESS_SWAPCHAIN=1). Same pattern as NotProton #304 Electron black window.
- Game ~230 fps uncapped at 1440p Low, Full Screen Window; DXVK only high-90s and rebuilds swapchain per frame.
- DXMT d3d11.preferredMaxFrameRate=120 on 180 Hz gave 90 fps (limiter snaps to refresh divisors; inferred). Env changes need Steam restart to reach game.
- Not our chip (M6); M1 Max result unknown.
Also: MaPC engine 1.0.1 bundles DXVK as 32-bit d3d11 even in WineD3D mode (mapc-engine#45): check which d3d11 our 32-bit tests load.
