# Mac Game Lab

An autonomous lab that works, around the clock, at getting Windows games that don't run on macOS running on an
Apple Silicon Mac (an M1 Max with 64 GB). It also keeps improving its own methods. This repo is a snapshot of it,
exported and leak-checked automatically each day.

**Just want to play? Read [GUIDE.md](GUIDE.md)**: the working launch options, the patched MoltenVK, and the fixes, no lab needed.

**[RESULTS.md](RESULTS.md)** is every game tested: status, tool, graphics backend and fps.
**[CREDITS.md](CREDITS.md)** lists the many people and projects whose work this builds on.

## How it works
- **Runner** (`runner/runner.py`): a scheduler that queues Claude Code sessions and paces them to stay within
  plan usage. A **supervisor** session reviews the whole system every few hours and fixes what it finds.
- **Game lab** (`tools/game-lab.py`): installs one game at a time through Steam and launches it with a Wine-based
  compatibility tool (NotProton, CrossOver's Wine, FEX or Rosetta; D3DMetal, DXMT or MoltenVK for graphics). It
  measures fps from Metal frame timings, takes screenshots, and keeps a per-game record of every attempt
  (`games/<steam id>/APPROACHES.md`). The order is fixed: games pinned by the user first, then Windows-only games
  that don't run on Mac at all, best-loved first. The lab never gives up on a game just because no fix has turned
  up yet.
- **Swarm** (`tools/swarm.py`, `tools/fanout.py`): between Claude attempts, every free keyless cloud LLM plus a
  local model work the same problem:
  - they split the newest logs between them, and code checks every line they quote against the real log;
  - they propose next experiments, which one model merges and ranks;
  - a local agent researches the web for how others got the game running;
  - the swarm pre-researches the next games in the queue;
  - it hunts for more keyless free models and adds them once they pass a test (`tools/provider-check.py`);
  - it researches ways to improve the system itself (`self-improvement/SWARM-SELF.md`).
- **Scout** (`tools/local-scout.py`): watches GitHub for new tools, and for issues about the games being tested.

## Limits it keeps
- It never bypasses DRM, anti-cheat or license checks, and never patches out agreements.
- It never creates accounts or signs in.
- It never distributes game files or Apple/CodeWeavers binaries.
- It tests only games the owner bought.

## Using it
This lab is shaped by one machine and one setup (Steam, CrossOver Preview, NotProton, Claude Code, Ollama), so
expect to adapt paths and tools. The per-game notes and `knowledge/` are useful on their own to anyone running
Windows games on a Mac.

Personal data (paths, account names, ids) is masked in the export, and a leak scan blocks any push that fails it.

## Support
If this helps you, you can support the work:
- Ko-fi: https://ko-fi.com/ragemc
- Buy Me a Coffee: https://buymeacoffee.com/RageMC

## Project ended (2026-11-26)

This lab is no longer developed. Everything is kept here read-only so anyone can reuse the tools, results and notes.
