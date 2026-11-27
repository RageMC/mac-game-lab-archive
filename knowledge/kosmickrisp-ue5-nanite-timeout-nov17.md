# KosmicKrisp: UE5 DX12 GPU timeouts (research, 2026-11-17)

Sources read in full (issue body + comments):
- https://github.com/athei/mach9/issues/170 (open, P1, labels added 2026-11-17). DrainSim (Steam 2963800, demo 4075050), UE5 `-dx12`, DebugGame exe, map 01_Intro, Mach9 v0.4.0 on M5 Pro / macOS 27.2.
  - Nanite on: 2 of 2 runs stalled. UE logs "GPU timeout ... on the [..., 3D] queue has not completed after 5 seconds" at frames 8 and 38, then "GameThread timed out waiting for RenderThread after 120.00 seconds". v0.3.1: 5 of 5 stalled, some VK_ERROR_DEVICE_LOST.
  - `-dpcvars=r.Nanite=0`: 1 of 1 runs completed 1500 frames, median 70 ms/frame. Maintainer: avoids the stall but turns Nanite off, "not a fix".
  - Same exe on D3DMetal runs at its 30 fps cap.
  - Suspected cause (from source, NOT measured): KK advertises shaderImageInt64Atomics; once a pipeline needs a non-umax/umin 64-bit image atomic, all 64-bit image atomics spin on a lock table; waiter gives up after 2^25 spins -> "A 64-bit atomic timed out waiting for its lock". Related: #153 (visibility buffer, many fragments per texel).
  - Next steps listed by maintainer: repro with DrainSim -dx12; check stderr for lock timeout; test VKD3D_DISABLE_EXTENSIONS=VK_EXT_shader_image_atomic_int64; dump shaders (VKD3D_SHADER_DUMP_PATH) for Int64Atomics in Nanite passes.
- https://github.com/athei/mach9/issues/106 (closed completed 2026-11-13). DIFFERENT bug: timestamp query pools failed after 32 Metal MTLCounterHeaps per process ("out of video memory", CreateQueryHeap E_OUTOFMEMORY). Fix moves counter heaps to device level (32 x 4096 entries, shared), in athei/mesa commit a38146868c, with vkd3d-proton work for #105. Maintainer ran deqp-vk timestamp (396 pass, 26 unsupported) and a 40-heap smoke test; UE5 listed as "Not run" by the owner. Closing comment: "fixed on main ... will be in the next release".

## Corrections to the request
- The 32-heap limit (#106) is NOT the cause of the Nanite GPU timeout (#170). The timeout is a separate, open bug with an unproven cause.
- -dpcvars=r.Nanite=0 is a workaround only (Nanite off), tested on DrainSim by one run.
- Nothing here is verified on our lab machine: no game was run (lab/PAUSE is on and DrainSim is not installed).
