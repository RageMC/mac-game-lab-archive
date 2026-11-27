# Vortex on Wine/CrossOver (Mac): fix leads (2026-11-11 oversee)
- Symptom in lab (NotProton, Vortex 2.10.1): window blank; GPU process logs "Failed to create shared context for virtualization" + NOTREACHED gl_factory_win.cc (lab run 2026-11-11 14:33, REPORT.md).
- CrossOver forum (search snippet; page 403 to fetchers): Vortex 1.16.7 on CrossOver 26.0/macOS 26.3 drew no UI; fix = rebuild shortcut to run via cscript (adds nxm:// too); bottle Graphics: Wine, MSYNC on. (src: https://www.codeweavers.com/support/forums/general?msg=349356&t=27)
- Another CrossOver report: --in-process-gpu fixed a white Vortex window. (src: same forum, search snippet)
- CodeWeavers DB: Vortex "Runs Great", last tested 26.2.0 on Mac; forum thread "FIXED: Vortex Loads Not Displaying MacOS" 2026-03-25. (src: https://www.codeweavers.com/compatibility/crossover/vortex-0168)
- SteamTinkerLaunch: .NET 6 required; own prefix; Symlink deployment does not work under Wine, use Hardlink. (src: https://github.com/sonic2kk/steamtinkerlaunch/wiki/Vortex)
- WineHQ: white window linked to D3D 2D surface failures in a DXVK context; clean prefix suggested. (src: https://forum.winehq.org/viewtopic.php?p=132343)
- Unverified until the rush Vortex task tests them.
