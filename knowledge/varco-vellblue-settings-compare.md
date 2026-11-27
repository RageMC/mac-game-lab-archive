# Varco (VellBlue/varco) vs our bottle settings (2026-10-31)
Read-only study (README, BUILDING, cli/varco, engine/patches, package-d3dmetal.sh). Not run. Engine = CodeWeavers CX 26.3 source + 9 patches, x86_64 Wine under Rosetta, D3DMetal GPTK 3.0.
Bottle keys: ENGINE HUD MSYNC(=1) RETINA DXR METALFX CMDCTRL OPTALT DPI BOOST EXTRA_ENV.
Env Varco sets that GAME-COMPAT.md does not mention:
- ROSETTA_ADVERTISE_AVX=1, DOTNET_EnableWriteXorExecute=0 (AVX + .NET under Rosetta)
- CX_APPLEGPTK_LIBD3DSHARED_PATH=<gptk>/external/libd3dshared.dylib (libd3dshared for Rosetta)
- WINEDLLOVERRIDES=mscoree,mshtml= (no Mono/Gecko prompts)
- METALFX=1: D3DM_ENABLE_METALFX=1 + spoof RTX 3080 (D3DM_VENDOR_ID=0x10de D3DM_DEVICE_ID=0x2206 D3DM_DEVICE_DESCRIPTION) + D3DM_NVNGX_PATH to gptk nvngx.dll. (Ours: only ENABLE_METALFX + copy dlls.)
- Registry: Mac Driver RetinaMode, LeftCommandIsCtrl/RightCommandIsCtrl, LogPixels 192 (Retina + 200% UI)
- Per-process graphics: D3DMetal only for games; steam.exe/steamwebhelper use wined3d (patch 01). Steam CEF args --no-sandbox --in-process-gpu --disable-gpu; WINE_SIMULATE_WRITECOPY=1 for Battle.net
- Engine patches: per-game FPS limiter (+battery 60), per-game app bundles so macOS Game Mode turns on, MetalFX "Boost" (lower fullscreen res upscaled), msync warn-once (log spam cut Tiebreak 86->30 fps)
Same as ours: MSYNC=1, D3DM_SUPPORT_DXR (default 0), MTL_HUD_ENABLED, CX_GRAPHICS_BACKEND=d3dmetal.
