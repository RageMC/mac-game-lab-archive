---
type: tool
title: "Mullion: Part (4) ac4b287 A/B and sweep-queue history"
aliases: ["mullion-part-4"]
tools: ["crossover", "dxmt", "mullion", "notproton", "rosetta"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-11
sources: ["lab/2054970/APPROACHES.md", "mullion-main-ac4b287-nov10.md"]
---
# "Mullion: Part (4) ac4b287 A/B and sweep-queue history"

## Current
- The lab run check on 2026-11-10 reported no active Wine processes and no pending sweep queue markers. (src: lab/2054970/APPROACHES.md)
- Sweeps for MULLION_D3D12_THREADS_AT_ONCE=1048576 are queued but have not produced results yet. (src: lab/2054970/APPROACHES.md)
- Sweeps for ROSETTA_ADVERTISE_AVX=off are queued but have not produced results yet. (src: lab/2054970/APPROACHES.md)
- Dragon's Dogma 2 remains pinned on the old Mullion tool while A/B comparison task tasks/20261110-2000-lab-2054970-mullion-ac4b287-ab.md was created for the new build. (src: lab/2054970/APPROACHES.md)
- The Mullion ac4b287 build change is infrastructure-only with no game behavior change expected. (src: lab/2054970/APPROACHES.md)
- A sweep (stack-20261110‑combo.json) was queued but never ran; SWEEP‑20261110‑2045 failed at the  stage, causing the creator‑walk flow to stall. "2026-11-10 21:25 queued sweeps/stack-20261110-combo.json (never ran; SWEEP-20261110-2045 failed at 'lineup' stage, creator-walk flow stalls: check flow if it fails again)." (src: lab/2054970/APPROACHES.md)
- The Mullion ac4b287 A/B task remains queued as a separate task. (src: lab/2054970/APPROACHES.md)
- Lab patches re-applied on ac4b287 in new worktree ~/src/mullion-ac4b287; conflicts only in airconv_public.h (both sides set AIRCONV_VERSION 102; local set to 103) and tests/d3d12/meson.build. (src: mullion-main-ac4b287-nov10.md)
- Built x86_64 only; submodules external/nvapi + include/native/directx copied from old tree; aarch64 not built. (src: mullion-main-ac4b287-nov10.md)
- Runner crossover-27.0.0.41073-mullion-ac4b287 created (copy of mullion symlink farm, lib/dxmt/x86_64-* replaced); Steam tool notproton-mullion-ac4b287-rosetta-41073 added. (src: mullion-main-ac4b287-nov10.md)
- A/B test (menu scene, 120s, Metal HUD): A (78509d7) ~24.8 fps avg (24.3-25.2) vs B (ac4b287) ~25.05 fps avg (25.0-25.1): +1%, inside noise (<5% rule) -> NOT adopted; TOOL restored to notproton-mullion-rosetta-41073. (src: mullion-main-ac4b287-nov10.md)
- Each tool switch triggers game 'Compiling shaders' pass (first try times out at 600s; need scene_timeout >=1500). Archive=1 still stalls in shader compile (unchanged from old hang). (src: mullion-main-ac4b287-nov10.md)
- Detailed A/B test table shows B0 (ac4b287 warmup, 2nd try) 24.9 fps after 1st try timed out in 'Compiling shaders' at 600 s; A2 1st try stuck in shader compile; B+MULLION_PIPELINE_ARCHIVE=1 FAILED stalled in 'Compiling shaders' ~4 min, sweep aborted (no scene reached).  "A2 (1st try stuck in shader compile; 2nd try timed) | A | 25.2 | 3.8 | 52.0 | 22.38 | 0" "B+MULLION_PIPELINE_ARCHIVE=1 | B | FAILED: stalled in 'Compiling shaders' ~4 min, sweep aborted it (no scene reached)" (src: lab/2054970/APPROACHES.md)
- Sweep matrices saved at lab/2054970/sweeps/ab-ac4b287-{menu,warm,archive}.json. (src: lab/2054970/APPROACHES.md)
- Rollback not needed after A/B test. (src: lab/2054970/APPROACHES.md)
- A priority matrix sweep file sweeps/atomics-gameplay-20261110.json was written but never queued or run on 2026‑11‑10. (src: lab/2054970/APPROACHES.md)

## Superseded
- (none yet)

## Sources
- Parent: [[mullion]]
Related: [[crossover]] [[dragons-dogma-2]] [[dxmt]] [[mullion]] [[notproton]] [[rosetta]] [[shader-compile]]
