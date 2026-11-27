---
type: concept
title: Local-model-only pause (PAUSE-LOCAL)
aliases: ["local-model-only pause (pause-local)"]
tools: []
games: []
status: unknown
origin: fileback
updated: 2026-11-16
sources: []
---
# Local-model-only pause (PAUSE-LOCAL)

## Current
- User (main chat, 2026-11-16 20:19 EST): "why is it paused i only wanted the local model to be paused". (src: query 2026-11-16)
- The main chat had paused the local model by booting out local.claude-llama-cpu AND local.claude-localworker and unloading Ollama (18:55). That stopped the worker's cloud-only jobs too (heartbeat 156 min old, health check queued a self-fix that would have restarted everything). (src: query 2026-11-16)
- The per-message freellm-assist hook (fanout.py ask, local/agent-fast in models()) reloaded agent-fast at 21:56 anyway: there was no marker, only wine_running() guards. (src: query 2026-11-16)
- Fix: ~/claude-queue/PAUSE-LOCAL marker honoured by llm.py (local_paused), fanout.py, swarm.agent_bin, ~/.local/bin/la, local-worker (captions, post-game resume), game-lab resume_local_ai, model-bench; runner.py health_problems unloads loaded Ollama models and boots out llama-cpu while the marker exists. Local worker restarted (cloud jobs only). Test tests/pause-local-test.sh. (src: query 2026-11-16)

## Superseded
- (none yet)

## Sources
- (none yet)
See also: [[lab-system-notes]]
