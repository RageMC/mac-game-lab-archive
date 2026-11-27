# winemac.drv open bugs (WineHQ Bugzilla REST, checked 2026-10-29)
Query: `curl "https://bugs.winehq.org/rest/bug?component=winemac.drv&last_change_time=2026-09-01&include_fields=id,summary,status,last_change_time"`; comments at /rest/bug/<id>/comment. No login needed.
- **Regression commit 1a1d1f3f "winemac.drv: Hide client_view when flushing window surfaces"** (Wine 11.16+, MR !11567) causes two bugs:
  - 60493: deadlock macdrv_surface_flush(get_win_data → win_data_mutex) vs macdrv_WindowPosChanged (holds mutex, wants user lock). Deep Rock Galactic hangs forever on the layered splash, 6/6 launches; debugger attach unsticks. Fix: try_get_win_data (pthread_mutex_trylock) — patch codeWonderland/neutron tools/wine-dxmt/winemac-flush-deadlock.patch (~25 lines, 4/4 launches OK).
  - 60282: EA App / CEF clients (GDI over live D3D swapchain) show blank white surface; 11.15 fine, 11.16+ bad.
- 60492: macdrv_context_create refuses WGL_CONTEXT_OPENGL_NO_ERROR_ARB and 3.2+ core profile without forward-compat bit → Idle Colony asserts m_glContext. Patch winemac-gl-context-attribs.patch (accept/ignore).
- 60263: Steam client black window = "Cross-process child window Metal swapchains not implemented" FIXME; CEF GPU process dies ~6 times; backend independent. Reference diff (attachment 82021) targets tree with DXMT patch; neutron winemac-remote-metal.patch.
- 60578 CEF GDI child windows hidden behind GL window; 60262 (closed) frameless windows title bar via WM_NCCALCSIZE; 44382 Overcooked right-shift: winemac omits KEYEVENTF_EXTENDEDKEY (x11 sets it) – old bug, touched 10-26.
- Others: 60490 d3dx9 D3DXCheckVersion rejects D3D_DEBUG_INFO bit (Dungeon Defenders 2); 60432 Wargaming Game Center stalls with VPN utun.
- RESULT 2026-10-29: CX Preview 20261015 = Wine 11.17-8910-g4683e69e153 (>=11.16, so regression window). winemac.so (arm64+x86_64) is stripped (no nm symbols) but imports pthread_mutex_lock/unlock/init only, NO pthread_mutex_trylock => try_get_win_data fix NOT present. Whether 1a1d1f3f itself is in is unconfirmed (no symbols; needs a UE4 layered-splash launch, none owned/tested). No wine running; nothing installed/changed.
- (old) Open: do CX Preview 20261015 / Gcenx builds contain 1a1d1f3f? (CX is Wine 11.x based; unknown). Test: UE4 game with layered splash, or EA App.

## Addendum 2026-10-29: Bugs 58264/58265 (closed INVALID)
- Wine 10.7+ macOS regressions (vkAllocateMemory assert in winevulkan; DXVK DLL override) were attributed by Gcenx to a non-upstream macOS hack routing D3D10/11 through Vulkan, mis-rebased in his build; hack later removed. Workaround for old reports: DXVK-macOS with WINEDLLOVERRIDES="d3d10core=n,d3d11=n". D3D12 BigPEmu: MoltenVK lacks extensions, no fix.
- Lesson: "regression in Wine on macOS" reports often reflect the build's patch stack (Gcenx), not upstream Wine.
