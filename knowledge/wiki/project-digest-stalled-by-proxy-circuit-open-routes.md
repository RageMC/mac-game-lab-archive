---
type: concept
title: Project digest stalled by proxy circuit-open routes
aliases: ["project digest stalled by proxy circuit-open routes"]
tools: []
games: []
status: unknown
origin: fileback
updated: 2026-11-17
sources: []
---
# Project digest stalled by proxy circuit-open routes

## Current
- Symptom: ~/src/triptych docs/research/DIGEST.md unchanged 15:23 -> 18:20; lab/_project/pool/errors.log had 165 "digest <model>: HTTP Error 502" lines, all 7 DIGEST_MODELS. (src: query 2026-11-17)
- Cause (checked by hand through the proxy): the 502 body is `all providers exhausted (<model>: skipped (persistent circuit open))`. freellmpool keeps circuit state in ~/.config/freellmpool/route_health.json; at 18:25, 70 of 163 routes were not closed. Provider-wide circuits (`ovh/*`, `nvidia/*`, `kilo/*`) open for ~10-30 s at a time after rate-limit failures caused by the project swarm's own load; the digest's 2 tries 30 s apart kept landing in open windows. (src: query 2026-11-17)
- A real 45 KB digest prompt by hand: kilo/nvidia/nemotron-3-ultra-550b-a55b:free OK 67 s (5.2 KB out), ovh/gpt-oss-120b OK 71 s (16 KB out); ovh/DeepSeek-V4.1-Flash-1017 "empty completion"; cohere/command-a-03-2025 circuit open. (src: query 2026-11-17)
- Fix: tools/project_swarm.py route_open(m) reads route_health.json (model key and `<provider>/*`); digest tries closed routes first and waits up to 90 s for a closed window before each call; the two working models added to DIGEST_MODELS; thread join 300 -> 720 s. runner.py health check: DIGEST.md > 4 h old with > 2 KB confirmed findings waiting. Test: tests/project-digest-circuit.sh. (src: query 2026-11-17)
- Unverified at write time: the first live digest after the worker reloads the code. (src: query 2026-11-17)

## Superseded
- (none yet)

## Sources
- (none yet)
See also: [[lab-system-notes]]
