# Launcher wave & CPUID shim (2026-10-29)
- New per-game/per-family launchers keep appearing weekly (Pear, Daeva, MacGacha, Arknights client, Fable, MacNeutron). Common stack: Wine (CX/winecx-gptk or arm64 Wine+FEX) + DXMT or D3DMetal; many now require macOS 27.
- MacNeutron fork DXMTRS (Mac-Neutron/DXMTRS): Rust port plus mtld3d => D3D9-12 on Metal; D3D12 "adaptive frame generation" env MACNEUTRON_FRAMEGEN=1 (=always keeps every frame) added 2026-10-28; SM6.8/FL12_1 reported; not translated: tessellation, mesh/RT shaders, append/consume buffers, UAV counters. Palworld, SMITE 2 (UE5) reported playable. Changes AI-assisted, never upstreamed (DXMT policy).
- Rosetta CPUID gap: 32-bit CPUID check in NC Guard (AION 2) hangs the splash; aion2-wine-compat injects compat_cpuid.dylib. Pattern applicable to other protectors doing 32-bit CPUID/VM checks under Rosetta.
- Fable Doctor heuristic: identical crash on two backends (DXMT vs D3DMetal) => game anti-tamper, not translation bug; stop switching backends.
- Open: test the CPUID shim idea on a Rosetta game with a hang-at-splash protector; read fable recipe catalog format.
