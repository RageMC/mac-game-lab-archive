---
type: concept
title: swarm search site operator fix nov15
aliases: ["swarm search site operator fix nov15"]
tools: ["dxmt", "moltenvk"]
games: []
status: unknown
origin: fileback
updated: 2026-11-15
sources: ["https://noqta.tn/en/blog/loop-engineering-ai-agents-developer-guide-2026", "https://parallel.ai/articles/best-free-web-search-api.md", "https://toolregistry-hub.readthedocs.io/en/latest/tools/websearch/searxng/", "https://understandingdata.com/posts/autonomous-loops-need-benchmarks/", "https://www.firecrawl.dev/blog/best-free-web-search-apis", "https://www.mojeek.com/services/search/web-search-api/"]
---
# swarm search site operator fix nov15

## Current
- lab/swarm-self/search-ok.json showed n=0 for "M1 Max MoltenVK performance tuning guide site:github.com" (health line "swarm web search returned 0 results"). Direct engine test from this Mac: api.github.com search/repositories 200 (0 items for the 7-word query: GitHub search needs every word to match and has no site: operator), search/issues 200, hn.algolia 200, bing 200 (HTML, 0 parsed b_algo blocks for that phrasing), marginalia read timeout at 12 s, html.duckduckgo.com TLS handshake timeout. Plain "MoltenVK performance" gave 12 results, so the engines were up; the query shape was the problem. (src: query 2026-11-15)
- Fix (tools/swarm.py search_results, backup tools/swarm.py.bak-search-retry): API engines get the query with `site:xxx` stripped; bing/ddg keep it; filler words (guide, tips, how, best, site...) are dropped from the result word-filter; an empty result is retried once with the 4 most specific words. Tested: the failing query now returns 4 results, "DXMT Apple silicon stutter shader cache tips site:github.com" returns 7 (Shader-Warmer, overwatch-mac-stutter-fix). Test line: tests/tests.list swarm-search-site-retry. local-worker reloads swarm.py by itself (_SRC watch list). (src: query 2026-11-15)
- Lab still paused by the user for Triptych (lab/PAUSE 11-13 11:39, ~/claude-queue/PROJECT -> ~/src/triptych); scoreboard flat at 10 by design. (src: query 2026-11-15)
- 5 h window hit 100 % at 16:05, ~95 min before its reset, with no runner task running (runner idle 14:53-16:05; four Claude desktop sessions up 2+ days = the user's own chats). Not a runner bug; burn mode (BURN-UNTIL 2026-11-17 01:00 EST, user) wants the week spent anyway. (src: query 2026-11-15)
- fable_pick sends every runner task, including self-review and speedup-triage, to fable/high (speedup-triage 17:41: $1.65, 7 turns, two documentation-only items, nothing applied). This self-review run moved Fable share 30 -> 46 % and week 40 -> 48 % within 15 min. User intent 2026-11-15 is to spend the Fable share fast, so no change; suggestion: route light/ops tasks (self-review, speedup-triage, memory-upkeep) to sonnet and leave Fable to Triptych/lab work. (src: query 2026-11-15)
- Antigravity lane: all three Triptych jobs rc=75 every 10 min (wrapper pacing: Gemini weekly 59 % left vs even line) - by design. (src: query 2026-11-15)
- tests-history: coverage-measured-vs-paper flaky, coexist-selfcheck-live / labguard-selfcheck-se-retry fail under lab/PAUSE (Lab Screen off). (src: query 2026-11-15)
- Mojeek Web Search API is paid (free trial only): https://www.mojeek.com/services/search/web-search-api/ (src: query 2026-11-15)
- Public SearXNG JSON only works where the operator enabled `json` in search.formats; some gate it behind a key: https://toolregistry-hub.readthedocs.io/en/latest/tools/websearch/searxng/ (src: query 2026-11-15)
- Keyless options reported (unverified here): Firecrawl search without key within a daily per-IP cap, You.com keyless MCP 100 queries/day: https://www.firecrawl.dev/blog/best-free-web-search-apis , https://parallel.ai/articles/best-free-web-search-api.md (src: query 2026-11-15)
- Scheduled-agent practice: end no-op runs without changes but still report; no-progress detection = identical results over N iterations; separate verifier agent, never self-grading: https://understandingdata.com/posts/autonomous-loops-need-benchmarks/ , https://noqta.tn/en/blog/loop-engineering-ai-agents-developer-guide-2026 (the runner already has noop_chain_holds + haiku verify runs). (src: query 2026-11-15)

## Superseded
- (none yet)

## Sources
- https://noqta.tn/en/blog/loop-engineering-ai-agents-developer-guide-2026
- https://parallel.ai/articles/best-free-web-search-api.md
- https://toolregistry-hub.readthedocs.io/en/latest/tools/websearch/searxng/
- https://understandingdata.com/posts/autonomous-loops-need-benchmarks/
- https://www.firecrawl.dev/blog/best-free-web-search-apis
- https://www.mojeek.com/services/search/web-search-api/
Related: [[dxmt]] [[moltenvk]]
