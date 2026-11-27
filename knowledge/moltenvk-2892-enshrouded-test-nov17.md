---
title: MoltenVK PR #2892 (tessellation scratch sizing) vs our Enshrouded build
date: 2026-11-17
status: builds; does NOT apply to current main or our local patches without a rebase; in-game check still needed
---

# MoltenVK PR #2892 on our Enshrouded MoltenVK build (2026-11-17)

Sources:
- https://github.com/KhronosGroup/MoltenVK/pull/2892 (open, MERGEABLE per GitHub, head df4014be, base 5189f8de)
- Notes: ~/claude-queue/knowledge/watch-moltenvk-macgamefix-nov17.md
- Context: ~/src/MoltenVK-enshrouded (branch enshrouded-v19), memory `enshrouded-notproton-setup`

## What the PR does
Sizes tessellation scratch buffers (vertex output, tess control per-vertex and per-patch output) from Metal pipeline reflection instead of the device maximum (4 x 124 components = 496 B/vertex). Reporter: Enshrouded Blueprints menu went from ~28 GB temp buffers (OOM, ~38 GB in use) to 17.4 GB peak with this change alone. Indirect tess draws still sized for worst case (not changed by the PR).

## Results
| Check | Result |
|---|---|
| Apply both PR commits (7a292cce, df4014be) on its base 5189f8de | Clean, no conflicts |
| Apply on current main 4c9e0d08 (#2886) | CONFLICT in MVKPipeline.h and MVKPipeline.mm (first commit) |
| Apply on main + our local working-tree patches (snapshot in ~/claude-queue/lab/moltenvk-2892-test/local-dirty.patch) | CONFLICT in MVKPipeline.h / .mm. Not forced. |
| Why the conflict | Our local patches already contain the same idea under the name "Enshrouded perf test (C7)": `_perfTessVtxOutStride`, `initPerfTessStrides()`, `setReflectedBufferIndexes()`, `getReflectedBufferDataSize()`. Same logic, different names. Applying both would double-implement. |
| Build libMoltenVK macOS (`make macos`) on PR base + PR commits | Succeeded (exit 0, 0 errors, ~43 s wall). Universal x86_64 + arm64, 11.1 MB, 433 `vk*` exported symbols. |
| Repo's own tests | None in this repo (no Tests/ dir, no test make target). Only the build was checked. |
| Installed into runners / CrossOver Preview | No. Nothing installed. |

## Backups
- ~/claude-queue/lab/moltenvk-2892-test/libMoltenVK.dylib.bak-20261117 (copy of ~/src/bcd-patches/mvk-out/libMoltenVK.dylib, 4.8 MB)
- ~/claude-queue/lab/moltenvk-2892-test/libMoltenVK-mvkperf.dylib.bak-20261117 (copy of the installed mvk-perf dylib, 10.7 MB)

## Where the test lives
- Worktree: ~/src/MoltenVK-pr2892, branch test/pr-2892-tess-scratch, at 5189f8de + PR commits 56312ef9 and 1eab353e (rebased hashes). Build: Package/Release/MoltenVK/dynamic/dylib/macOS/libMoltenVK.dylib (sha256 prefix 9e83287e49de012e).
- The main repo ~/src/MoltenVK-enshrouded was NOT changed: its 9 uncommitted files are untouched.
- Build log: ~/claude-queue/lab/moltenvk-2892-test/build.log

## Conclusion
- PR #2892 is a cleaner upstream version of what our C7 patch already does. Keep our C7 patch for now (memory says it was installed but not yet verified in-game). Do not add the PR on top.
- Next step if the user wants upstream: take the PR's version instead of C7 (drop C7's perf-test names) and re-run the Enshrouded check. That is a choice for the user, not something the lab does on its own.
- The PR's 2nd commit (MTLPipelineOptionArgumentInfo for SDK < Xcode 16) is not in our C7 patch. Check it if the build on an older SDK matters.

## Needs the user
- In-game check of the Blueprints menu on the PR build (their own game, not run by the lab). The PR build has NOT been installed or tested in-game.
