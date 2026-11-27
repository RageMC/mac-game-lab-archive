# D3DMetal/CrossOver probes (split from d3dmetal-crossover.md 2026-10-29)
Probe results on CX Preview 20261015 / 26.3: HDR colour space, D3D12 vtable writability, Metro Redux FSR fix. Parent: d3dmetal-crossover.md

## HDR10 colour space probe (2026-10-28)
tholtman1-del/witcher3-mac-hdr-fix: CX 26.3 + macOS 27 + XDR MBP, Witcher 3 DX12 (GOG 5.00b) always picks HDR (washed out, no menu option, HdrEnabled=false in dx12user.settings is rewritten); fix = proxy dinput8.dll answering colour space SDR + per-exe override. Repo doesn't say if other DX12 games are hit.
Local probe tools/hdrprobe-src/hdrprobe.c (IDXGIOutput6::GetDesc1) on CX Preview 27 (M1 Max, probe bottle, d3dmetal and dxmt backends): ColorSpace=0 (sRGB), 8-bit, MaxLum 100 on both. So no HDR10 reported here via GetDesc1. Caveats: the d3dmetal run listed adapter "AMD Compatibility Mode" (Wine's DXGI, maybe not D3DMetal's); a game may instead use swapchain CheckColorSpaceSupport; macOS display HDR setting/CX26.3/macOS 27 not matched. Inconclusive for 26.3. Re-run: `wine --bottle probe C:\hdrprobe.exe` with CX_BOTTLE_PATH=~/dxmt230/scratch/bottles-cx, exe in tools/hdrprobe-bin.
Owned DX12 games: none affected (owned: Terraria, Necesse, tModLoader, Geometry Dash = not DX12; Enshrouded = Vulkan; AION 2 = anti-cheat blocked).

## D3D12 vtable writability probe (2026-10-29, CX Preview 20261015, M1 Max, no game running)
Context: MacGameFix PR#29 (https://github.com/MathiasKowoll/MacGameFix/pull/29) - on D3DMetal 3 VirtualProtect on D3D12 vtables fails silently so hooks never apply; fix = private vtable copy (device only: 128 slots + 2 words before; command-list copy crashed 3/3). PR page lists no per-hook file details (only check-builds.sh/test-installers.sh), so which fixes/ hooks patch vtables is unverified; any hook that patches a D3D12 vtable in place is affected on D3DMetal 3. PR did not retest D3DMetal 4.
Probe: ~/dxmt230/vtprobe-src/vtprobe.cpp -> ~/dxmt230/vtprobe-out/vtprobe.exe (mingw; D3D12CreateDevice, then VirtualQuery+VirtualProtect(RW) on Device/CommandQueue/GraphicsCommandList vtables). Run like d3d12-caps-probe.md; results in vtprobe-out/ver3.txt, ver4.txt.
| Version | VirtualQuery | VirtualProtect(RW) | Self-write slot0 |
|---|---|---|---|
| D3DMetal 4.0b3 (default / CX_GRAPHICS_BACKEND_VERSION=4) | vtables 0x6ffffe6fb000 (low-Wine-managed range), state COMMIT, prot 8 (WRITECOPY), 3000 bytes; all 3 vtables share one region | OK for Device, Queue, CmdList | OK |
| D3DMetal 3.0 (VERSION=3, apple_gptk3, emulates stable CX 26.3) | vtables ~0x20ef13xxx, state FREE (0x10000), prot 1 = memory Wine doesn't track | FAILS err 87 (INVALID_PARAMETER) on all three, RWX too | n/a |
=> Confirms PR#29 on D3DMetal 3 and shows D3DMetal 4 vtables ARE writable (in-place hooks work, incl. command lists, so no private-copy workaround needed). Hooks must still fall back to a private copy when VirtualProtect fails (stable CX 26.3 users). Caveat: only VirtualProtect/self-write tested, not a real hook inside a game.

## Metro 2033/Last Light Redux next-gen: FSR null-device crash + dinput8 proxy (2026-10-29)
- Not owned (no appmanifest 286690/287390), so untested. Source of amithm3/metro2033-redux-nextgen-crossover-fix dinput8.c read (clean): forwards DirectInput8Create to system dinput8, a thread polls up to 30 s for 12 expected bytes at metro.exe RVA 0x831E1F (`80 3D F5 31 7A 00 00 48 8B D9 0F 85`) and flips byte 0 0x80->0x83 (cmp byte -> cmp dword) so FSR setup is skipped when the D3D11->D3D12 bridge failed. Only log file I/O; no network. metro.exe is SteamStub-encrypted, hence in-memory patching after decrypt.
- Pattern: game's FSR init derefs a NULL D3D12 device after the bridge fails -> page fault read 0. Task's crash RVA 0x831E55 is 0x36 past the patched check, consistent with the same function. Patch is build-specific (hash 7c35095f...); a game update makes it a no-op.
- Needs: owned copy + CrossOver 26.3 launch with dinput8=native,builtin. Build from dinput8.c (mingw) rather than using the prebuilt DLL.
