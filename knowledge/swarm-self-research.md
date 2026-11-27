# Swarm self-research (tools/swarm.py) — lessons

- 2026-11-07: a "pick only items older than N days" scheduler silently turns a 4-hourly job into an every-N-days job once
  every item has run once. Pick the oldest item when the gap has passed instead. Health checks must watch the job's own
  clock (lab/swarm-self/state.json 'last'), not an output file that a 'nothing useful' round never touches, and must stay
  on in the modes where the job is supposed to run (lab/PAUSE).
- Proposals already rejected with evidence (do not re-propose): keyless provider adds already in the pool, logit-based
  hallucination scorers (keyless APIs expose no logits), tokenmax (duplicates fanout.py), Kaon steam_dev.cfg force-platform
  (would touch the user's native Steam games). See inbox/SWARM-SELF.md '>' notes.
- Queued: Unity `-screen-fullscreen 0` default + IL2CPP robuffer forwarder (https://github.com/synion/mac-wine-games).
