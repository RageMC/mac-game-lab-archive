---
type: tool
title: D3DMetal / GPTK: Part (5)
aliases: ["d3dmetal-part-5"]
tools: ["crossover", "d3dmetal", "dxmt", "kosmickrisp", "moltenvk", "notproton", "rosetta"]
games: []
status: partial
updated: 2026-11-10
sources: ["oct30-utm-d3dmetal-findings.md", "positron-bridgeplay-presets.md", "rdr2-mac-framegen.md", "rosetta-lane-cxcompatdb-gnutls.md", "scout-finds-nov03.md", "steam-cef-dx12-misdetect-cyder-glpresent.md", "LOCAL-INDEX.md", "steam-ui-prefix-winemac-oct29z.md", "uncork-cs2-mouse-pacing.md", "wine-mac.md"]
---
# D3DMetal / GPTK: Part (5)

## Current
- FEX EAC (StonkGuy/FEX #35): SMC write fault restart mid-instruction uses SpillSRA with flags/AF already altered -> wrong state in self-decrypting code (EAC client). Root cause for Hell Let Loose EAC 210. (src: oct30-utm-d3dmetal-findings.md)
- CX26.3 layout: D3DMetal at SharedSupport/CrossOver/lib64/apple_gptk/external/D3DMetal.framework (not lib/). Third-party installers (fsr4-native-macos #15) mis-detect. (src: oct30-utm-d3dmetal-findings.md)
- Reserved/tiled UAV texture probe (2026-10-29, M1 Max, macOS 27.2, CX Preview 20261015): D3DMetal 3.0 and 4.0b3 both PASS for committed and reserved textures (simple fully-mapped 2D reserved UAV texture). UTM#8024's dropped-write bug does NOT reproduce on macOS D3DMetal for this simple case. Not covered: partial/unmapped tiles, 3D/array/mipped (packed mips) textures, tile-mapped UAV in the Subnautica 2 formats, virglrenderer/UTM path. (src: oct30-utm-d3dmetal-findings.md)
- cyder-wine-engine builds CX26.3 (Wine 11.0) on macOS 27 with GStreamer; ext-window-style uninitialized in CX26.3 (backport wine 48e2d504, 6cfa941). (src: oct30-utm-d3dmetal-findings.md)
- Positron's per-game backend selection rule: DX12 titles use Rosetta + D3DMetal + AVX; DX11 titles use DXMT with msync; Vulkan titles use DXVK/MoltenVK. (src: positron-bridgeplay-presets.md)
- RDR2 requires specific D3DMetal env vars and DLL overrides to prevent flicker: disable MetalFX, sanitize NaN/inf, force esync. (src: positron-bridgeplay-presets.md)
- Witcher 3 5.0 DX12 needs PSO proxy via dinput8, AMD FidelityFX proxy, skip REDprelauncher, and native VC++/D3DCompiler DLLs. (src: positron-bridgeplay-presets.md)
- Fallout 76 stack overflows under FEX; must pin to CrossOver 26.3 Rosetta. (src: positron-bridgeplay-presets.md)
- DLSS-to-MetalFX translation: replace nvngx.dll with nvngx-on-metalfx.dll, provide nvapi64, set NGXCore FullPath registry, enable D3DM_ENABLE_METALFX=1 (DXMT: DXMT_ENABLE_NVEXT=1). (src: positron-bridgeplay-presets.md)
- Frame generation requires gdi32 to report hardware GPU scheduling via D3DKMTEnumAdapters2/D3DKMTQueryAdapterInfo patch; D3DM_MAX_FPS=60 breaks frame-gen frame counting. (src: positron-bridgeplay-presets.md)
- Streamline 2 games (Witcher 3 5.0) load _nvngx.dll from system32 first (add alias) and skip slInit if ntdll exports wine_get_version; workaround is wine-staging HideWineExports=Y. (src: positron-bridgeplay-presets.md)
- MacGameFix #26 one-byte patch (je->jmp) on the  flag check enables DLSS-G frame generation on D3DMetal 4.0b2, achieving 110-120 fps on M5 Pro. "MacGameFix #26: DLSS-G feature check also reads the  flag; je->jmp one-byte patch enables FG (110-120fps on M5 Pro, CX Preview 20261006, D3DMetal 4.0b2, D3DM_MTL4=1)." (src: positron-bridgeplay-presets.md)
- The frame generator assumes specific CrossOver  vtable slot indices, namely `SC_PRESENT=8` and `FAC_CREATESC=10`. "`SC_PRESENT=8`, `FAC_CREATESC=10` tied to CrossOver's dxgi.dll" (src: rdr2-mac-framegen.md)
- NotProton's Rosetta CrossOver fails to load  because `libgnutls.30.dylib` is missing from the `@rpath`, causing D3D12 games to fall back to vkd3d/MoltenVK and fail device checks. "warn:module:start_main_thread error loading cxcompatdb.so ... Library not loaded: @rpath/libgnutls.30.dylib" (src: rosetta-lane-cxcompatdb-gnutls.md)
- Without , D3D12 games get Wine's vkd3d->MoltenVK and fail device checks (e.g., Witcher 3: "Support for DirectX 12 is required"). "Without it, D3D12 games get Wine's vkd3d->MoltenVK and fail device checks" (src: rosetta-lane-cxcompatdb-gnutls.md)
- NotProton env allowlist into the game includes Steam*, CX_GRAPHICS*, D3DM_, DXMT_, DXVK_, FEX_, MTL_, ROSETTA_, CX_APPLEGPTK_LIBD3DSHARED_PATH, plus WINE* basics. (src: rosetta-lane-cxcompatdb-gnutls.md)
- Current wrapper projects (Sommelier, WindowsAppRunner, MacProton, MacPlay fork, Crossway, ExeRunner, Plaviox/MagicKettle, Gamify) have no measured fixes for GPTK/D3DMetal.  (src: scout-finds-nov03.md) (src: scout-finds-nov03.md)
- notproton-fpslimit provides a hardware‑paced Metal FPS limiter, the only concrete technique identified.  (src: scout-finds-nov03.md) (src: scout-finds-nov03.md)
- piwas-21/cs2-apple-silicon offers a reproducible Wine + DXMT + MSync setup for CS2 on Apple silicon.  (src: scout-finds-nov03.md) (src: scout-finds-nov03.md)
- CX27 ARM64 preview (31 Jul 2026) uses FEX instead of Rosetta, has no D3DMetal backend, some launchers broken, no bottle migration, requires macOS 26.5+. (src: steam-cef-dx12-misdetect-cyder-glpresent.md)
- Steam CEF ships dxil.dll in bin/cef/cef.win64 causing launcher heuristics to misdetect steam.exe as DX12 game and route to D3DMetal; on Wine 11 this crashes in -[NSViewBackingLayer setDisplaySyncEnabled:] with black Steam window and web helper crashes. (src: steam-cef-dx12-misdetect-cyder-glpresent.md)
- CX26.3 winemac has uninitialized extended window style masks, clips client content into decorations, omits front-buffer presentation; missing Wine commits 48e2d504 and 6cfa941d. (src: steam-cef-dx12-misdetect-cyder-glpresent.md)
- CX26.3 opengl.c has client_surface_present on GL_FLUSH_PRESENT plus macdrv_flush_opengl_context creating an extra native exchange that regresses BlueCG startup rendering; Cyder removed this in a later commit. (src: steam-cef-dx12-misdetect-cyder-glpresent.md)
- D3DMetal UAV hangs can be fixed; reserved UAV bugs are specific to UTM. (src: LOCAL-INDEX.md)
- Native Metal capture works, but Wine/D3DMetal integration remains untested. (src: LOCAL-INDEX.md)
- Steam steamwebhelper only draws on macOS Wine with  (Adega patches kernelbase to append args via ADEGA_APPEND_ARGS). "Steam steamwebhelper only draws on macOS Wine with  (Adega patches kernelbase to append args via ADEGA_APPEND_ARGS)." (src: steam-ui-prefix-winemac-oct29z.md)
- Uncork 0.16.3 (closed, arm64, macOS14+) uses D3DMetal as the default backend, with DXMT per bottle.  (src: uncork-cs2-mouse-pacing.md) (src: uncork-cs2-mouse-pacing.md)
- GPTK is no longer supported in PearSilicon as of 2026‑11‑01, with KosmicKrisp removed (arm64‑only; automatic WineHQ engines are x86_64) (src: wine-mac.md)
- DXMT has no version pinned in PearSilicon and is optional per‑engine overlay from  "DXMT: no version pinned. Optional per-engine overlay from ." (src: wine-mac.md)
- DXMT requires a Wine build that exports winemac's Metal view symbols; Gcenx release builds hide them, so the launch plan refuses DXMT instead of aborting (src: wine-mac.md)

## Superseded
- (none yet)

## Sources
- Parent: [[d3dmetal]]
Related: [[crossover]] [[d3dmetal]] [[dxmt]] [[kosmickrisp]] [[moltenvk]] [[notproton]] [[rosetta]]
