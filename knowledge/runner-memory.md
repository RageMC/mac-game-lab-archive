# Runner memory design (updated 2026-10-28)
How the runner stores/searches what it learns; rules in ~/claude-queue/MEMORY-RULES.md.
## Current state
- 3 tiers (MemGPT/Letta-style): T1 INDEX.md + STRATEGY.md + REPORT.md tail (always read); T2 knowledge/<topic>.md <8 KB; T3 archive/, done/, REPORT.md, ~/src/*.md (search only).
- `tools/kb` (2026-10-28): stdlib Python, one SQLite file kb.sqlite. Chunks = markdown sections, ≤1600 chars, 300 overlap. FTS5 BM25 (heading weight 2, tokenchars `#_-.` so `#2886`, `MVK_CONFIG_X` match) + Ollama `nomic-embed-text` 768-d (prefixes `search_document:`/`search_query:`, normalized float32 BLOBs, brute-force cosine) fused by RRF k=60. Auto incremental reindex by mtime. First build: 41 files/242 chunks in 6.6 s, db 1.5 MB; query ~0.15 s.
- Upkeep task every 10 runs = background consolidation ("sleep-time compute"); REPORT.md auto-rotates to archive/ at 300 KB.
## Findings (research 2026-10-28)
- Hybrid BM25+vector with RRF beats either alone on technical notes; vector-only misses exact IDs, BM25-only misses meaning (blakecrosley: 49,746 chunks, 83 MB SQLite, Model2Vec 8 MB). RRF k=60 avoids score normalisation (Memori, Llama Stack).
- OpenClaw builtin memory: MEMORY.md + memory/*.md, ~400-token chunks/80 overlap, SQLite FTS5 + sqlite-vec, recency decay + importance + MMR, keyword fallback when embeddings fail, atomic temp-db rebuilds.
- Letta: core memory blocks (always in context, agent-edited) + recall (history, searchable) + archival (embeddings); sleep-time agent consolidates in background.
- Compression = deliberate promotion: archive before dropping, agent chooses what to promote (Kellogg).
## Open questions / possible next steps
- If chunks exceed ~20k, brute-force cosine gets slow → add sqlite-vec (pip) or Matryoshka-truncate nomic vectors to 256-d.
- Recency/importance weighting (OpenClaw) not implemented; add if old REPORT chunks crowd out current knowledge.
- Knowledge graph of entities (issue #, repo, game, layer) not needed yet; reconsider if cross-topic questions fail.
## Key links
- https://docs.openclaw.ai/concepts/memory-builtin.md OpenClaw hybrid memory design
- https://blakecrosley.com/es/blog/ai-agent-memory-architecture local hybrid memory, measurements
- https://timkellogg.me/blog/2025/06/15/compression memory layers as compression
- https://docs.letta.com/guides/agents/architectures/memgpt Letta/MemGPT tiers
- https://pypi.org/project/py-memori/ Memori RRF k=60
- https://www.pingcap.com/?p=31661 local-first RAG, FTS5+sqlite-vec

## la usage audit (2026-10-31)
- Why 0 `la` calls: RULES.md asks for `la` in prose only. The guard (tools/runner-read-guard.py) blocked only Read and a bare `cat` of files >60 KB, so `sed`, `head`, `awk`, `cat F | head` and 5-60 KB files got through (e.g. GAME-COMPAT.md 89 KB, NEEDS-USER.md 23 KB, SOURCES.md 178 KB read via head/sed/grep).
- Fix (2026-10-31): guard threshold 5 KB; bash readers checked in every pipeline stage; narrow windows (head -n <=200, sed -n a,bp span <=200) and `sed -i` pass.
- Hard check: runner.py audit_run() after each run counts big reads and `la` calls; >5 reads and 0 `la` writes logs/la-violations.log and health_problems() reports it for 24 h. Backup: backups/runner.py.pre-la-audit-20261031-2009.

## Upkeep 2026-11-03
- All knowledge/*.md under 8 KB; knowledge/index/*.md under 8 KB; hub INDEX.md lists 5 groups.
- SOURCES.md: compact-sources.py dry run and apply both gave 740 sources, 0 archived (no no/dead older than 30 days); size unchanged at 112 KB. Backup: archive/SOURCES-pre-upkeep-20261103-r2.md.
- STRATEGY.md trimmed 6.7 KB -> 4.5 KB; old version in archive/STRATEGY-pre-upkeep-20261103.md.
- Retrieval: tools/kb already hybrid (FTS5/BM25 + Ollama embeddings, RRF k=60); no new method added.
