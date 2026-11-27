# Steam CEF dxil.dll misdetected as DX12; CX26.3 winemac GL present bugs (2026-10-30)
- Cosmopolitan PR #21 (cyber-prinzesse): Steam ships dxil.dll in bin/cef/cef.win64 (Chromium GPU process). Any launcher heuristic "dxil.dll present => DX12 game" wrongly puts steam.exe on D3DMetal d3d11/dxgi. On Wine 10 Steam web views are CPU-drawn so unnoticed; on Wine 11 they use the GPU and crash in -[NSViewBackingLayer setDisplaySyncEnabled:] -> black Steam window with ~6 web helper crashes. Fix: skip cef dirs and never mark steam.exe DX12.
- Check on our side: if our NotProton/CX bottle scripts pick D3DMetal by scanning for dxil.dll, exclude cef folders.
- Cyder PR #3 (dspp779/cyder-wine-engine): CX26.3 (Wine 11.0 base) can leave extended window style masks uninitialized, clip client content into decorations, omit front-buffer presentation. Backports Wine 48e2d504 + 6cfa941. A later commit adding native flushBuffer on GL_FLUSH_PRESENT regresses BlueCG startup rendering (remove that extra exchange). Also audited all 5,054 Wine commits 11.0-11.20 (Traditional Chinese triage, 11 CS2 community patches).
- CX27 ARM64 preview (31 Jul 2026): FEX instead of Rosetta, no D3DMetal, some launchers broken, no bottle migration, macOS 26.5+.

## Verified 2026-10-30 (our side)
- grep for dxil in claude-queue/tools, ~/mvk-perf-install.sh, ~/Library/LaunchAgents, ~/src (excl. cxsrc/scratch-arm64ec/.md): NO script selects D3DMetal/DX12 by dxil.dll. Nothing to exclude. (Only hits are docs and vkd3d sources.)
- Steam web-view render test NOT run: wineserver-arm64 (CX 27 fex runner, CK3 launcher) was running.
- ~/src/cxsrc/sources/wine (CX source) vs Cyder PR #3:
  - 48e2d504 (winemac window.c, `*style_mask = *ex_style_mask = 0`): MISSING, window.c:1695 still has `*style_mask = ex_style = 0;` (uninitialized *ex_style_mask).
  - 6cfa941d (win32u window.c get_visible_rect: use full window rect if client rect extends outside visible rect): MISSING.
  - Neither touches opengl.c. Our opengl.c has client_surface_present on GL_FLUSH_PRESENT (l.1990) plus macdrv_flush_opengl_context (l.1989) = the "extra native exchange" Cyder removed in a later commit (regresses BlueCG); only relevant if we ship that path.
  - Both are tiny; apply to our winecx build only when next rebuilding (not done: no build was requested).
