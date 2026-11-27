# KosmicKrisp vs MoltenVK on Enshrouded (nivogli, MoltenVK #2841, 2026-10-30)
M5 Pro, macOS 27.2, Enshrouded 26082781, FSR3 Balanced: KK 27.6 FPS vs MoltenVK 60.4 FPS, both ~95% GPU-bound.
- Compute dispatches ~2.1x slower on KK (40.7 vs 19.2 ms/frame); single-workgroup dispatches 2.55x; cs_main_post_upscale 12x. KK's MSL is 4-10x longer (64-bit address math + robust-buffer bounds checks on every load).
- Not the cause: narrowing KK_WORKAROUND_14 multiply guards, native simd reductions (-8% compute, no FPS change), 32-bit loop counter.
- ~34 vkCmdDraw*IndirectCount/frame; KK encodes one Metal draw per maxDrawCount slot = 125k slots/frame, 99% empty; capping at 512 gave +12% FPS.
- Capture tip: GFXRECON_MEMORY_TRACKING_MODE=unassisted (page-guard mode kills game under Wine/FEX).
- Meaning for us: stay on MoltenVK for Enshrouded; KK not competitive yet on M-series for heavy compute games. Watch for kk: GitLab issues.
# D9VK on KosmicKrisp works for 32-bit D3D9 (justsaiiint/game-of-thrones-macos)
Sikarugir Wine 11.0 + D9VK 1.10.3-async + KK 26.2.99 + Vulkan loader 1.4.350; env CX_LIBVULKAN, VK_DRIVER_FILES, VK_ICD_FILENAMES; WINEDLLOVERRIDES=d3d9=n,b; clear builtin marker on game-local d3d9.dll; Steam needs -no-cef-sandbox -cef-disable-gpu. Orphaned winedevice.exe helpers need cleanup (LaunchAgent).
# FSR4 on CX26.3 (fsr4-native-macos v2.4)
CX26 moved D3DMetal to lib64/apple_gptk/external; no longer honors D3DMETAL_FRAMEWORK_PATH, so installer patches the in-app D3DMetal binary (original kept as D3DMetal.fsr4-original); re-run after CX updates.
# G29 FFB (karrvel/g29-mac)
Wine macOS iohid backend has no haptics; Apple FF needs HID PID page which G29 lacks; fix = userspace Logitech protocol + SDL2 shim. Verified LFS/Speed Dreams on Whisky.
