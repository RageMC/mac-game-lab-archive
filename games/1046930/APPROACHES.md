# Dota Underlords (1046930) — approaches (deep run 2026-11-04)

## Root cause of the stalled runs
- 10-29 runs: the game stayed alive for 300 s but nothing was measured, because unattended `screencapture` had no display.
  Coexist mode (Lab Screen) has since fixed screenshots.
- 11-04 15:13 run: **this was a harness bug, not the game.** It was the first launch on a fresh install, so NotProton built
  the aarch64 prefix template (ready 15:15). Then it copied the template into the game's prefix. In the gap between the
  template wineserver exiting and the game's wineserver starting, `wine_running()` was false. `_run_once` treated that
  as a crash (`exited_early_at_s 33`) and `stop_game` killed NotProton's run script with SIGTERM. The log shows
  `aborted during prefix seed (exit 143)`, and the prefix was left with user.reg but no system.reg. The screenshot
  caption "In a match" was the local VLM's guess; no game window was ever seen (`game_windows_seen 0`).
  - Fix (done): `game-lab.py` adds `launcher_running(appid)`, so a run only counts as a crash once the wineserver AND
    the run script are both gone. Test: `tests/game-lab-seed-gap-test.sh`. The broken prefix was moved to
    `compatdata/1046930.halfseed-20261104` so the next run reseeds cleanly.
- 10-29 note: the `vaalloc-fail` lines are a reserve-size probe (2 GB down to 8 MB) and harmless on their own (see A6).

## Facts that shape the plan
- Windows build (depots 1046931/1046932) has rendersystemdx11, dx9 and gl only. There is **no Vulkan renderer on
  Windows**, so the Wine path always goes through d3d11 translation (DXMT, D3DMetal or wined3d).
- Valve also ships a **native macOS build** (x86_64 under Rosetta, Source 2 Vulkan running on MoltenVK).
  AppleGamingWiki rates Rosetta 2 "Perfect" (a 2021 report says it never drops below 60 fps on M1). Valve has made
  no Apple Silicon-native build (r/DotA2, 2026).
- ProtonDB (Linux) reports work on Proton and GE-Proton. They give no Mac-specific fixes.

## Ranked approaches
| # | Hypothesis | Exact change | Measure |
|---|---|---|---|
| A1 | With the harness fixed and a clean prefix, the default NotProton FEX + DXMT path reaches the menu and gives a first real fps baseline | done: harness fix + prefix reset; `game-lab.py run 1046930` (preflight applies `CX_GRAPHICS_BACKEND=dxmt`) | `stage`, `fps_avg`, `frame_ms_p99`, `gpu_ms_avg`, screenshots on the Lab Screen; menu text via `menu_labels` |
| A2 | The native macOS build (Rosetta + MoltenVK) has no d3d11 translation and matches or beats Wine. It may be the "perfect" route | back up config.vdf; remove the `CompatToolMapping` entry for 1046930; Steam downloads the macOS depot; launch option `MTL_HUD_ENABLED=1 %command%`. game-lab needs a native mode: detect the process under `common/1046930/` instead of wineserver, and use `mst_attach` on that pid | fps/p99 from the Metal HUD compared with A1 at the same scene (menu idle, then a match vs bots); check for Rosetta JIT stutter in the first minutes |
| A3 | D3DMetal (GPTK 4.0b3) is faster than DXMT for this d3d11 Source 2 renderer | map 1046930 to `notproton-fex-rosetta-41073` with a separate Rosetta prefix (keep the FEX one); launch option `CX_GRAPHICS_BACKEND=d3dmetal %command%` | same metrics as A1; note shader-compile hitches |
| A4 | msync lowers CPU frame time (it helped 1040200) | launch option `WINEMSYNC=1 CX_GRAPHICS_BACKEND=dxmt %command%` | fps_avg / p99 vs A1 |
| A5 | Source 2 job threads under FEX are CPU-bound; trimming the thread pool or startup work helps | launch options `-high -novid -nojoy +fps_max 0`, then `-threads 8` (M1 Max has 8 P-cores) | p99 frame time; CPU% of underlords.exe |
| A6 | The failing 2 GB to 8 MB reserves mean the allocator falls back to smaller pools, which can cause hitches | run with `WINEDEBUG=+virtual` for 60 s to log zero_bits/top_down/limit on the failing calls; if a limit/zero_bits is set, compare FEX VA layout (CrossOver build) | count of failed reserves; frame-time spikes vs reserve timestamps |
| A7 | DXMT swapchain frame latency 1 serialises CPU and GPU (same suspicion as 1040200 M6) | rebuild DXMT with max frame latency 2-3 (shared work with 1040200) | GPU ms vs frame interval |
| A8 | dx9 or gl renderer as a fallback if d3d11 shows visual bugs | launch option `-dx9` (DXMT d9mt / wined3d) or `-gl` (wined3d to macOS GL 4.1, likely too old) | only if A1/A3 show rendering bugs |

## Results
- A1 (2026-11-04): see below.
