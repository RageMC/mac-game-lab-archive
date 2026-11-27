# Memory storage research (2026-11-11 upkeep)
- Hybrid SQLite memory with FTS5 BM25 + local vectors + RRF k=60: vstash https://arxiv.org/pdf/2604.15484 ; MemX https://arxiv.org/pdf/2603.16171v1.pdf ; semantic-memory 0.3.0 https://docs.rs/crate/semantic-memory/0.3.0 ; Memori https://pypi.org/project/py-memori/ (RRF + decay score)
- Letta/MemGPT tiers: core (pinned blocks), recall (conversation history, recursive summaries), archival (indexed facts). https://docs.letta.com/guides/agents/architectures/memgpt
- Verdict: current kb (FTS5 + nomic-embed-text + RRF k=60) already matches the common pattern. Possible add: per-query IDF or decay score. Not implemented here.
