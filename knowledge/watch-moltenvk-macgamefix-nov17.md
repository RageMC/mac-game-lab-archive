# WATCH recheck 2026-11-17: MoltenVK PRs #2891-2905, MacGameFix FH6/#37

## MoltenVK (KhronosGroup/MoltenVK, all open, no release after v1.4.2)
- #2891 Treat TOP_OF_PIPE / BOTTOM_OF_PIPE as no stages in barriers. Makes barriers wait on every stage instead of the named ones. Source: https://github.com/KhronosGroup/MoltenVK/pull/2891
- #2892 Size tessellation scratch buffers from Metal reflection. Author reports Enshrouded (Vulkan via CrossOver/Wine, M5 Pro) reached ~28 GB of temp buffers in the Blueprints menu and crashed with kIOGPUCommandBufferCallbackErrorOutOfMemory. With the change alone: menu no longer crashes, peak 17.4 GB. Combined with an indirect-count cap: 0.4 GB normal play (was 8.1 GB). Source: https://github.com/KhronosGroup/MoltenVK/pull/2892
- #2893: no PR found at that number (API 404). Re-check the pulls page next time.
- #2904 Fix vkGetPipelineCacheData() returning no data; tolerate truncated initial cache data. Motivated by Detroit: Become Human #2054 stalls and cache-start failures. Source: https://github.com/KhronosGroup/MoltenVK/pull/2904
- #2905 Let threads sharing a pipeline cache compile shaders concurrently (fixes #2863). Source: https://github.com/KhronosGroup/MoltenVK/pull/2905
- Relevance: #2892 matters for Enshrouded (user's own game; our local MoltenVK build in ~/src/MoltenVK-enshrouded carries its own tess/perf patches, so it can conflict). #2904/#2905 matter only if a lab game uses the pipeline cache path (Detroit). No lab game is pinned (lab/FOCUS empty).

## MacGameFix (MathiasKowoll/MacGameFix), repo pushed 2026-11-17 12:19Z, latest release still v1.6.3
- PR #90/#91 (FH6): pacer value is tried per Mac (60 as played); "Forza Horizon 6 is no longer WIP". Docs only. Source: https://github.com/MathiasKowoll/MacGameFix
- PR #37 (God of War specks, closed): DXMT `d3d11.defuseFma` leaves the specks, and the fix draws grass/branches as solid shapes in some scenes. Both are documented as partial. Source: https://github.com/MathiasKowoll/MacGameFix/pull/37
- Relevance: no catalog entry for an owned lab game changed; no new release. Skipped (docs only).
