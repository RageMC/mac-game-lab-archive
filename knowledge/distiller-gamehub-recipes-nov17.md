# Distiller recipes + GameHub per-game settings, mined against our list (2026-11-17)
Read-only; no game running (pgrep wineserver empty).

## nullfx/distiller-recipes index.json (generated 2026-11-16)
- Only 2 games: Guild Wars (dxvk, winehq >=11.0, win10, winetricks openal d3dx9, env DXVK_ASYNC=1, msync; M3 Pro macOS 27 median 50 fps) and Guild Wars 2 (dxvk, win11, corefonts, env WINEMSYNC_QLIMIT=50 DXVK_ASYNC=1, args -mapLoadinfo -ignorecoherentgpucrash; median 55 fps). Neither is in ~/src/GAME-COMPAT.md: nothing to apply. Recipes use plain winehq+DXVK, not D3DMetal/DXMT. (src: https://nullfx.github.io/distiller-recipes/index.json ; https://raw.githubusercontent.com/nullfx/distiller-recipes/main/recipes/guild-wars-2/dxvk.yaml)

## g-cqd/GameHub docs/hub + launcher/settings (dirs: GTAV, Generals, ActOfAggression)
- GTA V Legacy overlaps our GAME-COMPAT row (271590). Their DXMT (not D3DMetal) findings on M2 Pro 16 GB: DX11 path gives black outlines/dark textures/texture reload; DX_Version=1 (D3D10.1) in settings.xml is clean. dxmt.conf [GTA5.exe]: d3d11.sampleNaNToZero=True fixes black effects; defuseFma=False; strictMath no help; preciseDivide=True for itrproj pixel-shader link failures (needs a DXMT build with it); dxgi.maxDeviceMemory=4096 (swap growth). DXMT can't read a Windows-path DXMT_CONFIG_FILE; use unix path. Launched with -nobattleye -noBE. (src: https://github.com/g-cqd/GameHub/blob/main/docs/hub/gtav-graphics.md ; launcher/settings/GTAV/dxmt.conf)
- runtime/hub-rules.txt rules usable as hints: Steam webhelper -> DXMT dxgi; Rockstar Launcher.exe -> wined3d + WINE_D3D_CONFIG=renderer=gl (needs D3D10.1, DXMT lacks it); Watch_Dogs.exe dll_overrides=overlay64=d (Ubisoft overlay hang); Zero Hour DXMT_METALFX_SPATIAL_SWAPCHAIN=1 + d3d11.metalSpatialUpscaleFactor=1.40625; EA/Epic CEF helpers -> wined3d; upc.exe args --in-process-gpu --disable-gpu; default d3d9=mtld3d, dxgi=dxmt. (src: https://github.com/g-cqd/GameHub/blob/main/runtime/hub-rules.txt)
- Candidate lab experiments (untested here): GTA V DXMT conf above; Watch_Dogs overlay64=d if on our list.

## Steam "Unexpected Transport Error 0x3008" on macOS 27
- Already tested 2026-10-31 on this Mac (macOS 27.2, CX Preview runner, scratch prefix): NOT reproduced, no err:nsi lines, steamwebhelper websocket connected; see macos27-steam-pcblist-transport-error.md. NotProton uses the CX Preview runner, so same result. The gta4-macos failure is on the CrossOver-based Sikarugir engine; Wine 11 engine works. No overlay entry needed (nothing to apply). Re-test only if CX Preview updates its nsiproxy.
- Not re-run today: no new Wine launch (read-only task). Caveat from 10-31 stands: Steam login screen not visually inspected.
