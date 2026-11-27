# New Mac Wine/launcher projects found 2026-11-20

Sources: see SOURCES.md entries dated 2026-11-20 (MacNeutron, wine-cx-mac, MacNCheese, Voile, MetalHorizon, truckersmp-macos).

- MacNeutron 0.1.0 (Mac-Neutron/MacNeutron): arm64-only Wine runtime with FEX for x86-64 code and DXMT for D3D11. Needs macOS 27+ and Steam for Mac; no Rosetta in the path. D3D9 and 32-bit not supported in 0.1. Open question: how its FEX/DXMT env compares with our notproton-overlay.json.
- wine-cx-mac (Voqii/wine-cx-mac): CrossOver LGPL source built by CI, runs under Rosetta, DXMT bundled, D3DMetal downloaded from Apple GPTK on the Mac. Alt build only.
- MetalHorizon (FH6 launcher): unverified claims. CodeWeavers lists FH6 as "Installs, Will Not Run" (CrossOver 26.3.0).
- MacNCheese (mont127/MacNdCheese) and Voile/Obelisk were already known; this round added the missing SOURCES entries.
Open: no independent test result for any of these on the lab Mac.
