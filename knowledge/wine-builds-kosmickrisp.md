# Wine builds, KosmicKrisp, FEX (updated 2026-10-28)
Alternative Wine stacks for Apple Silicon (athei/mach9 arm64 Wine + FEX + KosmicKrisp) vs CrossOver/Rosetta; KosmicKrisp = Mesa Vulkan-on-Metal driver, MoltenVK's possible successor.

## Current state
- athei/wine-build was renamed `athei/mach9` (Zlib; author Alexander Theissen). arm64-native Wine, FEX emulates only game x86_64 code (ARM64EC); D3D9 -> mtld3d, D3D10/11 -> DXMT, D3D12 -> vkd3d-proton, Vulkan -> bundled KosmicKrisp via Khronos loader; msync, HW x86 memory ordering. Aimed at old D3D9 games. Needs macOS >= 26.4 (this Mac 27.2 OK).
- Releases: `arm64-11.20-4` (2026-10-27, sha256 78b9ce6bddaff4a9dfc9ea3118fc62fe713001c4ba7dd8ac2f4bc56153fbcfbe; Wine 00039fa4d4f, FEX e5ac8008928, Mesa 4d597245b76, DXMT 73cba75ecd2, vkd3d-proton 2ce454c8132, GStreamer 1.28.8); `arm64-11.20-3` (10-26, sha256 102e3928...5a4906; nivogli measured this). 4 releases in 5 days = pre-release quality. Mach9.app (https://updates.mach9.app/Mach9.dmg, notarized, self-updating) not installed.
- Downloaded and unpacked only (nothing launched): ~/athei-wine-eval/wine/wine (1.1 GB); sha matched GitHub digest (same-host, no signature; codesign not run). Cleanup: `rm -rf ~/athei-wine-eval`.
- KosmicKrisp: declared Vulkan conformant, Vulkan 1.4 (Phoronix); LunarG (aitor-lunarg) reworking synchronization and asked for a capture on #2841 (10-27); allquixotic: HDR works best on KosmicKrisp, needed Metal parallel shader compilation disabled to avoid load crash. No KK-vs-MoltenVK benchmarks on CrossOver/Enshrouded found.
- Upstream Wine: dev 11.20 (2026-10-16; no winemac gaming changes), 11.19 (Wayland). Wine Staging 11.20 adds arm64ec debugging. FEX-2610 (2026-10-07) AVX-VNNI, disk cache fixes.

## Known bugs and fixes
- Portability: `is_portability_driver:false` required in ICD json for MoltenVK under this Wine (else VK_ERROR_INCOMPATIBLE_DRIVER).
- Reported numbers (M5-class, from MoltenVK #2841, not this machine): athei Wine + bundled KosmicKrisp 22.6 avg FPS (~46 ms GPU, M5 Pro 20-core); same Wine + FEX + nivogli patched MoltenVK 56.6 avg, 1% low 48.6; CrossOver 26.3 Rosetta + nivogli changes ~40 -> 77 FPS (earlier profile, different run); M2 Max CrossOver + MoltenVK main ~7 FPS vs KosmicKrisp 20.
- Conclusion: no evidence FEX beats Rosetta for Enshrouded; the 2.5x is MoltenVK vs KosmicKrisp in the same Wine. Current setup ~18 ms GPU-bound; expected gain small/possibly negative. Upside: HDR, KK future (MoltenVK maintenance mode).

## Local setup
- Run (not done): `W=~/athei-wine-eval/wine/wine; export WINEPREFIX=~/athei-wine-eval/prefix` (new, empty; never reuse CX bottle); `cd ~ && $W/bin/wine wineboot -u`; install Windows Steam outside prefix (e.g. Z:\Users\<you>\Games\Steam). Never cd into extracted dir; scripts elsewhere.
- Use patched MoltenVK: ICD json ~/athei-wine-eval/mvk-icd.json -> library_path ~/src/MoltenVK-enshrouded/Package/Release/MoltenVK/dynamic/dylib/macOS/libMoltenVK.dylib, api_version 1.4.0; set `VK_DRIVER_FILES=$HOME/athei-wine-eval/mvk-icd.json` plus MVK_CONFIG_FAST_MATH_ENABLED=1, MVK_PERF_FAST_TRANSCENDENTALS=1, MVK_PERF_ICOUNT_MAX_DRAWS=128, MVK_PERF_TESS_INDIRECT_VERTS=262144. For KosmicKrisp leave VK_DRIVER_FILES unset (bundled manifest share/vulkan/icd.d/kosmickrisp_mesa_icd.aarch64.json). Env WINE_COMPATDB; debug WINEDEBUG=err+all.

## Open questions
- User A/B needed: Enshrouded frame time on identical settings: current CX+NotProton+patched MoltenVK (~18 ms GPU) vs athei Wine + our MoltenVK vs athei Wine + KosmicKrisp; optional HDR check; Mach9.app vs raw tarball.
- Does FEX lower CPU-side cost vs Rosetta? KK sync rework merge?

## Key links
https://github.com/athei/mach9 repo (renamed from wine-build)
https://api.github.com/repos/athei/mach9/releases release digests
https://github.com/allquixotic/MoltenVK/blob/enshrouded-v19-audited/Docs/Enshrouded-v19-audit.txt allquixotic audit
https://www.phoronix.com/news/KosmicKrisp-Parity KK conformance
https://www.phoronix.com/news/KosmicKrisp-Vulkan-1.4-2026 KK Vulkan 1.4
https://www.linuxcompatible.org/story/fex2610-released-avxvnni-support-and-diskcache-fixes FEX-2610
https://github.com/KhronosGroup/MoltenVK/issues/2841 benchmark source thread
