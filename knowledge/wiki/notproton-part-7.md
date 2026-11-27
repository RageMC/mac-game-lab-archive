---
type: tool
title: NotProton (Steam compat tool for macOS): Part (7)
aliases: ["notproton-part-7"]
tools: ["crossover", "dxmt", "moltenvk", "notproton"]
games: []
status: partial
updated: 2026-11-15
sources: ["knowledge/crime-scene-cleaner-1040200.md", "knowledge/fex-darwin-double-pop-smc.md", "knowledge/free-notproton-fork.md", "knowledge/vr-on-mac-macvr-cluster.md", "knowledge/dragons-dogma-2-2054970.md", "knowledge/notproton.md", "knowledge/enshrouded.md", "knowledge/people-and-projects.md", "bg3-launcher-bypass.md", "compat-sources.md", "core-keeper-save-fix.md", "d3d9-metal-gamepad.md", "escapp-wine-patches.md", "highball-maintainer-findings-oct29.md", "icarus-1149460.md", "lab-coexistence-mode.md", "macos27-steam-pcblist-transport-error.md", "measured-results-pipelines.md", "new-wrappers-oct31-2026.md", "oct29-late-mvk-wine-hang.md", "oct30-deadlock-crossprocess-iosurface.md", "scout-finds-nov03.md", "steam-bridge-msync-oct29.md", "steam-ui-prefix-winemac-oct29z.md", "underlords-1046930.md", "unity6-d3d11-fence.md", "wine-gstreamer-plugin-path-and-hotpatch.md", "wine-mac.md", "witcher3-lab-292030.md", "wrapper-fixes-oct2026b.md", "lab/2054970/SWARM.md", "INDEX.md", "notproton-overlay-design-nov08.md", "inbox/SWARM-SELF.md", "lab/2054970/APPROACHES.md", "mods-on-mac.md", "mullion-main-ac4b287-nov10.md", "watch-recheck-nov10.md", "soju-eval-nov11.md", "lab/1771300/SWARM.md", "lab/2322010/SWARM.md"]
---
# NotProton (Steam compat tool for macOS): Part (7)

## Current
- 2026‑11‑12 NotProton adds environment variable hacks during process start. (src: lab/1771300/SWARM.md)
- 2026‑11‑12 NotProton adds DLL override hacks during process start. (src: lab/1771300/SWARM.md)
- NotProton runs with VKD3D‑Proton v2.x and avoids  and “VK_ERROR_INCOMPATIBLE_DRIVER” errors. "v2.x”, “VKD3D-Proton: v2.x”. No  or “VK_ERROR_INCOMPATIBLE_DRIVER”. (src: lab/1771300/SWARM.md)
- Version info queries are suppressed, logging . "019c:err:ver:GetFileVersionInfoSizeExW HACK: not exposing version info." (src: lab/1771300/SWARM.md)
- NotProton adds DLL overrides during launch, logged as . "01d4:err:process:add_dll_overrides HACK: adding dll overrides" (src: lab/1771300/SWARM.md)
- NotProton drops the D3DM_ENABLE_METALFX flag on arm64 with log line  (2026-11-12) (src: lab/1771300/SWARM.md)
- NotProton logs  when shutting down the Wine prefix for KCD2 (2026-11-12) (src: lab/1771300/SWARM.md)
- NotProton reports  for KCD2 (2026-11-12) (src: lab/1771300/SWARM.md)
- NotProton records fps_min of 0.5 for KCD2 (2026-11-12) : 0.5 (src: lab/1771300/SWARM.md)
- NotProton Wine prefix shows COM class {870af99c-171d-4f9e-af0d-e63df40c2bc9} not registered error (2026-11-12) (src: lab/1771300/SWARM.md)
- NotProton adds HACK env vars via  and DLL overrides via "01d4:err:process:add_dll_overrides HACK: adding dll overrides" (2026-11-12)  "01d4:err:process:add_dll_overrides HACK: adding dll overrides" (src: lab/1771300/SWARM.md)
- NotProton winebth driver creation fails with c00000e5: \\Registry\\Machine\\System\\CurrentControlSet\\Services\\winebth": c00000e5" (2026-11-12) \\Registry\\Machine\\System\\CurrentControlSet\\Services\\winebth": c00000e5" (src: lab/1771300/SWARM.md)
- NotProton winebth service fails to start with error 1359: winebth" failed to start: 1359" (2026-11-12) winebth" failed to start: 1359" (src: lab/1771300/SWARM.md)
- winebth" failed to start: 1359" winebth" failed to start: 1359" (src: lab/1771300/SWARM.md)
- stalls 10 times while user present 7 times – NotProton experienced repeated window‑creation failures for Kingdom Come II. (src: lab/1771300/SWARM.md) (src: lab/1771300/SWARM.md)
- 2026-11-12  – the Direct3D‑to‑Metal translation flag is dropped on Apple Silicon, leading to fallback or hangs. (src: lab/1771300/SWARM.md)
- 2026-11-12  – indicates a missing overlay commit in the Metal command‑buffer path. (src: lab/1771300/SWARM.md)
- 2026-11-12  – shows Metal command‑queue hooks are present but may affect rendering. (src: lab/1771300/SWARM.md)
- : 0 – No game window was detected, so the game never actually displayed its UI. "window_note": "frames presented but the guard tracked no game window; screenshots do not show the game" (src: lab/1771300/SWARM.md) (src: lab/1771300/SWARM.md)
- (repeated multiple times) (src: lab/1771300/SWARM.md) (src: lab/1771300/SWARM.md)
- – the main game process terminated with exit code ‑1, indicating an abnormal crash under NotProton. (src: lab/1771300/SWARM.md) (src: lab/1771300/SWARM.md)
- – COM class registration missing, leading to failures in NotProton. (src: lab/1771300/SWARM.md) (src: lab/1771300/SWARM.md)
- – potential issue with Metal overlay command buffer hooks in NotProton. (src: lab/1771300/SWARM.md) (src: lab/1771300/SWARM.md)
- – indicates Metal command queue hook setup in NotProton. (src: lab/1771300/SWARM.md) (src: lab/1771300/SWARM.md)
- NotProton has an FEX backend (notproton-fex) that uses Vulkan on macOS via MoltenVK. (src: lab/1771300/SWARM.md)
- D3DM_ENABLE_METALFX is ignored on arm64 Wine in NotProton. (src: lab/1771300/SWARM.md)
- NotProton shows winebth driver load failure with STATUS_NO_SUCH_DEVICE (c00000e5) and service start failure 1359. \\Registry\\Machine\\System\\CurrentControlSet\\Services\\winebth": c00000e5" / "0038:fixme:service:scmdatabase_autostart_services Auto-start service L"winebth" failed to start: 1359" (src: lab/1771300/SWARM.md)
- NotProton suppresses version info with  for GetFileVersionInfoSizeExW. "Repeated "019c:err:ver:GetFileVersionInfoSizeExW HACK: not exposing version info."" (src: lab/1771300/SWARM.md)
- NotProton logs show controller handling: . (src: lab/1771300/SWARM.md)
- NotProton termination handling logs  and "=== game exited status=143, killing wine prefix ===".  / "=== game exited status=143, killing wine prefix ===" (src: lab/1771300/SWARM.md)
- NotProton FEX backend was active for Kingdom Come: Deliverance II (AppID 1771300) run on 2026-11-12. (src: lab/1771300/SWARM.md)
- If DXMT fails, NotProton should fall back to the CrossOver Everything runner. (src: lab/2322010/SWARM.md)
- If DXMT fails, NotProton can also fall back to VKD3D + MoltenVK. (src: lab/2322010/SWARM.md)
- NotProton overlay changes are applied with the overlay tool using the --apply flag. "Run ." (src: lab/2322010/SWARM.md)
- The overlay configuration is intended to be auto‑generated after the download finishes, persisting across bottle updates. (src: lab/2322010/SWARM.md)
- A 2026-11-12 search lists the NotProton releases page as the place to keep NotProton up to date (src: inbox/SWARM-SELF.md)
- A 2026-11-12 search lists a medium-priority article on NotProton and Bridgeplay for improving compatibility with Windows Steam games (src: inbox/SWARM-SELF.md)
- NotProton FEX runner (notproton-fex-41073) tested with God of War Ragnarök (AppID 2322010) on 2026-11-12. (src: lab/2322010/SWARM.md)
- Wine fails to load the winebth (Bluetooth) driver with access-violation error c00000e5 in NotProton. \\Registry\\Machine\\System\\CurrentControlSet\\Services\\winebth": c00000e5" (src: lab/2322010/SWARM.md)
- The winebth service auto-start fails with Win32 error 1359 (ERROR_NO_MORE_FILES) in NotProton. winebth" failed to start: 1359" (src: lab/2322010/SWARM.md)
- MetalFX upscaling/frame-generation path is disabled on ARM64 Wine in NotProton. (src: lab/2322010/SWARM.md)
- All tracked God of War Ragnarök processes exit with code -1 (abnormal termination) under NotProton. (src: lab/2322010/SWARM.md)
- God of War Ragnarök never launches past launcher dialog under NotProton (stage: no-launch, 0 presented frames). ""stage":  — the game never reached playable state." (src: lab/2322010/SWARM.md)
- 2026‑11‑12  (MetalFX upscaling is disabled for ARM64 Wine used by NotProton) (src: lab/2322010/SWARM.md)
- 2026‑11‑12  (Every tracked game process exits with code ‑1 under NotProton) (src: lab/2322010/SWARM.md)
- NotProton tool notproton-fex-41073 used for testing God of War Ragnarök (AppID 2322010) on M1 Max (2026‑11‑13) (src: lab/2322010/SWARM.md)
- MetalFX upscaling is ignored on ARM64 Wine in NotProton (2026‑11‑13) (src: lab/2322010/SWARM.md)

## Superseded
- (none yet)

## Sources
- Parent: [[notproton]]
Related: [[crossover]] [[dxmt]] [[moltenvk]] [[notproton]]
