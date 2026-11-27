# wow64win GetRawInputDeviceList overflow (2026-10-30)
- Bug: wow64_NtUserGetRawInputDeviceList (dlls/wow64win/user.c ~3041) loops `i < *count` (caller capacity) instead of returned `ret`, copying uninitialised 64-bit entries into the 32-bit caller buffer, clobbering its memory. Affects 32-bit processes in WoW64 Wine (CX 26.3). Symptom in uaRO: Gepard::T 3::110::12 after map load; other 32-bit games enumerating raw input (anti-cheat, Unity/UE) may crash or misbehave.
- Fix: one line `i < ret`. Patch + probe C source: jirukouya/auRO-crossover-macOS-setup/references/{wow64win-rawinput-devicelist.patch,rawinput_overflow_probe.c}.
- Test: build probe (32-bit PE) and run in a bottle; stock expected AFFECTED=yes. Check whether our NotProton/Wine tree already has `i < ret` (grep dlls/wow64win/user.c).
- Not a bypass; upstream Wine status unchecked.

## Status 2026-10-30 (checked)
- Our CX source ~/src/cxsrc/sources/wine/dlls/wow64win/user.c:3171 has `i < *count` => AFFECTED in source. Same pattern at :3264 (GetRegisteredRawInputDevices; *count is actual count there, likely fine).
- Upstream gitlab.winehq.org wine master user.c:3171 still `i < *count` (unfixed); no upstream MR found (search 2026-10-30). Original MR 313 review only discussed return values.
- Probe cross-built: ~/src/rawinput-probe/out/rawinput_overflow_probe.exe (PE32, i686 mingw), patch in dl/p.patch. NOT run: CK3 (wineserver pid 28334) was running. Next: when idle, run probe in scratch bottle (expect AFFECTED=yes), build wow64win.dll with `i < ret`, test in scratch only (backup first). Test: tests/rawinput-probe-build.sh.
