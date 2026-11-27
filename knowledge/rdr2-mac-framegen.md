# rdr2-mac-framegen review (researched 2026-11-01)

Repo: https://github.com/harpjo60-lgtm/rdr2-mac-framegen (MIT, C/C++, pushed 2026-11-01, single author). Repo ships only `version.dll`; six NVIDIA Streamline/NGX files must be supplied by the user.

## How it works
- `src/ngxlog.c`: `version.dll` proxy. Forwards to the real DLL, hooks DXGI/D3D12 device and swapchain creation, and hooks 14 `NVSDK_NGX_D3D12_*` exports (Init*, Shutdown*, GetParameters, Allocate/DestroyParameters, CreateFeature, EvaluateFeature, ReleaseFeature, ...).
- Depth/motion capture happens in `fg_hook()` on `EvaluateFeature`, only for the DLSS handle. Parameter keys read:
  - `Depth` and `MotionVectors` (D3D12 resources; required, returns early if missing)
  - `Jitter.Offset.X/Y`, `MV.Scale.X/Y`, `Reset`
  - `DLSS.Feature.Create.Flags` (depth-inverted bit `1<<3`, cached at CreateFeature)
  - Render size from `DLSS.Render.Subrect.Dimensions.*` (fallback `Width/Height`); output size from `OutWidth/OutHeight` (fallback `Output` descriptor)
  - MV size = render size if `DLSS_FLAG_MV_LOWRES` (`1<<1`), else output size
- `src/slfg.cpp`: Streamline path. Called from the DLSS evaluate with depth/MV pointers, jitter, MV scale, depth flag, reset. It does not read any game camera: "RDR2 gives DLSS no camera, so build one."
  - Fake camera: hard-coded 60° FOV, near 0.15, far 10000, aspect from output size, identity prev-clip matrices, fixed camera basis, `cameraMotionIncluded = true`.
  - Tags only depth and motion vectors (`eOnlyValidNow`). No color, output, exposure or hudless color is passed.
  - Calls: slInit, slSetD3DDevice, slIsFeatureSupported, slGetFeatureFunction, slReflexSetOptions; per frame slGetNewFrameToken, slReflexSleep, PCL markers, slSetConstants, slSetTagForFrame; per present slDLSSGSetOptions.
  - Hard-coded app ID 231313132 (NVIDIA sample ID).
- `src/fg.h`: older fallback that drives D3DMetal's frame generator directly and presents frames itself. Paces worse.
- Hard-coded assumptions: x64 only, ≤7 args per NGX call, vtable slots (`SC_PRESENT=8`, `FAC_CREATESC=10`) tied to CrossOver's dxgi.dll, DLSS feature IDs 1 (upscale) and 11 (FG, comment only).

## Known issues (README, complete)
1. HUD ghosting: generated frames come from the finished image, HUD included. Minimap smears (fix: radar Compass/Off). Crosshair leaves two faint orbiting copies on fast turns (fix: reticle Off/Simple). Root cause: no HUD-free frame copy; author says a real fix needs one.
2. DLSS must be on (any mode); with DLSS off there is no FG.
3. Harmless CrossOver log noise for missing NVIDIA functions (e.g. SetReflexSync).

## Assessment
- Useful idea, but it is a DLSS-G emulator for a single game, not a general bridge. Camera data is fabricated, so motion quality may be poor on non-trivial camera motion; the author did not report measurements beyond "paces worse" on fg.h.
- Not reproduced: needs NVIDIA Streamline files the user must supply. Not downloaded or installed (per instructions).
- Local RDR2 folders exist under ~/Documents/Rockstar Games/ but no game binary location was verified; no test run.

## MetalFX interpolator facts (for the bridge idea)
- Inputs: two rendered frames plus motion vectors and depth. An app that already uses the MetalFX upscaler can reuse its motion and depth textures (WWDC25 session 211).
- Descriptor exposes colorTextureFormat, depthTextureFormat, motionTextureFormat, outputTextureFormat, motionVectorScaleX/Y, depthReversed, and uiTexture (optional custom UI overlay), plus isUITextureComposited. Units and formats are not documented in what we could read.
- Forum usage example: UI texture at output resolution, motion/depth at input resolution.
- Availability: a Bevy wrapper says macOS 26+ (Metal 4); this is secondhand. Apple doc body could not be fetched.
- Mode adds about +1 frame of input latency (Bevy docs, secondhand).
- Gap: no public statement from CodeWeavers or Apple on whether D3DMetal or DXMT can feed MetalFX FG.

## Sources
- https://github.com/harpjo60-lgtm/rdr2-mac-framegen (README, src/ngxlog.c, src/slfg.cpp, via WebFetch)
- https://developer.apple.com/documentation/metalfx/mtlfxframeinterpolatordescriptor.md (search result)
- https://developer.apple.com/documentation/metalfx/mtlfxframeinterpolatorbase/uitexture.md (search result)
- https://developer.apple.com/videos/play/wwdc2025/211 (search result)
- https://docs.rs/crate/bevy_metalfx/latest/source/src/lib.rs (search result)
- https://docs.rs/crate/cidre/0.16.0/source/src/mtl/fx/frame_interpolator.rs (search result)
