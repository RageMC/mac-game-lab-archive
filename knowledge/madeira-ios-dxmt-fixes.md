# Madeira (iPhone FEX+Wine+DXMT) fixes that carry over to macOS (2026-10-30)
- DXMT: SRV GetDesc must return resolved MipLevels when created with -1 (DS3 crash c0000005 at alloc NULL). Upstream 3Shain main lacks it (checked 2026-10-30). Task queued.
- ARM64EC ntdll: leaving syscall callback on [exec-req] return path (willfaust/wine #18) – anti-tamper code crash; check our arm64ec-patches.
- Builtin xinput1_3 should win over game-folder copy (wine #19) – gamepad invisible otherwise.
- FEX hot SMC pages (FEX_HOT_SMC_PAGES=2) and SMC watchdog counting only identical back-to-back faults (Madeira #148): relevant to NotProton FEX SMC pattern.
- DXMT opt-in perf flags DXMT_CMDLIST_KEEP_BLOCK / DXMT_DYN_KEEP (willfaust/dxmt #42/#43), Wine MADEIRA_CS_X64/TLS_X64 fastpaths (wine #50) – untested ideas.
- Pocket Games engine repo publishes Wine 11.4+DXMT source snapshots daily.
Sources: github.com/meshoklv/madeira-kit docs/{bugs-and-fixes,upstream}.md
