# Speed-up triage 2026-11-15 17:45 — two diagnostic notes (no runtime change)

Source: inbox/SPEEDUP-VERIFIED.md section "## 2026-11-15 12:45 verified". Lab paused (lab/PAUSE, user project), so nothing was flipped in a game.

## DXVK_DEBUG=hang (DXVK lane only)
- DXVK release notes: "In case of a GPU hang or driver crash resulting in VK_ERROR_DEVICE_LOST errors, the environment variable DXVK_DEBUG=hang can now be used to help narrow down the crash location." (src: https://github.com/doitsujin/dxvk/releases)
- Applies only to the DXVK/MoltenVK lane (D3D9/10/11 via DXVK). D3DMetal (Mullion) and DXMT ignore DXVK_* keys; research-to-sweep.py BACKEND_SKIP already drops them for those backends. sweep.py NP_FORWARD already forwards DXVK_* into the Steam launch env, so no code change is needed: add `DXVK_DEBUG=hang` to a DXVK game's lab/<appid>/launch-env when a run ends with VK_ERROR_DEVICE_LOST, then read the DXVK log for the failing command before guessing.
- Needs DXVK >= the release that introduced the flag; check the lane's dxvk version first (`strings`/release notes), MoltenVK-based DXVK builds may lag upstream.

## Apple GPU (M1 Max) tile-based deferred rendering, why queue choice matters
- Vulkan samples async_compute: "A critical performance win is that vertex shading in render pass N + {1, 2, …} can overlap fragment shading in render pass N." (src: https://docs.vulkan.org/samples/latest/samples/performance/async_compute/README.html)
- Diagnosis rule for the lab: on a TBDR GPU a long fragment stage of one pass stalls the next pass unless the translation layer submits on multiple queues / uses queue priorities. An fps drop with low CPU time and no FEX/Rosetta hotspot is a candidate for this, not for CPU translation. Relevant to the earlier DD2 finding that Mullion dispatch parts were the GPU bottleneck (wiki: dd2-mullion-dispatch-parts-were-the-gpu-bottleneck-v102-36).
