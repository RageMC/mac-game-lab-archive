# KosmicKrisp Metal GPU capture for the ~60 ms/frame cost (2026-11-17)

Status: partial. Env var names checked against the installed build; no capture run (no Vulkan lab game, no wired KK runner).

## Verified on this Mac
- Build: /opt/homebrew/lib/libvulkan_kosmickrisp.dylib -> Cellar/mesa/26.3.0 (Homebrew Mesa).
- Present in the dylib (grep -a -c): MESA_KK_GPU_CAPTURE, MESA_KK_GPU_CAPTURE_DIRECTORY, MESA_KK_DEBUG, MESA_KK_DISABLE_WORKAROUNDS, MESA_KK_EXPERIMENTAL.
- ABSENT: MESA_KK_GPU_CAPTURE_IMMEDIATELY (0 matches). Do not use it on this build.
- Docs (Mesa kosmickrisp.rst, via web search summary): MESA_KK_GPU_CAPTURE=1 starts a Metal capture at device create and ends it at device destroy. Without IMMEDIATELY the capture spans the whole device lifetime, so expect a large .gputrace. Directory defaults to Xcode if unset.

## Sources
- https://github.com/athei/mach9/issues/148 (lists the three env vars; claims they come from athei/mesa docs; the mach9 issue itself names IMMEDIATELY, which this build does not contain)
- https://github.com/KhronosGroup/MoltenVK/issues/2841 : report is about Enshrouded (user's own game, do not touch). Reporter M4rc68 measured ~60-70 ms GPU time at low preset with MTL_HUD; a KK run reportedly gave ~20 FPS vs 4-8 with MoltenVK. aitor-lunarg asked for a GFXReconstruct capture; nivogli found indirect-count draws (~99% empty slots) as the fixed cost. Status: open.
- Mesa docs page (codetest.hyprland.org) blocked the fetch with a bot check; env var behavior taken from search summary only.

## Blockers for a lab run
- No installed Vulkan lab game. The only lab game installed is 2322010 (God of War Ragnarok, D3D12 via DXMT/D3DMetal, no Vulkan renderer).
- No NotProton/Wine runner is wired to libvulkan_kosmickrisp (VK_ICD_FILENAMES not set in any lab launcher).
- Wine processes C:\windows\system32\winedevice.exe (5 days old, no runner path) are running; owner not confirmed as lab, so no launch was attempted.

## Next steps
1. Pick a lab Vulkan game (not Enshrouded, not in lab/KEEP), install it under the lab rules.
2. Launch with VK_ICD_FILENAMES pointing at the KK ICD json plus MESA_KK_GPU_CAPTURE=1 and MESA_KK_GPU_CAPTURE_DIRECTORY=<dir>. Capture ends at device destroy, so exit the game cleanly after a few frames.
3. Open the .gputrace in Xcode GPU capture (Xcode only, no profiler attach).
4. Record any launcher change in knowledge/notproton-overlay.json.
