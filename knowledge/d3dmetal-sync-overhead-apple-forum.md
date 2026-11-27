# D3DMetal D3D12 sync overhead (Apple forum 821733) — 2026-10-29
- Reporter David_Akh (M2 Max, CX 26.1 RC, macOS 26.4): Death Stranding 2 shows ~42% frame time in D3DMetal synchronisation (Metal System Trace); many D3DMetal titles seem to pace sync ~30 ms.
- Apple DTS: DXMT (D3D11) vs D3DMetal (D3D12 explicit barriers/fences) not comparable; Rosetta+Wine+D3DMetal overhead mixed; no workaround; asked for GPU traces on FB22426600. Related: FB22285513 (DS2 crash CX26+).
- Implication: D3D12 titles are bounded by D3DMetal sync; for D3D11 titles prefer DXMT. Open: does GPTK 4 (Metal 4) reduce it? Test with Metal System Trace on a D3D12 game.
- Steam black window on Wine 11 fix now in 4 wrappers (Brandy, Carafe, Scotch 1.2.3, Highball #282): single-process steamwebhelper (--in-process-gpu --disable-gpu). Scotch uses Wine 11.16 without OpenGL + Mesa Zink for GL.
- Wine bug 60034: Wine 11.13+ Apple Silicon startup crash regression vs 10.6 (Resource Hacker).
