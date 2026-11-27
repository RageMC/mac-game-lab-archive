# WATCH recheck 2026-11-21 (MoltenVK PRs, MacGameFix)

## MoltenVK (https://github.com/KhronosGroup/MoltenVK/pulls)
- No merges; main still 5189f8de (2026-10-13), latest release v1.4.2 (2026-07-24).
- New open PRs 2026-11-20: #2912 null-handle guard in vkGet*ProcAddr + makeAliasable nil texture fix; #2913 descriptor pool free-list best-fit coalescing; #2914 worker-thread autorelease pools/LIFO pool (memory); #2915 command-pool trimming reclaim; #2916 MVK_CONFIG_MAX_VRAM_SIZE_MB VRAM clamp + dedicated depth-stencil alloc. #2910 clear-attachments ended encoder (from nov19). Old WIPs #1815/#1967/#2812 only touched.
- Relevance: memory/robustness only, nothing moves a game's fps; no conflict with our cherry-picks assessed. No task queued.

## MacGameFix (https://github.com/MathiasKowoll/MacGameFix)
- Pushed 2026-11-21 00:15Z; release still v1.6.7. New: Fatal Fury City of the Wolves Unreal runtime fix (#131), RDR2 Red Dead Online connection fix (#130). No God of War / lab-game change. No task queued.
