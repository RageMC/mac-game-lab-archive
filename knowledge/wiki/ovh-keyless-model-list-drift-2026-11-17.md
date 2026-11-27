---
type: concept
title: OVH keyless model list drift (2026-11-17)
aliases: ["ovh keyless model list drift (2026-11-17)"]
tools: []
games: []
status: unknown
origin: fileback
updated: 2026-11-17
sources: ["https://github.com/sudtanj/zilong-router/pull/12", "https://oai.endpoints.kepler.ai.cloud.ovh.net/v1/models"]
---
# OVH keyless model list drift (2026-11-17)

## Current
- GET https://oai.endpoints.kepler.ai.cloud.ovh.net/v1/models (no auth) listed 30 ids on 2026-11-17 15:10, chat ones: (src: query 2026-11-17)
- Retired (POST returns model_not_found): Mistral-Nemo-Instruct-2407, Qwen3-32B, Mistral-7B-Instruct-v0.3, Qwen3-Coder-30B-A3B-Instruct. (src: query 2026-11-17)
- Measured keyless, "17*23" -> 391 through the freellmpool proxy: DeepSeek-V4.1-Flash-1017 (0.6 s direct), gemma-4-26b-a4b (0.6 s), (src: query 2026-11-17)
- Some models return raw control characters inside JSON strings (Python json.loads needs strict=False); the proxy handles it. (src: query 2026-11-17)
- The provider has a per-IP rate limit; the pool's provider-wide circuit ovh/* opens for ~1-2 min under swarm load. (src: query 2026-11-17)
- Found because a swarm self-research row cited the endpoint (source given there: zilong-router PR https://github.com/sudtanj/zilong-router/pull/12 for the noAuth note). (src: query 2026-11-17)
- Automation: tools/provider-check.py ovh_sync() (daily) adds/disables models in freellmpool providers.toml. (src: query 2026-11-17)

## Superseded
- (none yet)

## Sources
- https://github.com/sudtanj/zilong-router/pull/12
- https://oai.endpoints.kepler.ai.cloud.ovh.net/v1/models
See also: [[lab-system-notes]]
