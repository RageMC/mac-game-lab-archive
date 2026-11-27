# Runner: dry discovery rounds spaced (2026-11-17)
- Observed: 5 discovery rounds in 14 min (10:03-10:17), each ~$0.15-0.25, most found 1-3 low-value sources; the only spacing rule (DISCOVERY_GAP 90 min) applied only while weekly burn > sustainable. (src: logs/20261117-10*-discovery.jsonl)
- Change: after a round that queued no task, wait 40 min (DISCOVERY_DRY_GAP), except within 3 h of the weekly reset. Health check flags >=5 rounds/hour. (src: lab/CHANGES.md 2026-11-17)
