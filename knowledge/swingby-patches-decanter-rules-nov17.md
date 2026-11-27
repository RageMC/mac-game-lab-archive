# Swingby Wine patches vs our NotProton Wine; Decanter engine->renderer rules (2026-11-17)
Sources: https://github.com/tsukasa-art/swingby-wine (SWINGBY_PATCHES.md, commits 0491875 / e9a93b3 / b585585, fetched via gh api .diff), https://github.com/ricardothesillyllama/Decanter (Sources/DecanterKit/Detection.swift L160-300, docs/TROUBLESHOOTING.md, docs/RUNTIMES.md).

## Swingby patches (Wine 10.0 base, all "Core Required")
1. wow64cpu `0491875` (dlls/wow64cpu/cpu.c): detect Rosetta via NtQuerySystemInformation(SystemProcessorBrandString) containing "VirtualApple" -> global wukiyo_is_rosetta. Under Rosetta the 32->64 thunk is a far CALL (ff /3, modrm 0x1d) into a 9-byte 64-bit stub (`add $8,%esp; jmp *0(%rip)`) instead of `ljmp`; syscall_32to64/unix_call_32to64 replace `ljmp *(%r14)` with a pushed {offset,cs} + `lretq` ("Rosetta does not switch mode on a far jmp, only far call/return"). Ported from Sikarugir/CrossOver binaries.
2. ntdll `e9a93b3` (dlls/ntdll/unix/virtual.c map_file_into_view, __APPLE__ only): mmap file sections WITHOUT PROT_EXEC (macOS/AMFI refuses file-backed MAP_SHARED|PROT_EXEC), then mprotect(prot|PROT_EXEC) at `done:`. Fixes PAGE_EXECUTE_READ sections (CD-protected/packed titles). Ported from Sikarugir/CrossOver "Avoid mmap() failures ... PROT_EXEC" + "Always rely on mprotect()".
3. ntdll `b585585` (dlls/ntdll/loader.c LdrResolveDelayLoadedAPI): temporarily make delay-IAT page writable (NtProtectVirtualMemory) before writing the module handle / function pointer; binutils >=2.43 emits delay IAT read-only (ld bug 32675).
Also (gated): SWINGBY_CPU_LIMIT=<n> caps reported processor count (system.c 7de1f62f3d7).

## Comparison with our runner crossover-27.0.0.41073-fex (binary check, objdump)
- wow64cpu.dll: SAME logic already present. `cmpl $0,<flag>; jne` -> `subq $0x10,%rsp ... lretq` branch in both syscall_32to64 (0x7a4011ac-cd) and unix_call_32to64, flag tested again at 2 more sites; string "VirtualApple" present. No gap -> nothing to port; swingby is a port of the CX code.
- ntdll.dll LdrResolveDelayLoadedAPI: NO NtProtectVirtualMemory call (only LdrLoadDll/LdrGetProcedureAddress) -> patch 3 absent. Matters only for exes linked with binutils>=2.43 (mingw-built) with a read-only delay IAT; low priority, trigger: 32/64-bit game crashing in LdrResolveDelayLoadedAPI.
- ntdll.so map_file_into_view PROT_EXEC/mprotect: NOT verified (needs disassembly of a stripped .so); the patch's own text says it came from CX, so likely present. Unverified.
- Not built/tested: no scratch Wine tree built (CX Wine source not on disk, swingby is Wine 10.0 base, different from CX 27); no game run. Static comparison only.

## Decanter engine -> renderer rules (candidate GAME-COMPAT/engine rows)
- Unity 6 (UnityPlayer 6000.x): only DXMT works (measured M2, macOS 26: DXVK1.10.3/MoltenVK device creation fails at every FL; D3DMetal lacks ID3D11Fence, ID3D11Multithread, D3D11On12 -> "InitializeEngineGraphics failed"; WineD3D cannot create device). DXMT needs Wine whose Mac driver is a dylib AND exports macdrv_functions (GPTK exports but is a bundle; mainline dylib exports nothing; Gcenx Sikarugir Wine 10 is both). GpuFence::Create 0x80004005 is logged, non-fatal. Unity 2022 and earlier fine on any backend.
- Unity (IL2CPP/Mono), Unreal, Godot, 64-bit: D3DMetal (GPTK) default; D3D12 only counts if D3D12/D3D12Core.dll (Agility SDK) ships beside the exe (Unity/Unreal link d3d12.dll optionally; every Unity 6000 imports it, no 2018/19 does).
- Game plays video (FMV/cutscenes: mp4 webm mov avi mkv bk2 usm ogv wmv): D3DMetal lacks ID3D11Multithread -> E_NOINTERFACE on video; route to WineD3D.
- 32-bit: mainline Wine 11 (not GPTK 2022-era Wine) + DXVK 1.10.3; GPTK's 32-bit side cannot reach its bundled GStreamer -> no video.
- Ren'Py / RPG Maker NW.js (2D, chromium/SDL): WineD3D (DXVK buys nothing, avoids Vulkan surface bugs).
- Default non-modern: Wine + DXVK 1.10.3 (DXVK 2.x/3.x need Vulkan 1.3 features MoltenVK lacks). Black/garbled 3D: try DXVK 1.10.3 then WineD3D.
- Kernel anti-cheat (EasyAntiCheat, BattlEye files beside the game) = certain no-go; detected from the directory listing.
- Missing/partial Wine builds fail silently (libfreetype without its 4 deps -> no text; fonts need MS PGothic/Segoe UI/SimSun aliases).
Caveat: Decanter's measurements are on M2/macOS 26 with its own Wine builds, not our CX27/NotProton lanes; our own lab data wins where it conflicts (e.g. we run DXVK-free DXMT/D3DMetal lanes).
