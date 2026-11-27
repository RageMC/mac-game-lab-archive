# Wine macOS VM placement + overlay finds (2026-10-29)
- Low-address allocs: LuaJIT (BELOW, 250680) calls NtAllocateVirtualMemory ZeroBits=1 (<2GiB) 128MiB; on Wine macOS top-down requests landed below 4GB first, filling the low area -> alloc fails -> luaL_newstate NULL -> crash. hadron PR #108 (Wine 11.18 patch): top-down tries >4GB first like Windows, falls back low. Unconfirmed in-game (reporter M1 Max). Check whether NotProton/CX 26.3 Wine has same placement (test: reserve 8x512MB MEM_TOP_DOWN, print addresses).
- Fixed-address reservations (PS4 ports e.g. wipeout_pc) fail on CrossOver mac with error 487; same family as WINE_RESERVE / mach_vm_map issues (see macos-wine-sync-and-rosetta-traps.md).
- mtld3d native d3d9.dll next to exe: Steam overlay UI never starts (gameoverlayui64.exe not spawned). Put d3d9.dll in prefix system32 (back up CX original) + keep per-app override. Likely applies to DXMT native DLL route too.
- mtld3d 0.13/0.15: Mirror's Edge (32-bit) on CX Preview 27.0.0.41073 ARM64/FEX: FEX_X87REDUCEDPRECISION=1 + MTLD3D_CONFIG=color.hdr.enable=false; better than WineD3D.
- Denuvo AoE2 DE (update 177723): anti-tamper uses direct syscall NtAllocateVirtualMemory; ETW stubs not cause. Blocker.
- KosmicKrisp has no Mesa disk shader cache (RPCS3 #19986): shader-heavy apps recompile each launch; KK fixed a MoltenVK lighting bug.

## mtld3d overlay workaround (issue #1192, checked 2026-10-29)
- athei/mtld3d#1192 (open, no replies): CX 26.3, mtld3d 0.15.1 x64, Garry's Mod. d3d9.dll beside exe -> Steam never spawns gameoverlayui64.exe. Fix: back up CX system32\d3d9.dll, rename game-folder d3d9.dll to .bak, copy mtld3d d3d9.dll to prefix system32, keep per-app d3d9=native. Unconfirmed: leftover copy beside exe; 32-bit/syswow64; game updates may restore the exe-side DLL. Only 1 game tested.
- Local: no Steam game with native d3d*.dll exists in any bottle (searched steamapps/common); GMod/TF2 not installed. Not testable here; wineserver was not running (only leftover winedevice).
