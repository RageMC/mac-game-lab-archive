# vec715/enfusion-dxgi-fix (checked 2026-11-17)

Status: NOT TESTED. Arma Reforger (Steam appid 1874880) is not installed and not in any Steam appmanifest or localconfig.vdf on this Mac, so the owned-game gate failed and no lab test ran.

Facts:
- Repo: https://github.com/vec715/enfusion-dxgi-fix. License: Apache-2.0 (LICENSE file, checked via gh api). Last push 2025-12-11.
- Release v0.1.0 ships a prebuilt dxgi.dll (no build needed). Source build needs Windows + VS 2022 (build.bat / cl command in README).
- Purpose: DXGI proxy DLL wrapping D3DMetal's IDXGIOutput::GetDisplayModeList(), which returns 0 modes for DXGI_FORMAT_R16G16B16A16_FLOAT (format 11). Enfusion then fails with "Couldn't build device list for any adapter". Logs to dxgi_hook.log in the game folder.
- README install path (CrossOver): drop dxgi.dll next to the game exe in the bottle's steamapps/common/<GAME>/. Lab equivalent would be the NotProton/Steam compatdata prefix, never the user's bottle.
- README says it also may affect DayZ (untested).
- Forum reports (community, unverified): CodeWeavers thread "Arma Reforger: DXGI Enumeration Bug Fixed, D3DMetal Rendering Crash Remains" (https://www.codeweavers.com/compatibility/crossover/forum/arma-reforger?msg=341384). The author says enumeration is fixed but the game crashes on the first render frame under D3DMetal, and the black window/crash persists. A later post says a separate vertex-offset bug also needed a fix.
- Apple forum corroboration of the 0-modes R16G16B16A16_FLOAT behaviour: https://developer.apple.com/forums/thread/842758 (and related D3DMetal threads).

Sources: repo README/LICENSE/releases via gh api; the CodeWeavers forum and Apple forum URLs above (search results, page content not fetched in full).
