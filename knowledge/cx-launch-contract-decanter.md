# CrossOver launch contract (from HenryAG36/decanter docs, 2026-10-30)
- Per-bottle toggles live in `<bottle>/cxbottle.conf` `[EnvironmentVariables]`: `CX_GRAPHICS_BACKEND=d3dmetal|dxmt|dxvk|wined3d`, `WINEMSYNC=1`. Backend is NOT swapped by copying DLLs: bottle d3d11.dll stays the stock builtin; wine binaries route internally relative to CX_ROOT.
- `bin/wine` (perl) sets WINEDLLPATH, WINELOADER/WINESERVER/WINEWRAPPER, `CX_APPLEGPTK_LIBD3DSHARED_PATH` (lib64/apple_gptk/external/libd3dshared.dylib), `DOTNET_EnableWriteXorExecute=0`, `ROSETTA_ADVERTISE_AVX=1` (any value = on; unset to disable).
- wineloader/wineserver are x86_64 (Rosetta). CX_ROOT layout: lib/dxmt, lib/dxvk, lib64/apple_gptk, lib64/libMoltenVK.dylib.
- Open engines: Heroic wine-crossover (FOSS 23.7.1), Sikarugir WineCX, Gcenx builds. CodeWeavers LGPL source: media.codeweavers.com/pub/crossover/source/.
- Verified locally: CrossOver Preview `cxfixes.xml` (20261014) holds only Linux distro package fixes; no macOS game fixes there. `crossover.tie` (24 MB, signed) = install-recipe DB, unread.
- Use: a decanter-style per-game config (backend + msync + AVX) can be tested with our bottles by editing cxbottle.conf only.
