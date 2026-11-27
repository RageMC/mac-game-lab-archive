# Agent memory storage methods (researched 2026-10-31)
- Letta (ex-MemGPT, renamed 2024-09-23): 3 tiers: core (always in context), recall (history), archival (external). Agent moves items between tiers via tool calls. Compaction triggers near the context limit (sliding window or summarize). Sleep-time compute = consolidate asynchronously off the critical path. Sources: https://docs.letta.com/guides/agents/architectures/memgpt , https://vectorize.io/articles/mem0-vs-letta
- Hybrid retrieval: FTS5 BM25 + vector kNN fused by Reciprocal Rank Fusion; k=60 is the common default (some use 5); tune it. Fallback to keyword when embeddings are down. bm25() is negative, lower = better. Sources: https://instagit.com/tirth8205/code-review-graph/relationship-fts5-full-text-search-vector-embeddings.md , https://docs.rs/cmdhub-shared/latest/cmdhub_shared/aci/constant.RRF_QUERY.html
- Status here: tools/kb already does all of this (FTS5 + nomic-embed-text + RRF, keyword fallback). Tier layout is in MEMORY-RULES.md. No change needed.
- Open: Ollama embedding integration not verified against Ollama docs.

## Upkeep 2026-11-01
- Reviewed again: hybrid kb (FTS5 BM25 + Ollama nomic-embed-text, RRF k=60) + topic tiers still the best fit; no new method adopted. Letta/MemGPT-style tiers match the existing archive/ scheme.
- Sizes after upkeep: SOURCES.md 110 KB (727 unique rows, nothing old enough to archive), STRATEGY.md 4.8 KB (full copy in archive/STRATEGY-full-20261101.md), knowledge/ all topics < 8 KB (max moltenvk.md 7.8 KB).

- 2026-11-04 recheck: hybrid FTS5 + Ollama embeddings + RRF k=60 still the best fit at this scale; Letta-style tiers already mirrored by Tier1/2/3. Details: MEMORY-RULES.md "Upkeep 2026-11-04".
