# Ferry (rhyvo/Ferry) engine-selection heuristic — 2026-11-17
src: https://github.com/rhyvo/Ferry
- Picks engine per game from PE analysis (bitness + graphics API): D3D11/12 64-bit -> D3DMetal; DX9/10, 32-bit DX11, Vulkan -> Mach9 (no Rosetta, FEX); OpenGL/Clickteam -> Mullion; installers/old 32-bit -> Wine Staging (WineD3D/DXVK). On early exit offers next engine.
- D3DMetal 4 beta = MetalSharp x86_64 Wine 11 build, requires macOS 27. Mach9 requires macOS 26.4+.
- Claims its own DX9 fix speeds up games that copy the screen heavily (details not published in README).
- Open: could the lab use the same fallback order (D3DMetal -> Mach9 -> Mullion -> Wine) for games that fail.
