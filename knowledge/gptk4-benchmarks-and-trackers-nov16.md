# GPTK4 beta benchmarks and tracker finds (2026-11-16)
- Macworld (M4 Pro 24GB, same settings both): GTA V medium-high 2K 106→176 fps (GPTK3→GPTK4 beta); RDR2 60→75. Use as upper-bound reference, not M1 Max parity. Src: macworld.com/article/3189951
- GPTK 4 beta 3 README lists 5 env vars; D3DMetal uses Metal 4 backend by default on macOS 27, D3DM_MTL4=0 selects Metal 3 (secondhand via Apple forum 852816, see apple-forum-d3dmetal-bugs-2026.md).
- highball-db #973: Back 4 Blood fails to launch on d3dmetal M1/macOS 27.2 (anti-cheat; offline single-player reportedly works). YAAGL #787: HoYoProtect blocks ZZZ. Both anti-cheat dead ends.
- YAAGL #775 shows an ARM64 Wine/FEX/DXMT external-runtime pattern (no runtime bundled).
- Search note: search/issues for "dxmt+fix","crossover+d3dmetal+fix" updated:>2d now mostly returns already-known or off-topic repos.
