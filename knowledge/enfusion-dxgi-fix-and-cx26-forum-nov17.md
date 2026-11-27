# Enfusion dxgi proxy + CX26 forum regressions (2026-11-17)
- vec715/enfusion-dxgi-fix (pushed 2025-12-11): DXGI proxy DLL; D3DMetal returns no display modes for format 11, Enfusion (Arma Reforger) then fails adapter/mode enumeration. Proxy supplies fake modes. Works only atop D3DMetal. Unverified here. (src: https://github.com/vec715/enfusion-dxgi-fix, https://www.codeweavers.com/compatibility/crossover/forum/arma-reforger)
- CodeWeavers forum snippets: MH Wilds title-screen crash on CX 26.1; 007 First Light startup crash fixed by CXPatcher-swapping GPTK 4.0 beta D3DMetal (unofficial). (src: codeweavers forum pages above)
- Perf baseline: M1 Max 32c ~10.6 TFLOPS/336 GB/s vs RTX 3060 Laptop 13.1/409.6; laptop 3060 (100W) Cyberpunk 1080p: Low 120, Med 99, High 78, Ultra 64 fps (src: nanoreview, laptopmedia.com/?p=924255). No direct M1 Max native Cyberpunk number found yet.
- Dead ends: GitHub "kosmickrisp" search is full of AnyPS5/portcove spam PRs; scout inbox empty.
