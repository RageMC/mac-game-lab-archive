# Wrapper runtime pins and GPTK lineage (2026-11-20)

## Current
- Scotch v1.2.4 (build 16) pins: Wine 11.16 + WineForge 0.6.0.3, DXMT 0.80, GPTK/D3DMetal 3.0-3, MoltenVK 1.4.2, Mesa Zink 26.2.0. Its tests covered only a fresh Steam bootstrap. Ad-hoc signed. (src: https://github.com/S3bRR/Scotch/releases)
- Mythic Engine (GPTK/D3DMetal Wine backend) was archived 25 Dec 2025; work moved to MythicApp/wine. GPTKv2 was still labelled beta. (src: https://github.com/MythicApp/Engine)
- GPTK 4 beta, single-author test on M4 Pro 24 GB: GTA V ~106 fps (GPTK 3) -> ~176 fps (GPTK 4 beta) at 2K medium-high. Not an M1 Max baseline. (src: https://9to5mac.com/2026/07/16/windows-games-run-better-than-ever-on-macs-officially-or-unofficially/)

## Open questions
- Does MythicApp/wine or WineForge 0.6.0.3 carry any fix the lab lacks (x87, 32-bit NX_COMPAT)?
- Need an M1 Max GPTK 4 + CrossOver 26.3 same-settings run before any perfect claim.

## Check result (2026-11-20, source pages only; nothing installed)
Verdict: no fix in the pinned set or MythicApp/wine that the lab lacks. Nothing here is a new candidate. Each of the three topics is already in lab notes.

- Scotch v1.2.4 release page: pins listed as above. No x87, NX_COMPAT, Unity or d3d12 delay-load mention. Its README says stock `winemac.so` is used unmodified; the only patch it mentions is the Moonshine winemac OpenGL approach, which is a different topic. Its 32-bit item is a WoW64 bottle health check and a v1.2.3 winetricks fix, not an x87/NX fix. License GPL-3.0. (src: https://github.com/S3bRR/Scotch/releases, https://github.com/S3bRR/Scotch)
- MythicApp/wine: a public fork of wine-mirror/wine based on CrossOver 24 (branch mythic-crossover-24.0.7-stable). The page shows no x87, NX_COMPAT or delay-load mention and no last-commit date. Its base is older than the lab's CX 26.3/27 runtime, so it cannot be a fix source for those. (src: https://github.com/MythicApp/wine)
- WineForge (Alien4042x/WineForge): LGPL-2.1-or-later. The page mentions 32-bit WoW64 with Wine 11.20 but no x87, NX_COMPAT, WINE_DISABLE_NX_COMPAT, Unity or delay-load. No release tag or date on the page. (src: https://github.com/Alien4042x/WineForge)
- WebSearch for Scotch + NX_COMPAT/x87/Unity: no relevant hit.

Lab coverage already in place (so these are not new):
- NX_COMPAT: knowledge/nx-compat-large-address-aware-nov17.md (DXMT #161, NX_COMPAT on WC3 exes); knowledge/runeon-cellar-rosetta-slowpaths-oct31.md (CX Preview dxvk DLLs lack NX_COMPAT).
- x87: knowledge/x87sidecar-rosetta-test-nov20.md (NX_COMPAT flag and DEP-on-load gave no 32-bit gain; x87sidecar is the lever).
- Unity d3d12 delay-load: knowledge/unity6000-d3d12-delayload-nov16.md (0xc06d007e = delay-load module missing; Whisky d3d12=disabled cause).

Not verified: the NotProton/CrossOver NX_COMPAT state on our runners is not re-measured here. Free-model notes proposed Scotch issue numbers (#123, #145) for these fixes. I did not fetch them and they are not confirmed; do not cite them.

Open: a source-level check of WineForge 0.6.0.9 (Wine 11.22) commits for NX/x87 would need a clone, which this task did not do.
