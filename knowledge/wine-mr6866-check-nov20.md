# Wine MR 6866 (GSBASE TEB<->macOS TSD swap) presence check, 2026-11-20
Source note: knowledge/cs2-gsbase-wine-mr6866-nov20.md. Commit 3a16aabb (MR 6866).

## Result
- Local CX Wine source (~/src/cxsrc/sources/wine, VERSION 11.17, no git history) does NOT contain the MR 6866 entry/exit swap.
  - dlls/ntdll/unix/signal_x86_64.c: __wine_syscall_dispatcher and __wine_syscall_dispatcher_return load the TEB via %gs:0x30 (macOS) and never swap GSBASE to pthread_teb.
  - The only macOS TEB/TSD handling is mac_thread_gsbase() (stores pthread_teb at TEB+0x320, Instrumentation[0]) and a kernel-stack signal path comment: "on macOS, signal handlers set gsbase to pthread_teb when on the kernel stack".
  - grep for GSBASE/TSD in that file finds no commit-specific swap in user_mode_callback / enter-leave PE code.
- Not verified: the runner's shipped ntdll.so (crossover-27.0.0.41073-fex/CrossOver/lib/wine/x86_64-unix/ntdll.so) is stripped; the source tree is the only evidence. Git history for 3a16aabb is not available locally (no .git in the tree). Gcenx/cyder trees were not cloned (no network step taken).
- Not tested: no CS2 (949230) patch test run. Lab is paused (lab/PAUSE), the user was active, and `game-lab.py can-run` refused (no 'Lab Screen' display). No Wine process was running.

## Decision
- Treat MR 6866 as MISSING from our CX-based runner until a CS2 test proves otherwise. Nothing applied, so knowledge/notproton-overlay.json is unchanged.
- Next step (queued): cherry-pick 3a16aabb onto a scratch copy of the CX Wine tree, build ntdll.so, test CS2 via game-lab when the lab is unpaused and idle.

## Sources
- https://list.winehq.org/archives/list/wine-gitlab@list.winehq.org/thread/6NNYESMJ3UO2A5LZGXJ6ECEYO7TYFYZE (MR 6866 thread, from SOURCES.md 2026-11-20)
- local: ~/src/cxsrc/sources/wine/dlls/ntdll/unix/signal_x86_64.c
