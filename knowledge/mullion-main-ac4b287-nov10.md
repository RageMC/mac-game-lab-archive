# Mullion main ac4b287 vs the lab's 78509d7 (2026-11-10)

- Lab DD2 lane: Mullion 78509d7 (merge of PR #164 d3d12-stitch-passes, 2026-11-05) in ~/src/mullion-main.
- Upstream main 2026-11-10 12:10Z: ac4b287 "Merge pull request #188 from dttdrv/airconv-version-102"; 28 commits ahead of 78509d7 (gh api compare).
- D3D12 items relevant to DD2: #175 "keep the pipeline archive in shards written once" (the lab keeps the archive OFF after an archive hang); #167 "an indirect draw whose count is known runs without a range the GPU reads" (OmniTroid); #182 indirect geometry statistics buffer; #187 RG11B10 uint clear with NaN through a blit; "rasterize 8 samples as 4 where the GPU has no 8"; #179 winemetal flight modules.
- Latest release still v0.5-alpha.2 (2026-11-03). Build + A/B queued: tasks/20261110-0720-build-mullion-main-ac4b287.md.

Sources: https://github.com/dttdrv/mullion/commits/main , https://github.com/dttdrv/mullion/compare/78509d7...main , https://github.com/dttdrv/mullion/releases

## 2026-11-10 build (system lane, no game run)
- Lab patches (diff vs 78509d7 saved as lab/2054970/mullion-local-all-vs-78509d7-20261110.diff, 11 files) re-applied on ac4b287 in a NEW worktree ~/src/mullion-ac4b287 (old tree ~/src/mullion-main untouched). `git apply --3way`: 9 files clean; conflicts only in airconv_public.h (both sides set AIRCONV_VERSION 102; local set to 103 so caches of upstream-102 and local-102 never collide) and tests/d3d12/meson.build (took upstream's list; the local diff only differed by a test list, d3d12_vbraster.cpp does not exist in the tree).
- Upstream overlap: upstream changed dxil_converter.cpp, d3d12_command_list.cpp, d3d12_device.cpp, winemetal_thunks.c, d3d12_command_allocator.cpp in the same files but the hunks applied without conflict, so no local patch was dropped; none of the lab's atomic64 (lock table / UMax) changes is covered by upstream (no conflict there). Allocator-reset / archive patches not re-evaluated against #175 yet: not verified in a run.
- Built x86_64 only (recipe from mullion-main-pipeline-archive-hang-dd2.md; submodules external/nvapi + include/native/directx copied from the old tree since worktrees do not init them). Log lab/2054970/build-ac4b287.log. aarch64 not built (recipe is x86_64 only).
- Runner: runners/crossover-27.0.0.41073-mullion-ac4b287 (copy of mullion symlink farm, lib/dxmt/x86_64-* replaced), Steam tool notproton-mullion-ac4b287-rosetta-41073 (tools line added, backup backups/notproton-tools.pre-ac4b287-20261110). DD2 TOOL pin unchanged. NOT run in DD2 yet: A/B queued as tasks/20261110-2000-lab-2054970-mullion-ac4b287-ab.md (A/B/A/B, archive=1 variant). Unverified: that NotProton accepts the new tool name at next Steam start.

## A/B result 2026-11-10 (task 20261110-2000)
A/B Mullion 78509d7 (A, tool notproton-mullion-rosetta-41073) vs ac4b287 (B, tool notproton-mullion-ac4b287-rosetta-41073), menu scene (sweep-flow-menu, 120 s window, Metal HUD), 2026-11-10 21:27-22:42:
| run | tool | fps avg | min | p99 ms | GPU ms | faults |
|--|--|--|--|--|--|--|
| A1 | A | 24.3 | 0.2 | 56.9 | 21.62 | 0 |
| B0 (warmup, 2nd try; 1st try timed out in 'Compiling shaders' at 600 s) | B | 24.9 | 1.1 | 57.8 | 22.14 | 0 |
| B1 | B | 25.0 | 2.8 | 53.4 | 21.7 | 0 |
| A2 (1st try stuck in shader compile; 2nd try timed) | A | 25.2 | 3.8 | 52.0 | 22.38 | 0 |
| B2 | B | 25.1 | 4.4 | 50.4 | 21.21 | 0 |
| B+MULLION_PIPELINE_ARCHIVE=1 | B | FAILED: stalled in 'Compiling shaders' ~4 min, sweep aborted it (no scene reached) | | | | |
Result: A ~24.8 (24.3-25.2) vs B ~25.05 (25.0-25.1): +1%, inside noise (<5% rule) -> NOT adopted; TOOL restored to notproton-mullion-rosetta-41073. B is not worse (no faults, p99/GPU ms marginally lower). Each tool switch triggers a game 'Compiling shaders' pass (first try times out at 600 s; give scene_timeout >=1500). Archive=1 still stalls in shader compile (unchanged from the old hang; not retried longer). Matrices: lab/2054970/sweeps/ab-ac4b287-{menu,warm,archive}.json. Rollback: not needed.
