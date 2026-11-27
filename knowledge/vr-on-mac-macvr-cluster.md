# PC VR on Mac via NotProton (MacVR/varbor cluster, found 2026-10-30)
- Stack: game -> OpenComposite (OpenVR->OpenXR) -> wineopenxr bridge -> native OpenXR runtime (WiVRn/Monado, OXRSys, Basalt+ALVR) -> VideoToolbox HEVC -> Quest. Many parallel repos (see SOURCES 10-30).
- Measured (orchardxr/varbor docs/ab-alyx.md, M4 Max): Alyx 66.5 fps (stock CX DXMT + bridge copy) vs 69.6 (patched DXMT, SteamVR ref); GPU 13.95 vs 8.45 ms, unexplained. Mac WiVRn M2P 85-88 ms vs Linux 70-75.
- NotProton run script facts (1.2.1, CX 27.0.0.41073): game env rebuilt from explicit --env list (only Steam*, CX_GRAPHICS*, D3DM_*, DXMT_*, DXVK_*, FEX_*, MTL_*, ROSETTA_*, WINE*, STEAM_COMPAT_*). Launch options like FOO=1 %command% reach run but NOT the game. Game runs as LaunchServices app via 'open -n -W -a launcher.app', not child of run. steam.exe shim prunes other dll/so in Steam bridge dir; HOME/XDG_CONFIG_HOME absent in Wine env.
- Metal HUD fps without overlay: MTL_HUD_LOG_ENABLED=1, frame counter in os_log 'metal-HUD:'.
- NikNakk/dxmt macos-xr-native-sharing: DXMT wraps native textures (zero copy) + MTLSharedEvent fences; possible reuse for IOSurface sharing.
- Not relevant to non-VR games except the env pass-list trap.

## Verified 2026-10-30: NotProton run env filter
- Confirmed in notproton-fex-41073/run ~l.1877: launch-option env is forwarded only if it matches CX_APPLEGPTK_LIBD3DSHARED_PATH, Steam*, CX_GRAPHICS*, D3DM_*, DXMT_*, DXVK_*, FEX_*, MTL_*, ROSETTA_*; plus fixed --env list (WINEMSYNC, WINEDLLOVERRIDES, WINEDEBUG, WINEPREFIX, WINESERVER, WINEDLLPATH, STEAM_COMPAT_*). Generic WINE* is NOT forwarded (finding slightly overstated).
- Dropped via launch options: MVK_CONFIG_*, WINEOSYNC, WINE_LARGE_ADDRESS_AWARE, PULSE_LATENCY_MSEC, CX_BOTTLE_PATH (non-GRAPHICS), VKD3D_*, SDL_*. Use `launchctl setenv` (~/game-env.sh, local.game-env LaunchAgent, already used for FSR4_*/D3DM_*) for these; none currently set (launchctl getenv empty). They are only in GAME-COMPAT as Whisky-era notes, not NotProton-tested; left unset globally to avoid affecting other games. Test: tests/notproton-env-passthrough.sh.
