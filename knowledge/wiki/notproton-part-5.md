---
type: tool
title: NotProton (Steam compat tool for macOS): Part (5)
aliases: ["notproton-part-5"]
tools: ["notproton"]
games: ["dragons-dogma-2"]
status: partial
updated: 2026-11-10
sources: ["lab/2054970/SWARM.md"]
---
# NotProton (Steam compat tool for macOS): Part (5)

## Current
- NotProton logs  when a game exits with status 143. (src: lab/2054970/SWARM.md)
- NotProton logs  when the helper script (iscriptevaluator.exe) finishes successfully. (src: lab/2054970/SWARM.md)
- NotProton logs  upon receiving a termination signal. (src: lab/2054970/SWARM.md)
- NotProton logs  when the game terminates unexpectedly. "=== game exited status=143, killing wine prefix ===" (src: lab/2054970/SWARM.md)
- NotProton logs  indicating the helper script finished while the main game executable failed. "=== helper exited status=0 ===" (src: lab/2054970/SWARM.md)
- NotProton logs  as part of its shutdown sequence. "=== termination signal received, killing wine prefix ===" (src: lab/2054970/SWARM.md)
- NotProton logs  when a game process ends with SIGTERM, indicating an unexpected termination. "<=== game exited status=143, killing wine prefix ===>" (src: lab/2054970/SWARM.md)
- NotProton logs  when it receives a termination signal for the game process. "<=== termination signal received, killing wine prefix ===>" (src: lab/2054970/SWARM.md)
- NotProton’s Wine prefix lacks the Windows Foundation Universal API contract, causing the Dragon’s Dogma 2 installer to crash with a TypeLoadException. (src: lab/2054970/SWARM.md)

## Superseded
- (none yet)

## Sources
- Parent: [[notproton]]
Related: [[dragons-dogma-2]] [[notproton]]
