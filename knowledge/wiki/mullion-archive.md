---
type: tool
title: "Archive 1 of mullion (superseded and overflow)"
aliases: []
tools: ["crossover", "mullion-part", "mullion", "notproton", "rosetta"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-24
sources: ["knowledge/dragons-dogma-2-2054970.md", "knowledge/mullion-and-new-wrappers-oct2026d.md", "knowledge/metalsharp-wine-4-gptk4b3-oct2026.md", "knowledge/dxmt-cx-probes-pr221.md", "knowledge/mullion-main-pipeline-archive-hang-dd2.md", "knowledge/oct29-hogwarts-malloc-mullion-pso.md", "knowledge/obelisk-mullion-unity-d3d12.md", "knowledge/m1-apple7-metal-pitfalls.md", "knowledge/dxmt-probe-tests.md", "nightforge-profiles.md", "oct29-winemac-surface-metalsharp.md", "speedup-sweeps-design-nov07.md", "lab/2054970/APPROACHES.md", "notproton-overlay-design-nov08.md", "dd2-visibility-raster-atomic64-locktable-nov08.md", "lab/2054970/SWARM.md", "dd2-mullion-env-knobs-nov09.md", "process-safety-pkill-argv-nov10.md", "mullion-main-ac4b287-nov10.md", "watch-recheck-nov10b.md", "oversee-sweep-starvation-nov10.md", "lab/526870/APPROACHES.md", "inbox/SPEEDUP-VERIFIED.md", "inbox/SWARM-SELF.md", "watch-recheck-nov13c.md", "INDEX.md", "mullion-fsr3-legalize-and-ipv4opts-nov15.md", "diablo4-nvapi-d3dx9-gather-nov15.md", "speedup-triage-nov15-1745.md", "watch-recheck-nov16.md", "watch-recheck-nov17.md", "new-finds-nov16-night.md", "gamemode-hardlink-qpc-fex-mullion-nov17c.md", "mullion-condvar-flightdump-nov17.md", "unity-mono-teb-lasterror-nov17.md", "watch-recheck-nov19.md", "https://github.com/dttdrv/mullion/releases/tag/v0.5-alpha.4"]
---
# "Archive 1 of mullion (superseded and overflow)"

## Current
- Mullion’s condition_variable  passes `now - time`, yielding a negative timeout that maps to ~49 days on Win32. " passed `now - time` (negative → Win32 ≈49 days)." (src: https://github.com/jdrly/mullion/pull/54) (src: mullion-condvar-flightdump-nov17.md)
- The fork caps dump generation to the first eight dumps, then one per subsequent reason.  (src: https://github.com/jdrly/mullion/pull/54) (src: mullion-condvar-flightdump-nov17.md)
- The fix for this condition_variable bug is not present in the upstream dttdrv/main branch as of the note; it exists only in the fork’s PR.  (src: https://github.com/jdrly/mullion/pull/54) (src: mullion-condvar-flightdump-nov17.md)
- Presence of  lines or multi‑GB `.flight` files in a Mullion‑lane game’s prefix should be interpreted as this false‑hang bug, not an actual GPU hang. "if a Mullion-lane game shows MULLION-GPU-HUNG lines or multi-GB `.flight` files in the prefix, suspect this bug, not a real GPU hang." (src: https://github.com/jdrly/mullion/pull/54) (src: mullion-condvar-flightdump-nov17.md)
- As of 2026‑11‑17, no  files larger than 50 MB were found under the lab or CrossOver support directories, indicating the bug was not triggered in those runs. "Checked 2026-11-17: no .flight >50 MB under lab/ or CrossOver support dirs." (src: https://github.com/jdrly/mullion/pull/54) (src: mullion-condvar-flightdump-nov17.md)
- Mullion (and other NotProton runners) lack the CYDER_MONO_GS marker, so the Unity Mono TEB LastError fix from PR #17 is absent (2026-11-17) (src: unity-mono-teb-lasterror-nov17.md)
- [[mullion-part]] - Part
- [[mullion-part-2]] - Part (2)
- [[mullion-part-3]] - Part (3)
- [[mullion-part-4]] - Mullion: Part (4) ac4b287 A/B and sweep-queue history (compacted 2026-11-11)
- Mullion introduced an indirect geometry statistics buffer (PR #182). (src: mullion-main-ac4b287-nov10.md)
- Mullion added RG11B10 uint clear with NaN via blit and rasterizes 8 samples as 4 when GPU lacks 8x MSAA. rasterize 8 samples as 4 where the GPU has no 8\";" (src: mullion-main-ac4b287-nov10.md)
- Mullion now includes winemetal flight modules (PR #179). (src: mullion-main-ac4b287-nov10.md)
- Latest Mullion release is v0.5-alpha.4 (2026-11-18, from main 292cde6): serialized archive adds (#245), pipelines compiled on own threads, shader cache pruned (re-converts on first launch), Metal tessellator (#173). (src: watch-recheck-nov19.md) (src: https://github.com/dttdrv/mullion/releases/tag/v0.5-alpha.4)
- MULLION_D3D12_THREADS_AT_ONCE=1048576 improves performance to 25.0 fps vs base 18.4 fps (2026-11-10) (src: lab/2054970/APPROACHES.md)
- ROSETTA_ADVERTISE_AVX=off improves performance to 23.2 fps vs base 20.8 fps (2026-11-10) (src: lab/2054970/APPROACHES.md)
- Setting METAL4=0, METAL3_EVENT_WAIT=0, and WINEMSYNC=1 each improves performance to 32.8 fps vs base 20.3 fps. (src: lab/2054970/APPROACHES.md)
- First in-game 3D measurement in the creator prisoner lineup scene (1080p, current preset) shows 27.2 fps, GPU 36.8 ms, GPU-bound; title/menus 33 fps, CPU/pacing-bound; env/CPU-side tuning cannot reach 47-49 fps. (src: lab/2054970/APPROACHES.md)
- Upstream Mullion main as of 2026-11-10 is 28 commits ahead of the lab's 78509d7 version. (src: mullion-main-ac4b287-nov10.md)
- First in-game 3D measurement in Dragon's Dogma 2 (creator prisoner lineup, 1080p, current in-game preset, HUD): 27.2 fps, GPU 36.8 ms, frame interval 36.7 ms = GPU-bound (src: lab/2054970/APPROACHES.md)
- Title/menus in Dragon's Dogma 2 run at 33 fps, GPU 14.6-15.3 ms, frame interval 30 ms = CPU/pacing-bound (src: lab/2054970/APPROACHES.md)

## Superseded
- Upstream Mullion main after ac4b287 contains only PR #189 (d3d12 view-range correctness). (src: oversee-sweep-starvation-nov10.md) - superseded 2026-11-15 by watch-recheck-nov13c.md
- Mullion PR #175 attempted to address pipeline serialization issues by sharding archives but did not resolve the hang in DD2. (src: knowledge/mullion-main-pipeline-archive-hang-dd2.md) - superseded 2026-11-09 by lab/2054970/APPROACHES.md
- Local fix involved setting MULLION_PIPELINE_ARCHIVE=1, allowing DD2 to reach the title screen with 25.8 fps avg. (src: knowledge/mullion-main-pipeline-archive-hang-dd2.md) - superseded 2026-11-09 by lab/2054970/APPROACHES.md
- Recent sweeps (0825, 0851, 0930, 0958) showed FPS within ~1-2 fps noise of the base ~23-24 fps average over a 120 s window in a prologue-type scene, far below the 47-49 fps benchmark target. (src: lab/2054970/APPROACHES.md) - superseded 2026-11-10 by lab/2054970/APPROACHES.md
- Upstream Mullion main has 30 commits since the lab tree (2026-11-05 → 11-10); none is a performance change for Dragon's Dogma 2 (PR #167 is a Metal 4 validation workaround, count-buffer indirect draws unchanged) (src: lab/2054970/APPROACHES.md) - superseded 2026-11-10 by mullion-main-ac4b287-nov10.md
- Environment variable stack METAL4=0 + METAL3_EVENT_WAIT=0, WINEMSYNC=1, DXMT_ENABLE_NVEXT=0, MULLION_ATOMIC64_UMAX=hibit did not affect FPS in the sweep. (src: lab/2054970/APPROACHES.md) - superseded 2026-11-11 by lab/2054970/APPROACHES.md
- Upstream Mullion main (ac4b287) includes PR #175 . (src: mullion-main-ac4b287-nov10.md) - superseded 2026-11-13 by watch-recheck-nov13c.md
- The latest Mullion release remains v0.5-alpha.2 dated 2026-11-03. (src: mullion-main-ac4b287-nov10.md) - superseded 2026-11-13 by watch-recheck-nov13c.md
- The latest Mullion release remains v0.5-alpha.3. (src: watch-recheck-nov13c.md) - superseded 2026-11-19 by watch-recheck-nov19.md (v0.5-alpha.4)

## Sources
Related: [[crossover]] [[dragons-dogma-2]] [[mullion-part]] [[mullion]] [[notproton]] [[rosetta]]
