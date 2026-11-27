# BFME2 FEX fixes + M1 Max benchmark references (2026-11-17)
## salexpro/bfme2-mac (https://github.com/salexpro/bfme2-mac)
BFME2 under NotProton FEX runner (CX27 preview 41073), tested M1 Max + M5, macOS 27. Patterns reusable for 32-bit/FEX games:
- d3d9 proxy that keeps desktop mode (letterbox) so no display mode change.
- SAGE Unlocked ran 3x too fast under FEX (timing) - patched. Cf. MetalSharp-Wine #32 (32-bit QPC=0 on FEX).
- mip-map generation: replacing D3DX filter 32ms->0.13ms/tile removed scroll freezes.
- heapkeep: keep reserved heap ranges accessible (freezes in long matches); noglcheck (+12%).
## Same-settings benchmark refs for the "perfect" definition
- Notebookcheck/Andrew Tsai (video hbyR9NWJiIk, July 2025): M1 Max 32c native Cyberpunk, High, 1080p, MetalFX DRS: 60-90 fps indoors, >40 open world (https://www.notebookcheck.net/Cyberpunk-2077-tested-on-M1-Air-M1-Max-M3-Max-and-M4-MacBook-Pro-Here-s-how-well-it-runs-on-each.1061925.0.html).
- PC side: hwcooling 2021 chart RX 6700 XT ~141-145, RTX 3060 ~122 avg 1080p (old patch, preset unstated) - NOT a valid same-settings comparison; need a modern same-preset (High, no RT) 1080p chart. Nanoreview: M1 Max 10.4 TFLOPS-class vs 3060 Laptop 13.1 theoretical.
Open: find 2.x-patch High 1080p RTX 3060 Laptop / RX 6700M chart; Tom's Guide article body was unfetchable.
