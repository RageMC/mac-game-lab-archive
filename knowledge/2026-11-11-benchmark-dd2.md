# Dragon's Dogma 2 PC benchmarks for RX 6800 XT / RTX 3080 class GPUs (researched 2026-11-11)

Goal: comparable AMD/NVIDIA fps at the SAME settings the benchmark used (user definition 2026-11-07).
No Guru3D or TechSpot/Hardware Unboxed DD2 GPU table was reachable. Figures below are as published; nothing was changed.

## Measured (review sites)

### ComputerBase, "Dragon's Dogma 2 im Test: GPU- und CPU-Benchmarks der unoptimierten PC-Version"
- URL: https://www.computerbase.de/2024-03/dragons-dogma-2-benchmark-test/2/ (page 2, tables)
- Published 21.03.2024 (update 2, 21.3.2024 10:00). Test date not stated separately.
- Settings: "Maximale Grafikdetails, DLSS/FSR Quality" (table label only; article does NOT say which upscaler each card used). No raytracing in these numbers.
- Resolutions: FHD 1920x1080, WQHD 2560x1440, UHD 3840x2160. Average fps:

| GPU | 1080p | 1440p | 4K |
|---|---|---|---|
| RTX 3080 FE | 91.6 | 79.0 | 57.5 |
| RX 6800 XT | 66.4 | 59.7 | 44.4 |

- Other rows on the same tables (FHD/WQHD/UHD avg): RTX 4090 147.1 / 133.5 / 111.1; RX 7900 XTX 124.6 / 112.2 / n.a.; RTX 4080 Super 119.7 / n.a. / 85.9.
- Test system: Ryzen 9 7950X3D, ASUS ROG Crosshair X670E Hero (BIOS 1415). CPU tests: RTX 4090 in Vernworth.
- Game version: not stated. Drivers named in the article: Adrenalin 24.3.1, Intel 5379, Nvidia 551.86.
- MISMATCH: the article's page 2 gives "DLSS/FSR Quality" as a label, not per-card. Confirm before using as an upscaler-matched target.
- Source of the table text: fetched 2026-11-11 via WebFetch (page 2 of the article).

### GameGPU, "Dragon's Dogma 2 - PC performance graphics benchmarks"
- URL: https://en.gamegpu.com/test-gpu/rpgrolevye/dragon-s-dogma-2-test-gpu-cpu
- Date: March 22 2024. Settings: "Max Ray Tracing" and "Very high" raster, MSI Afterburner, max quality. Upscaler: not stated.
- Driver: Nvidia 551.86 WHQL, AMD Adrenalin 24.3.1. Test CPU for GPU tests: not named (RAM test on i9-13900K).
- Chart values are dynamic (not in fetched text). Only summary statements were readable:
  - RT 1080p: "A comfortable average FPS of 60 frames can be provided by ... Radeon RX 6800 or GeForce RTX 3080" (and 6800 XT / 3080 in the second group).
  - Raster 1080p: 60 fps comfortable with RX 6750 or RTX 3070; RX 6800 or RTX 4070.
  - Note: "comfortable 60 fps" is a tier statement, not a number.

### Notebookcheck, "Dragon's Dogma 2 review: Laptop and desktop benchmarks"
- URL: https://www.notebookcheck.net/Dragon-s-Dogma-2-review-Laptop-and-desktop-benchmarks.818860.0.html
- Only RTX 4080 and RX 7900 XT rows (not 6800 XT / 3080). Useful as a ceiling reference, not as the target.
- RTX 4080, 1080p High: 111.9 avg; 1440p High: 111.1; 4K High: 91.0; 4K High+RT (DLSS Quality per header): 91.7. RTX 4080 1080p Low: 114.9.
- RX 7900 XT, 1080p High: 82.9; 1440p High: 82.4; 4K High: 67.4; 4K High+RT: 68.6 (upscaler unclear in the article).
- Drivers: Nvidia 551.86, AMD 24.3.1, Windows 11. CPU: i9-13900K. Game version not stated. Notebookcheck page date not in the text; the site notes the article was published 2024-03-27.

### DropReference (aggregator, not a review)
- URL: https://dropreference.com/en/benchmarks/dragons-dogma-2
- RTX 3080 12 GB: 98 fps avg / 74 1% low. RTX 3080 10 GB: 90 avg / 72 1% low. RX 6800 XT: 99 avg / 74 1% low.
- MISMATCH: no resolution, preset, upscaler, game version or date shown. Do not use as a benchmark target. Also conflicts with ComputerBase at 1080p for the 6800 XT (66.4 vs 99).

## Estimates (not measured; do not use as a target)
- CheckFPS, RX 6800 XT: 1080p Ultra ~79, 1440p Ultra ~65, 4K Ultra ~40 (https://checkfps.io/en/fps-calculator/dragons-dogma-2/rx-6800-xt).
- CheckFPS, RTX 3080: 1440p Ultra 73 (English page), 69 (Spanish page); 4K Ultra 65 / 44. Reference CPU, not named (https://checkfps.io/en/fps-calculator/dragons-dogma-2/rtx-3080). The two language pages disagree.
- PC Game Benchmarks, RTX 3080: ~44 fps 1440p Low, 35 Medium, 28 High, 23 Ultra. Row mapping unreadable in the snippet (https://pcgamebenchmarks.com/game/dragons-dogma-ii-106103).
- FrameCoach, RX 6800 (non-XT): ~66 fps 1440p with its "optimized balanced" settings; ~82 at 1080p (https://theframecoach.com/can-run/amd-rx-6800/dragons-dogma-2). Dated 2026, a different setup.

## Not found
- TechSpot, Hardware Unboxed: no DD2 article surfaced in search.
- Guru3D: no DD2 review surfaced.
- PCGH page 2 (https://www.pcgameshardware.de/Dragons-Dogma-2-Spiel-73773/Specials/Review-Test-Benchmarks-Tuning-Tipps-1443565/2/): charts are images, no per-card fps in text.
- PC Gamer analysis: only the headline was readable.
- No RX 6800 XT or RTX 3080 DD2 number found with FSR or DLSS named per card.

## Mismatches to resolve before any "perfect" comparison
1. Upscaler: ComputerBase's label is "DLSS/FSR Quality" for all cards, with no per-card confirmation.
2. Game version/patch: no benchmark states it. DD2 changed across 2024-2026 updates.
3. Date: ComputerBase tests are March 2024 (no exact test date stated).
4. CPU: ComputerBase used a 7950X3D; the lab's CPU is an M1 Max. The DD2 wiki notes the game is CPU-bound in towns, so open-world comparisons are not like-for-like.
5. Units: all figures are average fps, not 1% lows, except DropReference (which gives 1% lows).

Sources: see URLs above (all fetched 2026-11-11).
