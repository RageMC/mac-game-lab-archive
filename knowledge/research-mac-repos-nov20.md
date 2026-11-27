# Mac Wine repo sweep, 2026-11-20

Sources: GitHub repo search (pushed:>6d) for dxmt macos, kosmickrisp, x87sidecar, d3dmetal crossover, moltenvk wine, sikarugir, hadron wine. Raw dump: SOURCES.md lines dated 2026-11-20.

## Findings
- Warframe (Javiergptrd/warframe-macos-wrapper): Sikarugir wrapper + CX24 Wine engine. Self-reported DXMT ~60 fps Medium on M4 Mac mini, D3DMetal not yet play-tested. Already in GAME-COMPAT.
- Fallout: New Vegas (rycex1/nvmac, v0.3): x87sidecar + DXVK/MoltenVK + run-time fixes; self-reported 59.6-59.9 fps open world on MacBook Air M3, 2880x1864 high. One Mac tested. Not in GAME-COMPAT before this run.
- x87sidecar (athei, himbeles fork): Rosetta x87 translator hook; without it nvmac runs at about half fps (per its README).
- Ratchet & Clank port (RnCPort): PS4 title, out of lab scope.

## Open questions
- Does Fallout NV 60 fps hold at the benchmark settings of comparable cards? Not checked.
- Are the Warframe D3DMetal results better than DXMT?
