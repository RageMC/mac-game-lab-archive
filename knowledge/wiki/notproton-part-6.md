---
type: tool
title: NotProton (Steam compat tool for macOS): Part (6)
aliases: ["notproton-part-6"]
tools: ["crossover", "dxmt", "moltenvk", "notproton"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-15
sources: ["knowledge/crime-scene-cleaner-1040200.md", "knowledge/fex-darwin-double-pop-smc.md", "knowledge/free-notproton-fork.md", "knowledge/vr-on-mac-macvr-cluster.md", "knowledge/dragons-dogma-2-2054970.md", "knowledge/notproton.md", "knowledge/enshrouded.md", "knowledge/people-and-projects.md", "bg3-launcher-bypass.md", "compat-sources.md", "core-keeper-save-fix.md", "d3d9-metal-gamepad.md", "escapp-wine-patches.md", "highball-maintainer-findings-oct29.md", "icarus-1149460.md", "lab-coexistence-mode.md", "macos27-steam-pcblist-transport-error.md", "measured-results-pipelines.md", "new-wrappers-oct31-2026.md", "oct29-late-mvk-wine-hang.md", "oct30-deadlock-crossprocess-iosurface.md", "scout-finds-nov03.md", "steam-bridge-msync-oct29.md", "steam-ui-prefix-winemac-oct29z.md", "underlords-1046930.md", "unity6-d3d11-fence.md", "wine-gstreamer-plugin-path-and-hotpatch.md", "wine-mac.md", "witcher3-lab-292030.md", "wrapper-fixes-oct2026b.md", "lab/2054970/SWARM.md", "INDEX.md", "notproton-overlay-design-nov08.md", "inbox/SWARM-SELF.md", "lab/2054970/APPROACHES.md", "mods-on-mac.md", "mullion-main-ac4b287-nov10.md", "watch-recheck-nov10.md", "soju-eval-nov11.md", "lab/1771300/SWARM.md", "lab/2322010/SWARM.md"]
---
# NotProton (Steam compat tool for macOS): Part (6)

## Current
- NotProton runner requires WINESERVER=<runner>/CrossOver/bin/wineserver-x86 WINEMSYNC=1 WINEPREFIX=<lab mods prefix> env vars; without WINESERVER runner wine says  (2026-11-11) "env WINESERVER=<runner>/CrossOver/bin/wineserver-x86 WINEMSYNC=1 WINEPREFIX=<lab mods prefix>. (Without WINESERVER the runner wine says .)" (src: mods-on-mac.md)
- Vortex 2.10.1 UI renders on NotProton (fex runner, lab prefix) with flags --no-sandbox --disable-gpu --disable-gpu-compositing --in-process-gpu --use-angle=swiftshader --disable-software-rasterizer; window 1536x787 drawn, Games page shows  (2026-11-11) "Result: Vortex window (1536x7 (src: mods-on-mac.md)
- 2026-11-11 soju steam-gptk on`). That touches the user's own Steam library (Enshrouded lives there), which the lab must never touch." (src: soju-eval-nov11.md)
- NotProton FEX runner variant  is used for Kingdom Come: Deliverance II (Steam 1771300) experiments on M1 Max (2026-11-11) (src: lab/1771300/SWARM.md)
- Proposed experiment for NotProton FEX: install DXVK and VKD3D-Proton via winetricks in the prefix (src: lab/1771300/SWARM.md)
- Proposed experiment for NotProton FEX: enable DXMT backend with PROTON_USE_DXMT=1 and disable DXVK with PROTON_NO_DXVK=1 (src: lab/1771300/SWARM.md)
- "Key Insight: `Kingdom Come: Deliverance II` is a DirectX 12 game. On Apple Silicon, the most reliable path for DX12 games in Wine/CrossOver is **DXMT** (DirectX to Metal) or **VKD3D‑Proton** (DX12 to Vulkan to MoltenVK)." (src: lab/1771300/SWARM.md)
- wine_started=False`), these rendering fixes are premature." wine_started=False`), these rendering fixes are premature." (src: lab/1771300/SWARM.md)
- The Direct3D‑to‑Metal translation flag D3DM_ENABLE_METALFX is ignored on Apple Silicon, preventing Metal‑based D3D implementation and often causing missing graphics features or no rendering. " The Direct3D‑to‑Metal translation flag is being ignored on Apple Silicon, so the game cannot use the Metal‑based D3D implementation that many Windows games rely on. This often leads to missing graphics features or a complete lack of rendering." (src: lab/1771300/SWARM.md)
- Fix: Vortex select dropdown cannot be driven by XPostToPid clicks; real HID clicks (CGEvent post to cghidEventTap) plus keyboard Up/Return on focused <select> work; window must be frontmost (2026-11-12) (src: mods-on-mac.md)
- Fix: CrossOver's generated ~/Applications/CrossOver/Vortex.app never forwards clicked nxm:// URL even with CFBundleURLTypes; replaced by ~/Applications/Vortex NXM (CrossOver Preview).app (AppleScript applet) that runs  (2026-11-12) "5. CrossOver's generated ~/Applications/CrossOver/Vortex.app (Menu Helper) starts Vortex but NEVER forwards a clicked nxm:// URL, even with CFBundleURLTypes. Replaced by ~/Applications/Vortex NXM (CrossOver Preview).app (AppleScript applet, source lab/mods/nxm-handler/handler.applescript) that runs ." (src: mods-on-mac.md)
- NotProton on arm64 Wine ignores the D3DM_ENABLE_METALFX flag, disabling MetalFX optimization and potentially causing hangs or severe slowdown (2026‑11‑12) (src: lab/1771300/SWARM.md)
- NotProton logs multiple tracked processes exiting with code ‑1 for AppID 2054970, showing abnormal crashes (2026‑11‑12) (src: lab/1771300/SWARM.md)
- – the Direct3D‑to‑Metal translation flag is being dropped on Apple Silicon; without it Wine falls back to a slower software path or may refuse to create a D3D device, leading to hangs or very low performance. (src: lab/1771300/SWARM.md) (src: lab/1771300/SWARM.md)
- NotProton on arm64 ignores the D3DM_ENABLE_METALFX flag, causing Wine to fall back to a slower software path or refuse D3D device creation (2026-11-12, Kingdom Come: Deliverance II, notproton-fex-41073) (src: lab/1771300/SWARM.md)
- NotProton logs show winebth driver creation failure with status c00000e5 (2026-11-12, Kingdom Come: Deliverance II, notproton-fex-41073) \\Registry\\Machine\\System\\CurrentControlSet\\Services\\winebth": c00000e5" (src: lab/1771300/SWARM.md)
- NotProton logs show winebth auto-start service failing to start with error 1359 (2026-11-12, Kingdom Come: Deliverance II, notproton-fex-41073) winebth" failed to start: 1359" (src: lab/1771300/SWARM.md)
- NotProton logs show GetFileVersionInfoSizeExW HACK suppressing version info exposure (2026-11-12, Kingdom Come: Deliverance II, notproton-fex-41073) (src: lab/1771300/SWARM.md)
- NotProton logs show HACK adding environment variables via set_env_vars (2026-11-12, Kingdom Come: Deliverance II, notproton-fex-41073) (src: lab/1771300/SWARM.md)
- NotProton logs show HACK adding DLL overrides via add_dll_overrides (2026-11-12, Kingdom Come: Deliverance II, notproton-fex-41073) (src: lab/1771300/SWARM.md)
- NotProton logs show COM class {870af99c-171d-4f9e-af0d-e63df40c2bc9} not registered (2026-11-12, Kingdom Come: Deliverance II, notproton-fex-41073) (src: lab/1771300/SWARM.md)
- NotProton presents frames but guard tracks no game window and screenshots do not show the game (2026-11-12, Kingdom Come: Deliverance II, notproton-fex-41073) (src: lab/1771300/SWARM.md)
- NotProton shows frames presented but the guard tracked no game window; screenshots do not show the game, indicating window detection failure. (src: lab/1771300/SWARM.md)
- NotProton logs winebth driver creation failure with error c00000e5. \\Registry\\Machine\\System\\CurrentControlSet\\Services\\winebth": c00000e5" (src: lab/1771300/SWARM.md)
- NotProton logs COM class {870af99c-171d-4f9e-af0d-e63df40c2bc9} not registered. (src: lab/1771300/SWARM.md)
- NotProton logs version info suppression with HACK: not exposing version info. (src: lab/1771300/SWARM.md)
- NotProton logs environment variable and DLL override hacks during process setup. (src: lab/1771300/SWARM.md)
- D3DM_ENABLE_METALFX flag is ignored on arm64 Wine, causing fallback to slower paths. (src: lab/1771300/SWARM.md)
- Version‑info queries are suppressed, logging a hack message. (src: lab/1771300/SWARM.md)
- NotProton logs hacks that add environment variables and DLL overrides.  and "01d4:err:process:add_dll_overrides HACK: adding dll overrides" (src: lab/1771300/SWARM.md)
- Multiple game processes for AppID 2054970 terminate with exit code ‑1, indicating abnormal crashes. (src: lab/1771300/SWARM.md)
- NotProton suppresses Windows version info, logging  “019c:err:ver:GetFileVersionInfoSizeExW HACK: not exposing version info.” (src: lab/1771300/SWARM.md)
- NotProton adds custom environment variables and DLL overrides at launch.  and “01d4:err:process:add_dll_overrides HACK: adding dll overrides” (src: lab/1771300/SWARM.md)
- 2026‑11‑12 D3DM_ENABLE_METALFX flag is ignored on arm64 Wine, causing fallback to slower software path or device creation failure. (src: lab/1771300/SWARM.md)

## Superseded
- (none yet)

## Sources
- Parent: [[notproton]]
Related: [[crossover]] [[dragons-dogma-2]] [[dxmt]] [[moltenvk]] [[notproton]]
