# CS2 repro (2026-10-28 run)
- Status: NOT installed. Steam in CX bottle "Everything" (logged in) launched via `cxstart --bottle Everything steam.exe steam://install/730`; Steam ran, but no appmanifest_730 after ~2.5 min: the install-confirm dialog needs a GUI click (steamcmd needs credentials).
- Next: click Install in Steam, then test D3DMetal / DXMT / DXVK, `-insecure` offline bots (-dx11 / -vulkan), map-load stutter. ~60 GB; 1.7 TB free.
- `steam.exe -shutdown` via cxstart --wait-for-completion hangs; stop the bottle with `WINEPREFIX=<bottle> wineserver-x86 -k`.
- cxstart log is flooded with harmless GStreamer libavfilter dlopen warnings (MacGameVideoFix gst-codecs missing @rpath libs).

## Launcher comparison (2026-10-31, reallyworld508-lab/CS2Launcher)
- Skipped diff: CS2 still not installed (no cs2.exe or appmanifest_730.acf in any CrossOver bottle), so there is nothing to compare against.
- Launcher settings (README, scripts are build-only): CrossOver 26.3.0 trial; bottle "CS2" at `~/Library/Application Support/CrossOver/Bottles/CS2`; `CX_GRAPHICS_BACKEND=d3dmetal` written to `cxbottle.conf`; launch `steam.exe -applaunch 730` (DX11 via D3DMetal); WINEMSYNC not set; tested on M2 / macOS 26 up to main menu.
- Our bottle "Everything" has no `CX_GRAPHICS_BACKEND` pinned in this note; check its cxbottle.conf before the install step above.
- Source: https://github.com/reallyworld508-lab/CS2Launcher (README; `scripts/` holds only make-app.sh and package-release.sh, no bottle setup).

## Upstream comparison: piwas-21/cs2-apple-silicon (2026-11-03)
- Upstream pins (profiles/bottle-recipe.yaml, docs/architecture.md): Sikarugir Wine 10.0 (`wine-10.0 (Sikarugir)`, WS12WineSikarugir10.0_6), DXMT v0.80 (builtin build, DLLs in the Wine tree, d3d11/dxgi overrides OFF), MSync, cs2.exe compat mode win8 (audio fix), bottle-wide win10. Launch `-novid -nojoy -console`, not `-vulkan`. Upstream says Gcenx Wine 11.15 and CrossOver 24.0.7 (Wine 9.0) fail for Steam/DXMT.
- Ours: CrossOver bottle "Everything" (Wine version and CX_GRAPHICS_BACKEND not recorded here; check its cxbottle.conf). The D3DMetal setting belongs to the CS2Launcher bottle, not ours. DXMT is only tested as a probe build (CX Preview bundles DXMT v0.80-279). Engine and graphics backend may both differ, so the pins differ.
- Differences to act on: (1) Wine base: upstream needs a winemac.drv-exporting build; check with `nm -g <wine>/lib/wine/x86_64-unix/winemac.so | grep macdrv`. (2) Sync: upstream uses MSync; the CS2Launcher note says WINEMSYNC is not set. (3) cs2.exe win8 compat mode is not in our notes. (4) DXMT v0.80 is still the latest release (published 2026-04-23, checked via gh api), so it matches what our DXMT notes assume.
- Not reproduced: CS2 is not installed here, a Steam login needs a GUI step, and the game is ~72 GB. Repro is left for the user. No bottle was changed.
- Upstream latest commit: 2026-11-02.
- Sources: https://github.com/piwas-21/cs2-apple-silicon (README.md; docs/architecture.md; profiles/bottle-recipe.yaml); https://github.com/3Shain/dxmt/releases/latest; https://github.com/reallyworld508-lab/CS2Launcher (README, via existing note); local knowledge/GAME-COMPAT.md (CS2 rows).
