---
type: concept
title: moyu eval
aliases: ["moyu eval"]
tools: []
games: []
status: unknown
origin: fileback
updated: 2026-11-24
sources: ["https://github.com/uucz/moyu"]
---
# moyu eval

## Current
- "an anti-over-engineering framework for AI coding agents": rule text (SKILL.md ~11.5 KB per language, AGENTS.md templates, Cursor/Cline/etc. rules) plus a deterministic Node linter (linter/index.mjs, signals.mjs, hook.mjs) that scores a diff on 7 signals (excessive error handling, new files, scope creep >8 files, type-check bloat, unnecessary abstractions, docstrings, whole-file rewrite). (src: query 2026-11-24)
- Claude Code plugin = a Stop hook (`node linter/hook.mjs --mode=stop`, 5 s) that runs `git diff HEAD` and returns decision "block" when the score exceeds 6. Optional post-tool nudge. No accounts, no paid service; the only network code is the GitHub Action PR-comment path (GITHUB_TOKEN). (src: query 2026-11-24)
- 1,460 runs, 10 models. OE score control -> moyu "0.20 -> 0.10 (ANOVA p=0.026)"; Haiku 4.5 diff "49.4% (22.4 -> 11.3 lines)". (src: query 2026-11-24)
- Pooled lines of code "not statistically significant (126.1 -> 124.8, p=0.25)"; "Most restrained models | GPT-5.4 (OE 0.12), GPT-5 Codex (OE 0.12)" barely change. Authors: "Claims of a flat 'N% less code' are not supported". (src: query 2026-11-24)
- Nothing about reducing number of model calls or tokens. (src: query 2026-11-24)
- Ran `node linter/index.mjs --stdin --json` on the last 12 commits of ~/src/triptych (agent-written Swift/C/ObjC/docs). Note: must call it by realpath (/private/tmp/...), via a /tmp symlink path main() silently never runs. (src: query 2026-11-24)
- Scores: 10 x 0, 1 x 1 (cb6e19f), 1 x 5 (a776dc5). Max 5 < hook threshold 6, so the Stop hook would never have blocked. (src: query 2026-11-24)
- The only hits were false positives: a776dc5 is a genuinely new feature (MacProcessShim.c +1587, header, and tests flagged as "new code file"; its test-path regex misses `TriptychTests/*Tests.swift`) and 12 files > 8 "scope creep". (src: query 2026-11-24)
- Scout's reason ("reduces redundant Claude calls") is wrong: it shapes diffs, it does not save calls. A blocking Stop hook adds turns when it fires (= more usage). (src: query 2026-11-24)
- Effect is mainly on people-pleasing small models (Haiku 4.5, Sonnet 4); our coding lanes are Codex/Gemini/Opus. Pooled code-size change not significant. (src: query 2026-11-24)
- ~/claude-queue is not a git repo, so the hook would do nothing there; on triptych it found only false positives. (src: query 2026-11-24)
- The skill text adds ~11.5 KB context; our CLAUDE.md/system prompts already say "match surrounding code, no busywork". (src: query 2026-11-24)
- Revisit only if a free/local model lane starts producing bloated diffs: the linter alone (`--stdin --json`, no hook) could score lane output before Claude review, at zero Claude cost. (src: query 2026-11-24)

## Superseded
- (none yet)

## Sources
- https://github.com/uucz/moyu
See also: [[lab-system-notes]]
