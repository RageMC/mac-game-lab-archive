# M1 (Apple7) Metal pitfalls + Wine foreign-thread hang (2026-10-29)
Source: partprogramming09/m1-gpu-translation-notes (Mullion author's notes; measured on M1 Pro, macOS 27.0.1). M1/M1 Pro/Max/Ultra = Apple7, M2 = Apple8, M3/M4 = Apple9, M5 = Apple10.
- 64-bit atomics: none on Apple7 (compile error "Unsupported i64 atomic"); Apple8 only ulong min/max. Emulation via locks; compiler can crash on joined 32-bit loads. Matters for D3D12 SM6.6 64-bit atomics (Nanite-like UE5 paths).
- Samplers: argument-buffer limit 1024 distinct on M1 (Apple table 996); past it new samplers silently sample wrong. Fix = round LOD clamps to 1/64 steps and aniso to pow2 so duplicates merge. Candidate for DXMT/D3DMetal-with-many-samplers games.
- Texture view type mismatch (2D read as 2D array): returns layer0/mip0 silently. Fix: always declare arrays.
- globallycoherent buffers between threadgroups (Nanite culling queues) stall on M1; device-scope fence before group sync fixes (20-63% cost).
- Mesh pipelines can't be in ICBs and 4GiB mesh memory per draw below Apple9; half sin/cos imprecise; spinning on locks gets cut by macOS.
- Mullion: 143/244 -> 318/322 tests on M1 Pro with 22 PRs (dttdrv/mullion).
## Wine foreign-thread hang (highball-engine#23)
D3DMetal faulting on a libdispatch worker (AGXMetalG14X residency set commit, NULL+0x14) -> Wine segv_handler calls NtCurrentTeb() (NULL on non-Wine thread) -> faults again forever = 100% CPU hang, not a crash. Fix: on macOS check TEB in segv/trap/fpe handlers, restore default action and return so process crashes with a real report. WineHQ master probably also uncovered. Useful to explain "game hangs at 100% CPU, no crash log" reports.
## Other
Sikarugir wine PR#4: WINE_LARGE_ADDRESS_AWARE=0 env to force non-LAA range for FreeArc installers that spin (unsigned midpoint overflow).
### highball-engine#23 local check (2026-10-29)
- Issue still open, patch only in Highball's fork (CX 26.3-based, proposed 0028). Affects Wine 10/11 CX engines with D3DMetal 4.0b3; reproduced on D3D12 (GravityMark), D3D11 fine.
- ~/src/scratch-arm64ec/src-{base,patched} (arm64ec Wine tree) segv/trap/fpe handlers have NO NtCurrentTeb guard (init_handler/save_context run first) -> unpatched. No CX-source tree exists locally; CrossOver Preview ntdll.so (x86_64-unix) is binary only, patch presence not verifiable without a repro (needs a D3D12 foreign-thread fault; none known on an M-series we can trigger safely).
- Relation to Deadlock NotProton#264: #264 reports a *crash* before the intro video, not a 100%-CPU hang, so this bug is not the cause unless reporters see a stuck process. Treat as separate; if a #264-like report says "hangs at 100% CPU, no crash log" -> this foreign-thread fault.
