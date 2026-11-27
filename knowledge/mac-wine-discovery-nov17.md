# Mac Wine/Metal discovery round, 2026-11-17

Sources are listed inline. Verified only by search snippets unless noted.

- GitHub repo search (pushed in the last week) for dxmt/d3dmetal/kosmickrisp/mach9/gptk/vkd3d found mostly known repos. Still-new names: MoonTheRipper/RipperMoonKit (Elden Ring GPTK toolkit, https://github.com/MoonTheRipper/RipperMoonKit), Mac-Neutron/DXMTRS (DXMT ported to Rust, already known), athei/mtld3d (D3D9 on Metal, known), metalsharp/MetalSharp (known; claims Windows game support, unverified).
- CrossOver 26 changelog (Feb 2026): Wine 11.0, D3DMetal 3.0, DXMT v0.72, vkd3d 1.18 (https://www.codeweavers.com/blog/mjohnson/2026/02/10/crossover-26-cures-artificial-incompatibility-with-windows-games-on-mac).
- Wine 10.14 notes an experimental Metal backend and vkd3d 1.17 (https://windowsnews.ai/article/wine-1014-brings-vkd3d-117-with-shared-memory-support-experimental-metal-backend-for-macos.379309). Verify against winehq.org release notes before use.
- Highball launcher: installs Wine plus DXMT/D3DMetal/DXVK; anti-cheat games marked no-go (https://www.besthub.dev/articles/highball-open-source-mac-gaming-tool-queries-compatibility-db-before-80gb-downloads-84022482ca2d).
- Arma Reforger: D3DMetal DXGI returns zero display modes for one format; a community dxgi proxy DLL that returns DXGI_ERROR_NOT_FOUND on zero mode count is the reported workaround. Unverified (https://www.codeweavers.com/compatibility/crossover/forum/arma-reforger?msg=341384).
- CodeWeavers StarRupture forum (msg 343583) returned 403 to WebFetch; not read.

Open questions: whether Wine 10.14's Metal backend is the same effort as DXMT; whether the Arma Reforger proxy works on CrossOver 26.3.
