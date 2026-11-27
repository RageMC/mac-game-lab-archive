# Project swarm idled 1 h+: fixed query set exhausted (2026-11-17 oversee)

- Symptom: lab/_project/pool/errors.log logged "refill: queue 0 (0s)" from 04:40 to 05:40; SWARM-CONFIRMED.md stopped at 04:34. ~80 free cloud workers idle.
- Cause: tools/project_swarm.refill() builds queries only from 6 STATUS.md topics x 12 fixed ANGLES = 72; each is re-searched only after 6 h, and every repo's issue pages were exhausted (ipage < 0, restart after 3 days). So the source ran dry every few hours.
- Fix: project_swarm.fresh_queries(): when the queue is empty and no fixed query is due, a free model writes 8 new short GitHub-search queries for one topic (rotating), deduped against `searched`, at most one call per 2 min. Verified: 3 calls in 7 min, queue 0 -> 35, SWARM-CONFIRMED written again 05:47.
- Health check: runner.py "project swarm queue empty since <t>" when the run of zero refills is > 1 h.
- Lesson: any search-driven worker pool with a fixed query list needs a generator fallback, or it idles once the list is used up.
