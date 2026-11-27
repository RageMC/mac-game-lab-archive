# rycex1/nvmac review (2026-11-20): Fallout: New Vegas on Mac, v0.3 WIP
Repo: https://github.com/rycex1/nvmac (pushed 2026-11-15, license NOASSERTION in GitHub API; check LICENSE before reuse). Fallout NV = Steam app 22380 (not re-verified on Steam here).
Read: README.md (full), docs/HOW-IT-WORKS.md (grep only), tools/gamemode.sh, tools/fnv-launcher.c. Not read: patches/dxvk, fpsmeter/*.c, x87/*, webhelper/*, build scripts.

## Claims vs evidence
- "60 FPS" (README table, MacBook Air M3 16 GB, macOS 27.2, Steam 1.4.0.525): the helper CAPS frames at 60 (README "Frame pacing"). So the 59.6-59.9 number is the cap, not a measured headroom. Not a fair benchmark under the user's definition (needs same-settings comparison to PC cards; no GPU-class comparison given). Plus: "heat dips to 35-50 FPS in busy areas" (README Heat section).
- "x87 20 -> 45 FPS" on 32-bit FalloutNV.exe with Sikarugir Wine 10.0. Consistent with knowledge/x87sidecar-rosetta-test-nov20.md (we saw no 32-bit gain on the CX 27 fex runner; the synthetic loop was 64-bit only). This is the one place nvmac's claim differs from our test setup: engine is Sikarugir Wine 10.0, not CrossOver 27.
- Fixes are self-reported on one Mac; no independent run.

## Wine-layer fixes (would need overlay entries ONLY if we apply them to NotProton/CrossOver runners)
Touch the Wine layer (not the game):
1. x87 sidecar: replaces engine `wine64` with a wrapper + `x87-handshake.dylib` injection (README L83-86).
2. winegstreamer finds GStreamer only next to itself; nvmac points it at installed GStreamer (L87).
3. DirectShow music crash/freeze fixes in Wine (L123-130, detail not read).
4. msync on, Retina mode, Steam overlay DLL kept out of game (env/registry; L96-105).
5. DXVK 1.10.3 + two nvmac DXVK patches (patches/dxvk/) instead of Wine OpenGL/wined3d (L102-103).
6. Env: MVK_CONFIG_RESUME_LOST_DEVICE=1 (MoltenVK env, L104).
Helper-DLL fixes (game-side, in fpsmeter/d3d9.dll, not Wine): DEP at load via NtSetInformationProcess, spin-lock replacement, Steam call throttling, QPC via TSC, DirectInput throttle, gpu-lost/crash exit, SSE replacements for 35 game functions.
Non-Wine: tools/gamemode.sh (moves background jobs to E-cores), Steam webhelper flags.

## Decision (2026-11-20)
- Not installed, not launched. Game not in the lab (no lab/22380 dir); wine-running check passed (no Wine process).
- notproton-overlay.json: NO entries added. Nothing was applied to any NotProton/CrossOver runner or bottle; the Wine-layer list above is a candidate list only. Add entries only if a lab run applies one.
- Worth a lab A/B later, in a scratch prefix: item 1 (x87 on 32-bit under Sikarugir Wine 10.0 vs CX fex runner) is the open question from the x87 test note.

## Sources
- https://github.com/rycex1/nvmac
- https://github.com/rycex1/nvmac/blob/main/docs/HOW-IT-WORKS.md
- https://github.com/athei/x87sidecar
- https://github.com/LuidgiAlt/plutonium-mac-aio
- https://github.com/Sikarugir-App
