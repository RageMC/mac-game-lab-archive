# D3D9 on Metal (d9mt/mtld3d) and DualSense BT fix — 2026-10-28
- D3D9 normally runs via DXVK d3d9 → MoltenVK or wined3d. d9mt (jdrly fork of neo773/d9mt-v2) pairs DXVK's D3D9 front-end with a Metal 4 backend: DXSO → dxbc-spirv IR → AIR directly, bridge = fork of DXMT winemetal. 32- and 64-bit. Metal 4 only (macOS 26+). Tested GTA IV, SWTOR (60fps 4K on M5 Max), SWG. Fork adds persistent shader/pipeline caches, async compile, VRAM profiles, macOS 27 fixes.
- athei/mtld3d is a separate D3D9-on-Metal impl (used by RA3 Uprising, ArcheAge Classic wrappers).
- Gain: any old D3D9 game on CX/NotProton could skip MoltenVK. Untested on M1 Max (M5 numbers only).
- DualSense over Bluetooth in Wine: CM_Get_Parent was a stub and bus driver never named BTHENUM, so games sent USB report 0x02 (ignored) instead of BT 0x31 (78 bytes + CRC). MacGamePadFix patched 10 Wine files; successor MacGameFix includes haptics via Wine modules + NotProton controller bridge.
- MacGameVideoFix: MF/winegstreamer needs 2D-capable buffers (mgvf-0001) for MGS Peace Walker pre-rendered cutscenes; green band remains unexplained.

## d9mt tested on M1 Max (2026-10-28)
- No releases; build from source works on macOS 27.2/Xcode (~10 min; scripts fetch-deps, build-llvm-unixside, build-bridge, build-driver ARCH=x64|x86). Needs brew bash.
- CX Preview needs an engine COPY with bridge installed (install-bridge-builtins.sh); WINEDLLPATH alone fails (winemetal.so loaded from engine tree). Override d3d9=n,b.
- Repo benches vs CX default D3D9: perdraw 46.5→9.0ms, bindbench 35.7→3.55, churn 29.6→15.9, pso 6.7→3.7. Stable. Real games untested (none owned).
- mtld3d requires athei/wine-build Wine, not CX → can't A/B inside CX.
- Debug tip: silent exit 66 → run with --cx-log and WINEDEBUG=err+all,+loaddll; grep winemetal.
