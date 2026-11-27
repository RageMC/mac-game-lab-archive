# Harness engineering (LunarResearcher X article, 2026-09-06) + agent-desktop (2026-11-01)
Article: https://x.com/LunarResearcher/status/2096570562625655088. Points adopted:
- Retries must change at least one condition (enforced: lab attempts need a CHANGED: line, duplicates are refused).
- Rules that matter go into code/policy, not prompts (LAB_CAP, limit_risk, sweep, reaper).
- Verification is an attempted disproof by a separate run with a rejection rubric, not "double-check".
- Every failure upgrades the harness: add a health_problems() check for each new failure class.
- End runs with a change receipt: what changed, evidence, unresolved risk.
agent-desktop 1.0.2 (vercel-labs, npm, installed at ~/.local/bin/agent-desktop): accessibility-tree computer use, headless by
default (no pointer move, no focus). Works for native macOS apps and system prompts. Does NOT see Steam's CEF dialogs
(Steam Helper window exposes 0 elements) or game windows; for Steam use `game-lab.py click`. Never use --headed or an
unscoped `press` (both hit the user's keyboard, issues #424/#432). ~/.agent-desktop must be mode 700 (#412).

## Advisor tool (xsmryze X post 2026-10-31; docs code.claude.com/docs/en/advisor.md), adopted 2026-11-01
runner.py adds `--advisor opus` to every non-Opus, non-verify run (works in -p; tested with haiku). Opus is consulted
before a plan locks, on a repeated error and before "done". Supervisor: compare usage per run before/after 2026-11-01 and
drop the advisor for task kinds where it costs more than it saves. Opus main runs can't have one (would need Fable).
