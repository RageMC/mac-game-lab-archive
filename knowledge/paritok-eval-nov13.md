# Paritok-4b-v1 evaluation (2026-11-13) — verdict: REJECT for the runner (not tried live)
Repo: https://github.com/Paritok-official/paritok-4b-v1 (Apache 2.0, ~1446 stars, released Jul 2026, 2 maintainers).
What: local proxy (port 8080, set ANTHROPIC_BASE_URL) that filters tool schemas, compresses tool results/file reads ([REF:id], agent may call read_original), summarizes old history, using a 4B model (Ollama q4 ~2.5 GB, or vLLM on 24 GB GPU). Hosted option needs a Paritok key ($0.30/1M tok) -> excluded.
Evidence (README, own benchmark, SWE-bench Lite 300): solved 122 uncompressed vs 109 compressed (89.3% retained, McNemar p=0.079) at only ~28% compression. Headline "25% turn 1 / 85%+ saturated" figures are calculations/projections, not measurements; only measured session: 22.2% on one 5-turn task. v1 Python-heavy.
Why rejected here:
1. Lossy: ~11% fewer solved tasks; our runner tasks (RULES-bound lab runs, verification) cannot afford silent quality loss.
2. Needs a local 4B model running; conflicts with lab rule "local AI fully off during game runs" and costs RAM/GPU on the M1 Max.
3. claude -p runs use subscription OAuth; pointing ANTHROPIC_BASE_URL at a proxy risks the login/refresh path (concurrent-lane OAuth race already a known breaker).
4. Real savings already come from per-role context slices, model caps, digests and free-model bulk reads (see CHANGES.md); the measured gain is ~22-28%, projections unproven.
Not measured live (no A/B run) — decision from README evidence only. Revisit if v2 (<20% compression target, no solve-rate loss) ships and is independently benchmarked.
