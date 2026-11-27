# Late finds 2026-10-29
- MacGameFix PR#29 (Spider-Man 2, CX26.3 D3DMetal 3): D3DMetal 3 keeps D3D12 vtables in memory Wine doesn't manage, so VirtualProtect-based vtable hooks fail silently (T-pose characters). Fix = private copy of device vtable (128 slots + 2 words before). Copying command-list vtables crashed in <60s (3/3). Volumetric fog blocks remain. D3DMetal 4 vtables are writable -> normal hook path (untested). Lesson: any hook-based fix (MacGameFix style) must handle non-writable D3DMetal 3 vtables.
- hadron PR#94: FEX self-modifying-code tracking must use host 16K page size; on M4 stale translations ran old code (Electron 42.7 RegExp bug). Relevant to Wine x86 games with SMC/packers.
- highball-db#316: Bloody Spell (M1, d3dmetal, macOS 27.0.1) title-screen fonts need Microsoft core fonts installed in bottle.
- MoltenVK PR#2771: WIP ray tracing via Metal, env-gated.
- limina mesa-kk: KosmicKrisp fork with 136 extra commits, regularly rebased (liminavm/mesa).
- Superd22/macos-steam: plan to use native macOS Steam client for Steamworks with CrossOver, no Windows Steam.
