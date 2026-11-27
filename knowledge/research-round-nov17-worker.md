# Research round 2026-11-17 (research worker)

## Learned
- Arma Reforger on CrossOver/D3DMetal has two community DLL fixes: vec715/enfusion-dxgi-fix (empty DXGI mode list) and BlenderRUS/enfusion-d3dmetal-fix (adds vertex-offset fix, Apache-2.0, credits vec715). Both tested on one M5 system only, CX 26.2 / D3DMetal 3.0 / macOS 27.0.1. Source: https://github.com/BlenderRUS/enfusion-d3dmetal-fix
- A second forum report says rendering still crashes after the DXGI-only fix; treat the full fix as unverified. Source: https://www.codeweavers.com/compatibility/crossover/forum/arma-reforger?msg=341265
- Upstream D3DMetal bug FB24422691 (FindClosestMatchingMode reads modes[-1]) is still unanswered; dxgi proxy returning DXGI_ERROR_NOT_FOUND is the known workaround. Already in apple-forum-d3dmetal-bugs-2026.md.
- Trails in the Sky 1st Chapter: Perfect with CrossOver Preview 20250825 + D3DMetal; crashes on 25.1.1 with same settings. Dated 2025-10-12. Source: https://www.applegamingwiki.com/wiki/Trails_in_the_Sky_1st_Chapter
- Manual GPTK 3.0 + MetalFX DLSS swap (nvngx.dll/nvapi64.dll into system32, D3DM_ENABLE_METALFX=1, replace apple_gptk lib) is obsolete since CX 26.0 bundles D3DMetal 3.0. Source: https://mybyways.com/blog/updating-crossover-to-gameporting-toolkit-3-0
- Outer Worlds 2 (M1/M2, CX 26.1): reports DXMT error and no mesh shaders under D3DMetal (single forum report, no fix). Mesh shaders are unsupported on M1/M2 hardware (Reddit comment, different game). Unverified.

## Open questions
- Does CX 26.x or GPTK 4 beta change Outer Worlds 2 mesh-shader behaviour?
- Does the BlenderRUS vertex fix hold on M1 Max / macOS 26?
