# awesome-ralph evaluation (2026-11-11)
Source: https://github.com/snwfdhmp/awesome-ralph (README read via fanout map, grounded quotes).
Verdict: REJECTED as a tool (nothing to install: it is a link list); technique already in use.
- Ralph = "runs a coding agent in a loop, with fresh context on every iteration, until a specification is fulfilled". Listed: Claude Code plugins (ralph-claude-code, choo-choo-ralph), standalone CLIs (ralphy, snarktank/ralph), MartinLoop (budget stops, verifier gates), ralph-copilot (needs GitHub Copilot, paid).
- Our system already has the equivalent: runner.py lanes + lab tasks, agentiloop, sweep.py (stack+bisect), findings-to-tasks keep/revert. Extra wrapper loops would duplicate and add Claude cost with no measurable gain; nothing run, so no CHANGES.md entry.
- Only idea worth borrowing: verifier gates / budget stops per loop (already enforced by pace gate, LAB_CAP, OCR gates).
