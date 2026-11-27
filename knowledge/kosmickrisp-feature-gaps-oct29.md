# KosmicKrisp feature gaps and workarounds (2026-10-29)
- Hadron #128 (DOOM 2016, M1 Max, macOS 27.0.1, KK Mesa 26.3.0-devel): KK reports depthBounds=false, fillModeNonSolid=false; DOOM's vkCreateDevice requests depthBounds=1 and aborts. Local workaround = native ICD wrapper that advertises both flags in legacy vkGetPhysicalDeviceFeatures and clears the bits on vkCreateDevice (features NOT implemented). Second crash: Mesa assert range+offset<=buffer->size (vk_buffer.h:91) from descriptor ranges (65536) bigger than buffers (49152); wrapper tracks buffer sizes and clamps range (VK_WHOLE_SIZE untouched). Needs RetinaMode=n and direct DOOMx64vk.exe launch. Generic pattern: games over-request features or over-size descriptor ranges; clamp in a layer.
- steamac #28: Planet Zoo 2 aborts in KK on oversized sparse texel buffer view. Same class (range validation strict in Mesa common code, lax in MoltenVK).
- hadron #145: 32-bit D3D10/11 games go wined3d+Zink, not DXMT.
- Facepunch/mesa-kosmickrisp sbox-macos (Sep-Oct 2026): s&box adds geometry shader support to KK, VK_MVK_macos_surface, reports zero layers, 1M query slots. Possible upstream source for KK geometry shaders (DXVK/vkd3d need GS).
- athei/mach9 #27: zink on KK, wined3d GL d3d11 test failures (test_depth_bias 205 etc.); GPL ext absent in KK; winemac lacks cross-process Metal layer.
Open: does Mesa upstream accept an env/driconf to relax range checks? Try layer approach on MoltenVK vs KK for owned Vulkan games.
2026-10-29 check: no local log/report mentions vk_buffer.h:91 or depthBounds/FEATURE_NOT_PRESENT failures (grep of ~/src, ~/sandbox, archive, ~/Library/Logs). Owned Vulkan game (Enshrouded) runs on patched MoltenVK, not KosmicKrisp; no DOOM 2016/Planet Zoo 2 owned. Layer NOT built (no local trigger). Revisit if an owned game is run on KK and aborts.

## Addendum 2026-10-29 (late)
- LunarG Feb 2026 slides list tessellation/geometry shaders as top 3-6 month priorities. Community fork with GS work: aoserdardemirkol/mesa branch `vima` (pushed 2026-10-02), untested under DXVK.

## Answer: does any Wine/CrossOver path use KosmicKrisp? (2026-10-31): YES, via Wine launchers (not CrossOver)
Wine launchers that point Vulkan at a KosmicKrisp ICD by setting VK_DRIVER_FILES / VK_ICD_FILENAMES:
- truwa/doom2016-launcher (pushed 2026-10-22) launch.py: copies the ICD json, sets library_path to libvulkan_kosmickrisp.dylib, exports both env vars; Wine from Gcenx macOS_Wine_builds. https://github.com/truwa/doom2016-launcher
- justsaiiint/game-of-thrones-macos (pushed 2026-09-28) thronesmac.py: Wine + D9VK, CX_LIBVULKAN=libvulkan.1.4.350.dylib, both VK_* vars -> KosmicKrisp_icd.json. https://github.com/justsaiiint/game-of-thrones-macos
- zef334/kosmickrisp-dxvk (pushed 2026-07-06): DXVK-on-KK under CrossOver; ICD wiring not confirmed (code search hit only docs/relnotes). https://github.com/zef334/kosmickrisp-dxvk
- athei/mesa (pushed 2026-10-23): KK patches for arm64 Wine; ICD selection not found in code search. https://github.com/athei/mesa
Not confirmed: CrossOver itself. No source shows KK as CrossOver's Vulkan ICD.

Test plan (not run; needs a KK build and Wine on the Mac):
1. Confirm libvulkan_kosmickrisp.dylib and kosmickrisp_icd.json exist.
2. `VK_DRIVER_FILES=<icd> vulkaninfo --summary` shows KosmicKrisp as the device.
3. Run vkcube.exe under the same Wine with the same env; check it renders.
4. Then try a DXVK game using the doom2016-launcher env; compare against the MoltenVK ICD with the same Wine.
