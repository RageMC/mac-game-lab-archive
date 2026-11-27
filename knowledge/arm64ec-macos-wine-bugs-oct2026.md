# ARM64EC-on-macOS Wine bugs (WineHQ Bugzilla, filed 2026-10-24 by one reporter)
ARM64EC Wine (x64 game code run by FEX as ARM64EC emulator) on Apple Silicon hits macOS-specific problems. Six fresh bugs (all UNCONFIRMED 2026-10-29):
- 60568 winnt.h: clang defines __x86_64__ for ARM64EC, so ReadAcquire/WriteRelease become plain ldr/str (no ldar/stlr). Any cross-thread handoff in ARM64EC modules is unordered.
- 60569 wined3d cs.c: command-stream queue head/tail plain loads → TF2 (D3D9, tf_win64) crashes in wined3d_cs_exec_unmap (NULL+0xc8) on ARM64. Fix = acquire loads.
- 60570 winegcc: ARM64EC modules linked without 64K section alignment.
- 60571 ntdll: 16K host pages — guard-page fault in lowest host page of thread stack is not treated as stack overflow (HotSpot StackOverflowError dies with EXCEPTION_GUARD_PAGE).
- 60572 ntdll: 16K host pages — MEM_DECOMMIT of 4K pages sharing a host page with committed ones keeps stale data (should read zero); FEX translation cache gets stale entries → random JIT/Java failures.
- 60573 ntdll: get_core_id_regs_arm64() is a stub on macOS → FEX sees ARMv8.0 (no LSE/RCPC, no SSE4.2/AES/AVX2 to guest). macOS exposes hw.optional.arm.FEAT_* sysctls to fill it (M2 Max).
Why it matters: random crashes/hangs in ARM64EC/FEX stacks (athei, hadron, OverPass, CX27 arm64) may be these, not game bugs. Related: [macos28-rosetta-arm64-wine](macos28-rosetta-arm64-wine.md), [wine-builds-kosmickrisp](wine-builds-kosmickrisp.md).
Other fresh bugs seen: 60529/60530 (winmm waveOutGetVolume / resampledmo E_NOTIMPL, MTGO audio), 60544 vkd3d null SRV cube, 35456 winemac child window.
Open: do patches attached? Reporter's Wine tree (read bug attachments) could be applied to a scratch Wine build to test TF2/FEX.

## Follow-up 2026-10-29 (patch hunt)
- Bugs 60568-60573 have NO attachments (REST /attachment empty) and a single comment each; no diffs, only prose fixes. Reporter's tree not published. Wineserver not running at check time.
- Fix recipes from the comments (must be written by hand against Wine 11.20/master 840a939):
  - 60568 include/winnt.h: skip the `__x86_64__||__i386__` plain-access branch when `__arm64ec__` is defined (use __atomic_* path). Full rebuild of all ARM64EC PE modules. Check: cs.o has ldar/stlr.
  - 60569 dlls/wined3d/cs.c: use ReadAcquire for head/tail in wined3d_cs_queue_is_empty(), wined3d_cs_queue_require_space(), and the finish-path drain loop.
  - 60571 dlls/ntdll/unix/virtual.c virtual_handle_fault(): pass the fault address (not host-page-rounded `page`) to is_inside_thread_stack().
  - 60572 virtual.c decommit: zero partially covered host pages (16K) during MEM_DECOMMIT; beware host pages that also hold executable code. Test: commit 64K, fill, decommit unaligned range, recommit, count nonzero.
  - 60573 dlls/ntdll/unix/system.c get_core_id_regs_arm64(): build ID_AA64* regs from sysctl hw.optional.arm.FEAT_* (LSE, LRCPC, LRCPC2, AES, SHA256, FP16, BTI), hw.cachelinesize; leave PAC/MTE/SVE/SME zero.
  - 60570 winegcc: 64K section alignment for ARM64EC modules.
- athei/mach9 repo has pins/wine-src.ref, docs/building.md (Rust launcher, brew-formulae pins); local build needs llvm-mingw (not installed), so a scratch build is a multi-hour job.
- Test plan: build Wine 11.20 ARM64X in a scratch dir from wine-src.ref, baseline vs patched, new prefix; TF2 d3d9 (tf_win64, WINE_COMPATDB='exe=tf_win64.exe;d3d9=wined3d') crash count over N runs; FEX features via registry CentralProcessor CP 40xx / FEX log.

## Scratch build result 2026-10-31 (~/src/scratch-arm64ec)
- Trees: src-base (athei wine, 00039fa + local virtual.c read_own_memory tweak), src-patched = base + 60568 (winnt.h), 60569 (cs.c ReadAcquire), 60571+60572 (virtual.c). Builds: build-base, build-patched via build.sh (arm64ec,aarch64,i386, reduced deps). Both build OK.
- 60573 NOT needed: athei tree already has a macOS get_core_id_regs_arm64() (has_feature() based, system.c ~2128). Stub only on other OSes.
- 60570 (winegcc 64K align) not attempted.
- Pitfall: put llvm-mingw FIRST in PATH. Brew's GNU x86_64-w64-mingw32-gcc shadows it and arm64ec objects fail with "Assembler messages: junk at end of line".
- Verified: cs.o (arm64ec) ldar/ldapr count base 0 -> patched 17 (60568+60569 effective).
- NOT verified: runtime. build-*/wine fails "loader must run from the signed wine.app with the cross-architecture entitlement" - bundle-wine.sh signs with a provisioning profile + the user's Apple identity (mach9/signing). 60571/60572 runtime test ready: ~/src/scratch-arm64ec-tmp/t/decommit.exe (aarch64 PE, prints nonzero count; expect >0 base, 0 patched).
