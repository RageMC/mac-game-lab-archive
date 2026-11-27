---
type: tool
title: Mullion (DXMT fork with D3D12): Part (3)
aliases: ["mullion-part-3"]
tools: ["crossover", "d3dmetal", "mullion", "notproton", "rosetta"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-10
sources: ["lab/2054970/APPROACHES.md", "lab/2054970/SWARM.md", "dd2-mullion-env-knobs-nov09.md", "process-safety-pkill-argv-nov10.md"]
---
# Mullion (DXMT fork with D3D12): Part (3)

## Current
- Ranked next approaches: E1 profile CPU split (MULLION_DIAG), E2 WINEMSYNC=1 sweep, E3 FEX vs Rosetta, D2 1500s long runs for device removal, A2 gameplay at ComputerBase settings, B4 allocator reset race. launchctl setenv MULLION_DIAG profile; launchctl setenv MULLION_DIAG_PATH /tmp/dd2diag` (unset after!), then tools/mullion-diag report on a heavy frame: app vs Mullion CPU (encode, waits) vs GPU | ms split per frame | | E2 | Wine sync now matters (it was noise while GPU-bound) | sweep queued: sweeps/cpu-20261109.json (base vs WINEMSYNC=1 stack) | title fps, p99 | | E3 | Rosetta cost on DD2's CPU-heavy x86 code | compare the FEX lane (notproton mullion fex tool, if buildable) vs Rosetta; check `ROSETTA_*`/AOT cache state | fps, CPU ms | | D2 | Big parts are safe long-term | 3 runs of 1500 s incl. gameplay; grep Mullion log for "gave up waiting" / DEVICE_REMOVED | 0 device removals | | A2 | Gameplay fps at ComputerBase settings (1080p max, FSR Q, RT off) | New Game on an empty slot + verified input (tools/post-key.sh) | avg fps vs 47-49 | | B4 | Allocator reset race | see 12:25 table | ERR count | | (opt-in) | hibit | MULLION_ATOMIC64_UMAX=hibit: bench 6.3 -> 4.3 ms, no in-game gain while CPU-bound; retry once CPU is fixed | GPU ms |" (src: lab/2054970/APPROACHES.md)
- Mullion v0.5a2 is used in CrossOver build 27.0.0.41073 under Rosetta, as shown by the runner log  (src: lab/2054970/SWARM.md) (src: lab/2054970/SWARM.md)
- 2026-11-09 auto-sweep queued: STACKED test of MULLION_D3D12_METAL4=1 (auto-20261109-0250.json; results in SWEEP-*.md) (src: lab/2054970/APPROACHES.md)
- 2026-11-09 Haiku unattended run: menu stage only fps_avg 28.2, fps_min 0.3, p99 66.9 ms, no crash; Steam restarted without NotProton injection, compat_source reports notproton-fex-rosetta-41073 / d3dmetal with Mullion pinned without NotProton injection\" and compat_source reports notproton-fex-rosetta-41073 / d3dmetal with Mullion pinned: the lane used needs checking before trusting this number." (src: lab/2054970/APPROACHES.md)
- MULLION_DIAG=profile and MULLION_DIAG_PATH=/tmp/dd2diag enable profiling, producing a 1.2 GB diag file.  and "/tmp/dd2diag/mullion-61681.diag is 1.2 GB and unparsed" (src: lab/2054970/APPROACHES.md)
- Profiling run on menu only with MULLION_DIAG=profile yielded fps_avg 22.0, fps_min 0.3, p99 83.4 ms (profiling overhead, not comparable to unprofiled runs). (src: lab/2054970/APPROACHES.md)
- MULLION_GPU_FAMILY environment variable exists and was swept in testing. (src: lab/2054970/APPROACHES.md)
- GPU vendor/device spoof via registry (VideoPCIVendorID=0x10de, VideoPCIDeviceID=0x2204, 8192 MB) may not work because Mullion/DXGI might not read the prefix registry for the adapter.  and "Needs a check whether Mullion/DXGI reads the prefix registry for the adapter at all before a run" (src: lab/2054970/APPROACHES.md)
- tools/mullion-diag parser does not exist; diag files require a parser or slice analysis. la`/fanout map pass on a slice, not a raw read." (src: lab/2054970/APPROACHES.md)
- MULLION_ATOMIC64_UMAX accepts lock|check(default)|hibit; hibit = no lock table, exact only without bit 31 in stored high halves (src: dd2-mullion-env-knobs-nov09.md) (src: dd2-mullion-env-knobs-nov09.md)
- MULLION_ATOMIC64_LOCKS controls lock-table size (src: dd2-mullion-env-knobs-nov09.md) (src: dd2-mullion-env-knobs-nov09.md)
- MULLION_D3D12_METAL4=0 read at src/d3d12/d3d12_device.hpp:811; METAL4=1 gave no gain on DD2 (src: dd2-mullion-env-knobs-nov09.md) (src: dd2-mullion-env-knobs-nov09.md)
- WINEMSYNC=1 and D3DM_SUPPORT_DXR=1 do not improve performance for the benchmark scene; both were rejected. (src: lab/2054970/APPROACHES.md)
- 2026-11-09 run 20261109-174549 (lab task, headless) with Env: MULLION_D3D12_METAL4=0 MULLION_PIPELINE_ARCHIVE=0, 300 s, Stage: main menu (not gameplay), fps_avg 33.5, fps_min 0.4, p99 66.8 ms; prior run 20261109-173229 (same menu) fps_avg 71.1; Metal4-off looks worse on the menu, to be confirmed by a repeat. (src: lab/2054970/APPROACHES.md)
- Menu run without env changes achieved 59.1 fps avg at the menu stage, not gameplay. " (no env change, no sweep queued by me). Result: fps_avg 59.1, stage = menu (Load/New Game), not gameplay." (src: lab/2054970/APPROACHES.md)
- Four sweep .queue files (atomic64‑locks, auto‑20261109‑183533, stack‑20261109‑2, umax‑20261109) remained waiting and were not drained during the run. (src: lab/2054970/APPROACHES.md)
- Sweeps only start when no lab task is in running/, but lab tasks keep re‑queuing, preventing sweeps from draining. (src: lab/2054970/APPROACHES.md)
- Runner should hold lab re‑queue while *.json.queue files exist to allow sweeps to run. (src: lab/2054970/APPROACHES.md)
- Mullion v103‑lab introduces GPU‑side indirect command splitting via the MULLION_D3D12_GPU_PARTS env var, writing lock‑pipeline parts directly into the indirect command buffer and eliminating the old CPU‑wait path. (src: lab/2054970/APPROACHES.md)
- Profiling of Mullion v102 showed the presenting thread waiting on a fence for 58.5 ms/frame, submit threads spending 42 ms + 37 ms, and GPU busy only 38.2 ms of the 61.7 ms frame (~62% utilization). (src: lab/2054970/APPROACHES.md)
- Setting MULLION_D3D12_GPU_PARTS=0 reverts to the previous CPU‑side splitting behavior. (src: lab/2054970/APPROACHES.md)
- Mullion v103-lab fix includes an indirect resolver and reduces CPU-GPU syncs to 14 per frame. (src: lab/2054970/SWARM.md)
- Mullion releases checked 2026-11-10: newest still v0.5-alpha.2 (2026-11-03), no DD2 mention (src: process-safety-pkill-argv-nov10.md)

## Superseded
- (none yet)

## Sources
- Parent: [[mullion]]
Related: [[crossover]] [[d3dmetal]] [[dragons-dogma-2]] [[mullion]] [[notproton]] [[rosetta]]
