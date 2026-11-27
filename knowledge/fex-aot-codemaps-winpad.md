# FEX ahead-of-time (AOT) code maps (WinPad, 2026-10-30)
- WinPad PR #97 (Chlupiq): records which x86 blocks FEX ran (code maps), then precompiles them offline with FEXOfflineCompiler into a dylib the iPad app loads, avoiding JIT cost.
- Relevance to Mac: FEX-under-Wine games could skip JIT warmup stutter if the same approach were used; unverified on macOS (iOS bans JIT, which is why they do it).
- Open: does NotProton/FEX on macOS have a code-cache option? Check FEX `FEX_...CACHE` settings.
