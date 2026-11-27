# D3DMetal on upstream Wine (MacX findings, 2026-10-29)
Source: github.com/Anshul7122/macx docs/HOW-IT-WORKS.md (Wine 11.18 patches). D3DMetal redist assumes CrossOver-flavored Wine; six gaps on upstream:
1. D3DMetal DLLs import `__wine_unix_call` (removed upstream -> `__wine_unix_call_dispatcher`). Fix: shim ntdlx.dll + same-length import-table rewrite.
2. Needs exported `macdrv_functions` table (10 slots, CrossOver/Wine7 window-data layout) from winemac.drv.
3. Hard one: upstream switches %gs to TEB while Windows code runs; D3DMetal native code is called directly (Win ABI) so pthread_setname_np sees NULL self -> crash. Fix: keep %gs on macOS TSD ("CrossOver mode"), TEB via slot 6 (gs:0x30), TLS array slot 11 (gs:0x58); slot 12 (gs:0x60 PEB) swapped at boundaries because libc localtime() uses it (corrupted PEB->ProcessHeap). TLS array must also be written to gs:0x58 at thread start (Rockstar launcher crash).
4. d3d12.so/dxgi.so must be symlinks to libd3dshared.dylib (copies -> separate globals -> NULL dispatch).
5. GTA V Enhanced needs Agility SDK: d3d12core.dll loaded + D3D12GetInterface (ID3D12SDKConfiguration1/DeviceFactory) via wrapper d3d12.dll (real renamed d3dmt.dll).
6. Social Club overlay VirtualQuery-validates ExecuteCommandLists/Signal vtable slots 10/14; D3DMetal is Mach-O = MEM_FREE -> repoint vtable at PE thunks (vm_protect via unix lib).
Relevance: explains why only CX Wine runs D3DMetal; our Wine-source builds (Archway macdrv_functions, OverPass) hit same items. Result: GTA V Enhanced DX12 High 45-48fps on M4 Air. Open: do the same fixes matter for NotProton (FEX/arm64)? %gs is x86-64 only.
Also: ferry (NandishwarSingh) = plan-only open D3D12->Metal 4 layer; check for code later.

## Checked against our CX/NotProton setup (2026-10-29, scratch bottle probe, no game running)
Fetched Anshul7122/macx (engine/wine-patches 0001 macdrv_functions, 0002 ntdll gsbase; engine/bridge/d3d12wrap.c; engine/tests/d3d12caps.c). Built macx's d3d12caps.c with mingw (`-mwindows -municode -static ... -ld3d12 -ldxgi -ldxguid -luuid`), ran in ~/dxmt230/scratch/bottles-cx/probe on CX Preview 20261015 (M1 Max), copy in ~/scratch-macx/.
- `D3D12GetInterface` export: **MISSING on D3DMetal 3.0** (CX_GRAPHICS_BACKEND_VERSION=3, lib/apple_gptk3) but **present on 4.0b3** (default, lib/apple_gptk; `strings` also shows it). So macx's Agility-SDK d3d12 wrapper only matters for stable CX 26.3 (not installed); on Preview/NotProton it's already native. Remaining untested: whether 4.0b3's D3D12GetInterface returns working ID3D12SDKConfiguration1/DeviceFactory (would need a game or a small test).
- macdrv_functions 10-slot layout and %gs "CrossOver mode" patches: only needed when building upstream Wine; CX's Wine already has them. No effect on our failing games. NotProton is FEX/arm64 (no %gs issue).
- Overlay vtable thunks: only relevant to Social Club (GTA V Enhanced); not DS2.
- Verdict: none of the items fixes DS2 (its failure is tearing/depth-bounds caps on D3DMetal 3.0, see d3d12-caps-probe.md). Optional follow-up if stable CX 26.3 is ever used: drop macx's d3d12wrap into a scratch bottle for Agility-SDK games.

## Gap #7 (2026-10-29): unwinder skips personality routines in builtin modules — NO small patch exists
- Symptom: `fixme:seh:virtual_unwind calling personality routine in system library not supported yet`; handler disabled, Apple forwarders throw (frankea/Whisky#163).
- Issue comment: upstream, CX24 (wine 9.0) and CX25 (wine 10.0) all carry the same fixme; CodeWeavers never implemented it. So CrossOver/Gcenx/Cuvee/MythicApp have no such patch (Cuvee, Gcenx not mentioned in the issue; Whisky chose a CX-source gptk engine instead of porting an unwinder).
- Only related change found: dappermint/winecx (branch `wine1119`, used by dappermint/winecx-gptk) commit "ntdll: don't call a foreign personality routine as an SEH handler" — `virtual_unwind()` left the module pointer uninitialised, so for faults in Mach-O code Wine called a libunwind personality routine as a Windows SEH handler. This is a guard (don't call), not personality support. Not in winecx-gptk `patches/` (empty); commit not located in first history page, diff NOT recorded.
- Not tested: no scratch Wine build made. Next, only if needed: find that commit on older pages of github.com/dappermint/winecx/commits/wine1119.
- Sources: https://github.com/frankea/Whisky/issues/163 , https://github.com/dappermint/winecx-gptk
