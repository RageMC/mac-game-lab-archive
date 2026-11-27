# FEXCore on Darwin: community forks (2026-10-30)
- alamshafil/fexcore-darwin (pushed 2026-10-29): FEX f2b679f6 -> JICA98/Bachata-S4 (Darwin port, BUILD_FEXCORE_ONLY) -> Leviidev/AetherPS4 -> this. Used as in-process guest CPU in a PS5 emulator, no Rosetta, no Linux runtime.
- Fixes in commit 6e6fb13 worth comparing with NotProton's FEX: pthread_jit_write_protect_np(0) re-enabled after each MAP_JIT map and around block compile / call-site patching; 128MB upfront code buffer on macOS; dmb ISHST/ISHLD around code-buffer reuse; lookup-cache L1-only fallback with MAX_L1_ENTRIES 64K to avoid address-space exhaustion with many guest threads; call/ret stack mmap fallback 128/64/32KB; guest RIP <0x10000 or unmapped routed to guest SIGSEGV instead of decoding host memory (KERN_INVALID_ADDRESS); null host branch target falls back to DispatcherLoopTop; Dispatcher InterruptFaultPage offset >12-bit immediate fix; WritePriorityMutex uses std::shared_mutex on Apple.
- Caveat: code is AI-assisted, FEX-Emu rejects such contributions; MIT licence. Related: fex-darwin-double-pop-smc.md, fex-wow64-darwin-low4gb-sogen.md.
# Madeira (iOS Wine+DXMT) ideas for DXMT D3D12 (PRs 13/14)
- RDR2 builds ~5000 arg/CB tables per frame (3.5 of ~14 ms submit thread); reusing identical tables in one command list is an opt-in fix.
- D3D12 bundles: allocators/lists real, ExecuteBundle replays inline (else E_NOTIMPL). D3D11->D3D12 shared textures needed for Media Foundation video. VP9 movies need software decode (VideoToolbox VP9 unavailable to apps).
# Build pitfalls
- Xcode 27 Metal compiler: __metal_atomic_fetch_add_explicit signature changed; use atomic_fetch_add_explicit (matches dxmt main). Homebrew bison/flex keg-only for Wine configure.
- Wine unix modules built on Intel Homebrew carry LC_RPATH /usr/local/lib, searched before DYLD_FALLBACK_LIBRARY_PATH; a stale libgnutls there breaks TLS (Battle.net BLZBNTBTS0000004A). Strip absolute rpaths and re-sign ad hoc.

## Diff review of 6e6fb13 vs NotProton FEX (2026-10-30, read-only; game running, Wine untouched)
- NotProton FEX = binaries only (no source), so comparison is commit-vs-known-bug, not file diff. Diff text read via WebFetch (small-model summary, may omit parts of a large diff).
- W^X: pthread_jit_write_protect_np(0) after MAP_JIT map (CPUBackend.cpp), EnsureJITWritable() in JIT.cpp EmitDetectionString/ClearCache, ScopedJITWriteProtect in AllocatorHooks.h. Not shown inside CompileCode. Relevance: threads/crashes at JIT write (KERN_PROTECTION), NOT POP/SMC.
- dmb: only dmb ISHST before StoreMem/StoreMemPair and ISHLD in Yield (MemoryOps/MiscOps) - memory-ordering, not code-buffer reuse as the earlier note claimed. Not the POP/SMC class.
- NULL branch target: ExitFunctionLink returns DispatcherLoopTop if HostCode==0 (+ Dispatcher/BranchOps cbnz fallbacks); CompileBlock/Frontend return SIGSEGV for guest RIP <0x10000. Could soften "NoExec instruction in entry block: 0" crashes into guest SIGSEGV but does not fix their cause.
- InterruptFaultPage 12-bit immediate: NOT found in fetched diff (only DestroyThread unprotect). Unverified.
- POP/RSP/SMC: nothing in commit touches POPOp/Pop() or RSP-commit order. Verdict: NO match to POPOp/SMC double-pop class (already reproduced in NotProton, see fex-darwin-double-pop-smc.md). Fix there remains the Obelisk POP reorder.
