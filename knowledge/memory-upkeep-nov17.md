# Memory upkeep 2026-11-17
- SOURCES.md 162726 -> 162491 bytes; only 1 no/dead source older than 30 days (most no/dead rows are dated 2026-10-28, still inside the window). Backup: archive/SOURCES-pre-upkeep-20261117.md.
- Indexes rebuilt (wiki reindex: 97 topics; build-index.py ran).
- Lint: 16 findings. 3 "OVER 8 KB" are index category sections (wiki/index.md 11.8 KB), not pages; pages need no split.
- Open lint: DEAD SOURCE refs in dragons-dogma-2-part-5, dxmt-part-3, notproton-part; orphans freellmpool-openrouter-ms-reset-circuit-bug and local-model-only-pause-pause-local.
- Storage method reviewed: keep current stack (SQLite FTS5 + nomic-embed-text + RRF, per MEMORY-RULES); no change.
