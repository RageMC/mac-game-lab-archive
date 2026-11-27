# Software vs hardware x86 memory ordering (TSO) cost - measured (2026-10-31)
Source: github.com/rkutyna/titanfall2-mac (static recompiler of Titanfall 2 x64 DLLs -> arm64, graphics via DXMT, M3 Pro, macOS 27.0.1) and fork zschwendi/titanfall2-apple (iPad, M5).
- Apple Silicon HW TSO mode needs entitlement com.apple.developer.cross-architecture-support (paid account) or ...-unmanaged (free Personal Team, 7-day profile; "reported available" on wine-devel 2026-08-07, still UNTESTED there). See [[macos28-rosetta-arm64-wine]].
- Software ordering (acquire loads + store barrier before each store) = ~2.5x slower CPU-side (47 vs 120 fps CPU bench); light scenes unaffected, heavy fights ~half (54 vs 82 fps). stlr release stores would be ~6x.
- Relevance: a Wine/FEX arm64 build without the TSO entitlement (e.g. an unsigned self-built NotProton/hadron) should expect up to ~2x CPU hit in thread-heavy games; check the entitlement before blaming the renderer.
- Same project: MetalFX upscale 1800x1125 -> 3024x1890 nearly doubles fps; 1.5x upscale stalled (cause unknown). DXMT faults list: docs/findings/dxmt-faults.md in repo (unread).
