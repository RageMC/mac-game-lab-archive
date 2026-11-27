# crossfree + mach9 per-game rules (2026-11-17)
- crossfree (LitHaxor, MIT, macOS 26.4+) wraps athei/mach9's signed arm64 Wine; FEX does x86/x64->arm64 (no Rosetta). Graphics: DXMT (D3D10/11), vkd3d-proton (D3D12, KosmicKrisp/MoltenVK), mtld3d (D3D9->Metal; DXMT/D3DMetal have no D3D9). (src: https://github.com/LitHaxor/crossfree , docs/ARCHITECTURE.md)
- Per-game rule = exe + d3d9 backend + dxgi + env entries. Example: Rise of Nations: d3d9=wined3d, FEX_HARDWARE_TSO=0. Launcher refuses env vars that duplicate settings it owns (e.g. WINEDLLOVERRIDES). (src: crates/launcher/src/profile.rs)
- Open question: is FEX_HARDWARE_TSO=0 relevant to our FEX/Rosetta lanes? mach9 compatdb may hold more per-game rules worth mining.
