---
type: game
title: Dragon's Dogma 2 (Steam 2054970) - lab FOCUS game: Part (2)
aliases: ["dragons-dogma-2-part-2"]
tools: ["crossover", "d3dmetal", "dxmt", "metalsharp", "mullion", "notproton", "rosetta"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-10
sources: ["lab/2054970/APPROACHES.md", "lab/2054970/SWARM.md", "dd2-visibility-raster-atomic64-locktable-nov08.md", "https://www.codeweavers.com/crossover/changelog", "lab/2054970/RESEARCH.md", "https://macgamingdb.app/games/dragon-s-dogma-2"]
---
# Dragon's Dogma 2 (Steam 2054970) - lab FOCUS game: Part (2)

## Current
- Run 11:05 ended at 301 s with status 143 (SIGTERM) after ; no game exception; source unidentified (candidates: runner timeout/coexist stop) "Run 11:05 ended at 301 s with status 143 (SIGTERM) after \"termination signal received, killing wine prefix\"; no game exception. Requested 1500 s. The source of the signal is unidentified (candidates: runner timeout/coexist stop)." (src: lab/2054970/APPROACHES.md)
- Runner log shows Mullion build  via `notproton-mullion-rosetta-41073` (DXMT); result.json's "crossover-...-fex" label is wrong for that run "Runner: the run log shows the Mullion build crossover-27.0.0.41073-mullion via notproton-mullion-rosetta-41073 (DXMT). result.json's \"crossover-...-fex\" label is wrong for that run." (src: lab/2054970/APPROACHES.md)
- Installer's CodecCheck throws UniversalApiContract TypeLoadException at startup; same as older NO-LAUNCH note; check before calling run clean (src: lab/2054970/APPROACHES.md)
- Metal HUD in 11:10 run: 28-33 fps menu, 17 ms GPU-side ceiling, periodic drops to 15 fps (src: lab/2054970/APPROACHES.md)
- The game's installer crashes with a TypeLoadException because the Windows.Foundation.UniversalApiContract DLL is missing. (src: lab/2054970/SWARM.md)
- The helper script exits cleanly while the main DD2.exe process fails to launch. (src: lab/2054970/SWARM.md)
- The current NotProton runner version is 27.0.0.41073-mullion (Mullion v0.5a2, CrossOver 41073, Rosetta). (src: lab/2054970/SWARM.md)
- D3D12‑to‑Metal translation emits repeated E_INVALIDARG warnings for texture creation, indicating unsupported formats or dimensions. (src: lab/2054970/SWARM.md)
- WINEMSYNC defaults to 0 in the current NotProton run. (src: lab/2054970/SWARM.md)
- The Wine prefix reports a long list of DLL overrides for MSVC runtimes and Steam client libraries. (src: lab/2054970/SWARM.md)
- Heavy 3D frame on M1 Max takes 53.6 ms GPU time, with shader 054f6c09 consuming 26.2 ms (49% of frame) and one pass of 156 dispatches costing 24.4 ms (src: dd2-visibility-raster-atomic64-locktable-nov08.md)
- - The game process exited with status code 143, which corresponds to a termination signal, leading to the Wine prefix being killed. (src: lab/2054970/SWARM.md)
- - The minimum frame rate drops to 0.3 fps, indicating severe stalls. (src: lab/2054970/SWARM.md)
- Game exited with status 143, causing the Wine prefix to be killed (src: lab/2054970/SWARM.md)
- Downloading and installing the latest D3DMetal release (≥ 4.0 b4) from the CodeWeavers/MetalSharp repository may enable residency‑set support needed for AtomicInt64OnDescriptorHeapResourceSupported main` branch) from the CodeWeavers/MetalSharp repo." (src: lab/2054970/SWARM.md)
- CrossOver 25.0.0 (March 11, 2025) added D3DMetal 2.1 which explicitly lists Dragon's Dogma 2 as a compatible game.  (src: https://www.codeweavers.com/crossover/changelog) (src: lab/2054970/RESEARCH.md)
- Latest stable CrossOver version is 26.1.0 (April 9, 2026).  (src: https://www.codeweavers.com/crossover/changelog) (src: lab/2054970/RESEARCH.md)
- Launch option  is required for newest CrossOver Preview builds with Metal 4 and GPTK 4. "Launch option  is required for newest CrossOver Preview builds with Metal 4 and GPTK 4" (src: https://macgamingdb.app/games/dragon-s-dogma-2) (src: lab/2054970/RESEARCH.md)
- For DLSS to work in newest CrossOver Preview set  and `DLSS=Quality` in the game's config.ini. "For DLSS to work in newest CrossOver Preview: set  and `DLSS=Quality` in game's config.ini" (src: https://macgamingdb.app/games/dragon-s-dogma-2) (src: lab/2054970/RESEARCH.md)
- Rank 4 forces D3D12 feature options via  (and others) to force AtomicInt64 true regardless of hardware support. "Add  (and others) to launch options.<br>2. **Success:** Game passes the initial check and loads." (src: lab/2054970/SWARM.md)
- Rank 5 enables  for CPU-bound stutter reduction in towns and thread-sync crash prevention; success = improved FPS stability in town areas; no new crashes. "Add  to launch options.<br>2. **Success:** Improved FPS stability in town areas; no new crashes." (src: lab/2054970/SWARM.md)
- WINEWFUSYNC=1 was auto‑swept on 2026‑11‑08 to evaluate its impact on DD2 performance (src: lab/2054970/APPROACHES.md)
- WINEESYNC=1 was auto‑swept on 2026‑11‑08 to evaluate its impact on DD2 performance (src: lab/2054970/APPROACHES.md)
- DXVK_HUD=compiler was auto‑swept on 2026‑11‑08 as a shader‑compile diagnostic for DD2 (src: lab/2054970/APPROACHES.md)
- DXVK_ASYNC=1 was auto‑swept on 2026‑11‑08 to test asynchronous command submission for DD2 (src: lab/2054970/APPROACHES.md)
- MULLION_SHADER_CACHE=0 was auto‑swept on 2026‑11‑08 to assess shader‑cache effects for DD2 (src: lab/2054970/APPROACHES.md)
- DD2 crashes with missing Windows.Foundation.UniversalApiContract version 14.0.0.0 error (src: lab/2054970/SWARM.md)
- DD2 throws System.TypeLoadException for InstallerMessage.Form1 field during launch (src: lab/2054970/SWARM.md)
- D3D12 texture allocation repeatedly refused for 3D textures of various formats (e.g., format 98, 512×512) during DD2 launch (src: lab/2054970/SWARM.md)
- auto-sweep queued from research: STACKED test of WINEDLLOVERRIDES=dxgi=d3d12; WINEMSYNC_QLIMIT=100 (auto-20261108-2027.json; results in SWEEP-*.md) (src: lab/2054970/APPROACHES.md)
- D3D12-to-Metal translation refuses 3D texture allocation for format 98 (512x512x1, 7 levels): (src: lab/2054970/SWARM.md)
- PopulateWMTTextureInfo fails with E_INVALIDARG during texture metadata population: (src: lab/2054970/SWARM.md)
- Missing Windows.Foundation.UniversalApiContract Version=14.0.0.0 assembly causes type load failure: (src: lab/2054970/SWARM.md)
- Wine Bluetooth service (winebth) fails to load driver with status c00000e5 and auto-start fails with error 1359: \\Registry\\Machine\\System\\CurrentControlSet\\Services\\winebth": c00000e5" (src: lab/2054970/SWARM.md)
- - D3DMetal/DXMT backend refuses 3D texture allocations for formats 98, 72, 71, 99, and 80, causing E_INVALIDARG and early termination (exit code 143 at 340s). (src: lab/2054970/SWARM.md)
- - The game encounters a fatal exception due to missing Windows-specific libraries, specifically failing to load . "Unhandled Exception: This line indicates that the game encounters a fatal exception because it cannot load a required assembly ()." (src: lab/2054970/SWARM.md)

## Superseded
- (none yet)

## Sources
- Parent: [[dragons-dogma-2]]
Related: [[crossover]] [[d3dmetal]] [[dragons-dogma-2]] [[dxmt]] [[metalsharp]] [[mullion]] [[notproton]] [[rosetta]]
