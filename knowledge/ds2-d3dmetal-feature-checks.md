# Death Stranding 2 on D3DMetal: feature-check hard fails (2026-10-29)
- Symptom: CX26/Preview + D3DMetal 3.0: "Error initializing rendering configuration", access violation 0xc0000005 at DS2.exe+0x67233d (null write). Streamline/DLSS/XeSS init fine first.
- Cause (davidakh/DS2-Mac, Apple forum 819513): Decima treats as mandatory DXGI_FEATURE_PRESENT_ALLOW_TEARING, D3D12_OPTIONS2.DepthBoundsTestSupported, and IDXGIOutput6 colorspace (HDR). D3DMetal reports 0/FALSE/SDR. Same engine's Horizon Zero Dawn Remastered has fallbacks and works (~34 fps); Spider-Man 2 ~50 fps.
- Fix: exe patcher (python ds2.py DS2.exe, backup .backup). Tested by author on DS2 v1.0.49.0, macOS 26.4, CX Preview 20260323, settings D3DMetal+MSync+D3DM_SUPPORT_DXR=1. Apple feedback FB22285513 open.
- macgamingdb: M2 Max CX26 ~100fps low 1080p; M5 base ~60fps medium 1440p with GPTK4 + PICO upscale; `ROSETTA_ADVERTISE_AVX=1` for a CPU "FC16" error.
- Lesson: when a D3D12 game dies at init with a null deref, compare caps D3DMetal reports (tearing, depth bounds, HDR, vendor id) before suspecting shaders. Possible general approach: log CheckFeatureSupport results.
- Not owned → not testable here.
- Local caps probe (2026-10-28): D3DMetal here reports tearing=1, depth bounds=TRUE; see d3d12-caps-probe.md.
