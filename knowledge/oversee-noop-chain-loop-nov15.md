# Oversee 2026-11-15: self-requeuing chain no-op loop
- triptych-integrate and triptych-x86pc chains ran ~30 times 04:37-06:07 (every 1-3 min, 3 turns, ~$0.09 each, ~$2.7 total, 0 commits; last triptych commit 2026-11-14 13:59).
- Cause: task stop rule "stop if uncommitted changes outside your paths"; the Antigravity lane (quota cooldown rc=75 x354) left uncommitted engines/macapps, engines/android files, so every run stopped and requeued itself.
- Fixes: runner.py noop_chain_holds() (3 runs in a row <=4 turns -> chain waits 45 min unless its task text is edited) + health check (>8 no-work runs in 3 h); chain stop rule rewritten (stage own paths by name, only stop if own paths changed by someone else).
- Better structure (queued tasks/20261115-0900-agy-lane-worktree.md): one git worktree + branch per agent, the standard pattern for parallel coding agents (src: https://augmentcode.com/guides/git-worktrees-parallel-ai-agent-execution, https://www.vincentschmalbach.com/how-to-run-multiple-coding-agents-in-parallel-with-one-git-worktree-per-agent/).
- MoltenVK REVIEW item resolved: 1.4.2 still latest release, main ~1.4.3 unreleased - not a contradiction.
