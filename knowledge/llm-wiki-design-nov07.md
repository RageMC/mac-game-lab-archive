# LLM-Wiki layer for knowledge/ (design, 2026-11-07)
Sources: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f (raw sources / wiki / schema; ingest, query, lint; index.md + log.md), https://stephango.com/vault (properties over folders, templates, capture then consolidate), https://github.com/FoundationAgents/MetaGPT (fixed output document per role), AFlow (ICLR 2025, scored workflow variants). prompts.chat reviewed: nothing to adopt.
- Wiki pages live in knowledge/wiki/ (see wiki/index.md); tools/wiki.py does seed, ingest, lint, ctx, fileback; local-worker runs ingest every 15 min and lint daily.
- Dumps stay immutable; the old "compact/merge knowledge" upkeep step is retargeted to wiki pages.
- Swarm roles use tools/swarm_roles.py (schema + variant scores in lab/swarm-self/variants.json).
- Static token estimate and wiring audit: see knowledge/wiki/log.md and REPORT.md entry of this date.
- Static estimate (not a live measurement; lab is paused): DD2 lab read set, old = 10 dumps + INDEX (70,170 chars, ~17.5k tokens) vs new = `wiki.py ctx 2054970 mullion d3dmetal notproton rosetta` (43,774 chars, ~10.9k tokens), about 38% fewer. Pages are still fat (seed keeps up to 6 facts per dump); ingest/compaction should shrink them.
- First pages seeded 2026-11-07: dragons-dogma-2, mullion, d3dmetal, dxmt, moltenvk, fex, rosetta, notproton, crossover, i64-atomics-apple7, shader-compile, anti-cheat. 129 of 195 dumps are still cited by no page (lint COVERAGE).
- Re-measured after trimming and ctx expansion: `wiki.py ctx 2054970` (game page + its linked tool pages, tools capped at 2.5 KB each) = 16,308 chars (~4.1k tokens) vs 70,170 chars (~17.5k tokens) for the old 10-dump read set: static estimate, about 77% fewer.
- Known limits: ingest tested on one dump only; `lint --llm` first run was still in progress at hand-off; run-all.sh old-vs-new comparison was still running (new tests wiki-*, swarm-roles-schema pass individually; runner.py --selftest ok).
