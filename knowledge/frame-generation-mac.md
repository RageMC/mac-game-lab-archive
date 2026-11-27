# Frame generation on Apple Silicon (researched 2026-11-01)

- **RDR2 DLSS-G to MetalFX mod** (https://github.com/harpjo60-lgtm/rdr2-mac-framegen, pushed 2026-11-01, MIT, 0★): a `version.dll` that takes the depth and motion data RDR2 already sends to DLSS and feeds MetalFX frame generation. Tested on an M4 MacBook Air, macOS 27, CrossOver with D3DMetal 3 / GPTK 3, 100 Hz display. Requirements: DLSS on in-game (any mode), 6 NVIDIA Streamline files the user must download themselves. No in-game toggle; remove or restore `version.dll` to disable/enable. HUD ghosting on minimap and crosshair is a known issue.
- Caveat: a single-author repo with no stars; not verified by us. Treat as a lead, not a fix.
- Open question: whether MetalFX frame generation can be reused for other DLSS-only titles, and whether it works with DXMT rather than D3DMetal.
- Dead end: web search for "CrossOver D3DMetal MetalFX frame generation" returned only CX25 RDR2 launch coverage; no CodeWeavers statement on frame generation.

## MetalFX frame interpolator facts (2026-11-01, from rdr2-mac-framegen review)
- MetalFX frame interpolator takes two frames + motion vectors + depth; reuse the upscaler's MV/depth if already adopted (WWDC25 211). Optional `uiTexture` overlay; `depthReversed`, `motionVectorScaleX/Y` in descriptor. Units undocumented in what we could read.
- Secondhand (Bevy docs): needs macOS 26+, adds ~1 frame latency. Verify on Apple docs before relying on it.
- Search: "MTLFXFrameInterpolator" in metal-cpp headers (Godot thirdparty); CodeWeavers/D3DMetal mention of MetalFX FG.
