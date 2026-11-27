# Memory upkeep 2026-11-10 (research + results)

## Research (WebSearch, standard mode)
- Hierarchical summaries / MemGPT-Letta tiers: agent pages paging between context, recall and archival tiers; summaries of summaries keep old history as a thin trace but lose open loops and constraints unless the prompt keeps them. Sources: https://arxiv.org/pdf/2607.08032 ; https://arxiv.org/pdf/2603.07670 ; https://agentic-ai-wiki.vercel.app/deep-dives/context-compaction ; https://www.noze.it/en/insights/letta-memgpt/
- SQLite FTS5 vs embeddings: hybrid FTS5 + vectors with RRF helps most on paraphrased queries; no controlled head-to-head benchmark exists; self-reported numbers only. Sources: https://dev.to/tomleelive/fts-vs-hybrid-memory-search-a-real-world-benchmark-54ka ; https://blog.clawsouls.ai/posts/fts-vs-hybrid-memory-benchmark/ ; https://chatpaper.com/paper/269769
- Karpathy LLM Wiki: three layers (raw sources, LLM-owned wiki, schema file); ops ingest/query/lint; lint = contradictions, stale claims, orphans, gaps. Sources: https://pub.towardsai.net/andrej-karpathy-killed-rag-or-did-he-the-llm-wiki-pattern-7824d876e790 ; https://zby.github.io/commonplace/sources/karpathy-llm-wiki.ingest/

## Conclusion
Matches what the system already runs (kb FTS5 + embeddings RRF, tiers, wiki lint). No new storage method adopted.

## Results this run
- Wiki pages split with tools/wiki-split.py: dragons-dogma-2 (47 KB -> parent 5 KB + 7 parts), dxmt (35 KB -> 6 parts), mullion (20 KB -> 4), moltenvk (11 KB -> 3), fex (24 KB -> 5), notproton (30 KB -> 6), rosetta (19.5 KB -> 4). Verified: src link multiset identical before/after for each.
- Lint fixes: cursor-hiding source repathed to done/; "blocked" wording reworded on dd2 parts 5-6; nested src tag fixed in d3dmetal-part-8; DD2 links the orphan dd2-hot-pipeline page.
- Concurrency hazard: wiki-split ran twice at once (local worker + manual). Do not start a second copy while one runs.
