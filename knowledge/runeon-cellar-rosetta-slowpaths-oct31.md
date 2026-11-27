# Runeon DXMT, Cellar, Rosetta slow paths (2026-10-31)
- DXMT upstream: no release since v0.80 (2026-04-23); main 3b252590 (2026-10-27) = 365 commits (239 feat). Runeon rebased onto it (0.80-runeon.6). Shader cache ver AIRCONV_VERSION 26 (was 18) => caches rebuilt. Runeon keeps DXMT's d3d12.dll OFF and winemetal from v0.80 release in .5. Their docs/upstream-reviews.md lists 23 safe d3d11/dxgi fixes (sampler anisotropy clamp, invalid-draw sanitising, reentrant ResizeTarget deadlock, Signal/Wait locking, Map NULL). Residual: Map() of default resource w/ NULL pMappedResource still aborts via UNIMPLEMENTED in main.
- Cellar RESEARCH.md: D3DMetal 3.0 startup race (Planet Coaster 2 fast-fail 0xC0000409) mostly avoided with MTL_DEBUG_LAYER=1 (~7% perf cost). PC2 CPU-bound under Rosetta (26.8k draws/frame). MTL_HUD_LOG_ENABLED=1 logs per-frame data for scripted FPS measurement. Rosetta general support ends macOS 28 (fall 2027); gaming subset stays. AppleInsider 2026-07-31: first Apple-silicon-native CrossOver build in testing.
- Flipside fix: under Rosetta, MSVC CRT wcsstr etc. use PCMPISTRI (SSE4.2) which is very slow translated -> patch CRT cpu check to SSE2-only (4 FPS -> 30). Also DLLs lacking NX_COMPAT make Wine mark ALL process memory executable (slow under Rosetta); CX's bundled DXVK DLLs lack NX_COMPAT; DXMT avoids it. Diagnose: sample the process for time in pcmpistri translations; check PE DllCharacteristics.
- Unity 6 clicks dead on Wine<11.3: EnableMouseInPointer unimplemented; Wine 11.3+ ok.
- Homebrew "game-porting-toolkit" cask ships Wine 7.7 — don't use.
- CommandMetal: D2D needs IDXGISurface on D3D11 textures + SwapDeviceContextState (same as Runeon downstream 0100/0101, now upstream a148782/e186434).

## Scan results (2026-10-31, tools/pe-nxscan.py, tools/pe-setnx.py)
- Bottles Everything/Heroic/WinOpen/ms-base: game exes/DLLs all have NX_COMPAT except ESO bink2w64.dll/dbghelp.dll, Steam mss64.dll, redists, managed .NET (irrelevant). No game exe affected.
- CX Preview lib/dxvk (d3d9/10/10_1/10core/11, i386+x86_64): ALL 10 lack NX_COMPAT (DllCharacteristics 0). lib/dxmt and lib/wine: all have it.
- Patched COPIES (flag set) in ~/claude-queue/scratch/dxvk-nx/{i386,x86_64}-windows. FPS A/B NOT yet run (needs a DXVK-backend game played by the user; no install into CX done).
- PCMPISTRI sample check not done (needs a stalling game running).
