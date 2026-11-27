# Fable Doctor signatures + AION2 CPUID shim (2026-10-29)
## Current state
- malagic99/fable (MIT, Swift app): Sources/Fable/Components/GameDoctor.swift has 29 log rules (needles any-match + vetoes), crashSignature (int3 family), cross-backend rule: same int3 on 2 backends => protector, stop switching. GameRecipeCatalog.swift has only 5 recipes (Balatro, DEATHLOOP, SS2, Ready or Not, STALKER 2) — nothing new for us.
- We had NO lab failure classifier. Added `tools/lab-classify.py` (30 rules ported + local: vaalloc-fail, rsp0-exception-loop, unimplemented-func, vk-surface-missing); `game-lab.py run` now writes `failure_classes` in result json. Test: tests/lab-classify-test.sh (in tests.list).
- Run vs existing lab/*/ logs (21): only `vaalloc-fail` fires (1046930 Underlords, large 128MB-2GB reservations failing = address-space probe, informational). winebth ZwLoadDriver is benign noise; not a rule.
## Yuki-fox/aion2-wine-compat
- compat_cpuid.dylib, x86_64, injected via STEAM_DYLD_INSERT_LIBRARIES (NotProton). Fixes AION 2 NCGuard trampoline: 64->32 far transition for CPUID at 0xFFFFFFFE, faults before saving RSP, exception recovery sets RSP=0, Wine loops faulting (splash hang, high CPU). Shim interposes Wine sigaction, matches exact trampoline bytes, reproduces regs.
- Highly specific (byte match + frame offsets): does NOT generalize. Signature to watch in our logs: repeated faults with RSP=0 (rule rsp0-exception-loop) or high CPU at splash.
- Owned games: none currently hang at a protector splash in lab logs (games.tsv blockers are layer/anticheat, not this). No DYLD shim worth building now; revisit only if a log fires rsp0-exception-loop.
## Key links
https://github.com/malagic99/fable  https://github.com/Yuki-fox/aion2-wine-compat
