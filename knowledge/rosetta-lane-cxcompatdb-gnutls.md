# Rosetta lane: CrossOver cxcompatdb.so never loaded -> D3DMetal never active (found 2026-11-05)
- NotProton's Rosetta flavour runs `CrossOver/lib/wine/x86_64-unix/wine`, which re-runs from a winetemp copy, so its
  `@loader_path/../../../lib/x86_64` rpath points into /var/folders/... . `cxcompatdb.so` (x86_64-unix) needs
  `@rpath/libgnutls.30.dylib` (and gnutls needs `@rpath/libgmp.10.dylib`). The load fails:
  `warn:module:start_main_thread error loading cxcompatdb.so ... Library not loaded: @rpath/libgnutls.30.dylib`.
- cxcompatdb is what turns CX_GRAPHICS_BACKEND=d3dmetal into D3DMetal (`trace:process:set_graphics_backend using d3dmetal ...`),
  and it applies CrossOver's game hacks (alter_cmd_line, dll_overrides, nvngx redirect). Without it, D3D12 games get Wine's
  vkd3d->MoltenVK and fail device checks (Witcher 3: "Support for DirectX 12 is required"; probably DD2's "Unsupported graphics card").
  winegstreamer.so (videos) and winebus.so (controllers) have the same @rpath problem.
- Fix (runner level, reversible): symlink each `lib/x86_64/*.dylib` into `lib/wine/x86_64-unix/` (cxcompatdb's rpath is
  `@loader_path/`). List: lab/292030/x86_64-unix-dylib-symlinks.txt. Test: tests/rosetta-cxcompatdb-loads.sh.
  Alternative: DYLD_FALLBACK_LIBRARY_PATH=$CX_ROOT/lib/x86_64 also works in a probe, but NotProton's run script and env
  allowlist come from the signed NotProton.app payload and are rewritten at each Steam start, so the env route needs an app change.
- Check quickly: `lsof -p <game pid> | grep D3DMetal` (should list D3DMetal.framework), not lib/wine/x86_64-windows/d3d12.dll.
- The compat JSON DB itself is absent ("couldn't get path to JSON database"). That is harmless for backend selection.
- NotProton env allowlist into the game: Steam*, CX_GRAPHICS*, D3DM_, DXMT_, DXVK_, FEX_, MTL_, ROSETTA_, CX_APPLEGPTK_LIBD3DSHARED_PATH,
  plus WINE* basics. HIDE_WINE_EXPORTS from LaunchOptions does NOT reach the game.
