---
type: concept
title: nvmac review (Fallout NV on Mac)
aliases: ["nvmac review (fallout nv on mac)"]
tools: ["crossover", "notproton", "rosetta"]
games: []
status: unknown
origin: fileback
updated: 2026-11-20
sources: ["https://github.com/LuidgiAlt/plutonium-mac-aio", "https://github.com/Sikarugir-App", "https://github.com/athei/x87sidecar", "https://github.com/rycex1/nvmac", "https://github.com/rycex1/nvmac/blob/main/docs/HOW-IT-WORKS.md", "knowledge/x87sidecar-rosetta-test-nov20.md"]
---
# nvmac review (Fallout NV on Mac)

## Current
- "60 FPS" (README table, MacBook Air M3 16 GB, macOS 27.2, Steam 1.4.0.525): the helper CAPS frames at 60 (README "Frame pacing"). So the 59.6-59.9 number is the cap, not a measured headroom. Not a fair benchmark under the user's definition (needs same-settings comparison to PC cards; no GPU-class comparison given). Plus: "heat dips to 35-50 FPS in busy areas" (README Heat section). (src: query 2026-11-20)
- "x87 20 -> 45 FPS" on 32-bit FalloutNV.exe with Sikarugir Wine 10.0. Consistent with knowledge/x87sidecar-rosetta-test-nov20.md (we saw no 32-bit gain on the CX 27 fex runner; the synthetic loop was 64-bit only). This is the one place nvmac's claim differs from our test setup: engine is Sikarugir Wine 10.0, not CrossOver 27. (src: query 2026-11-20)
- Fixes are self-reported on one Mac; no independent run. (src: query 2026-11-20)
- Not installed, not launched. Game not in the lab (no lab/22380 dir); wine-running check passed (no Wine process). (src: query 2026-11-20)
- notproton-overlay.json: NO entries added. Nothing was applied to any NotProton/CrossOver runner or bottle; the Wine-layer list above is a candidate list only. Add entries only if a lab run applies one. (src: query 2026-11-20)
- Worth a lab A/B later, in a scratch prefix: item 1 (x87 on 32-bit under Sikarugir Wine 10.0 vs CX fex runner) is the open question from the x87 test note. (src: query 2026-11-20)
- https://github.com/rycex1/nvmac (src: query 2026-11-20)
- https://github.com/rycex1/nvmac/blob/main/docs/HOW-IT-WORKS.md (src: query 2026-11-20)
- https://github.com/athei/x87sidecar (src: query 2026-11-20)
- https://github.com/LuidgiAlt/plutonium-mac-aio (src: query 2026-11-20)
- https://github.com/Sikarugir-App (src: query 2026-11-20)

## Superseded
- (none yet)

## Sources
- https://github.com/LuidgiAlt/plutonium-mac-aio
- https://github.com/Sikarugir-App
- https://github.com/athei/x87sidecar
- https://github.com/rycex1/nvmac
- https://github.com/rycex1/nvmac/blob/main/docs/HOW-IT-WORKS.md
- knowledge/x87sidecar-rosetta-test-nov20.md
Related: [[crossover]] [[notproton]] [[rosetta]]
