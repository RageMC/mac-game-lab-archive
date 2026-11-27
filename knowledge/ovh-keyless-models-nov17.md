# OVHcloud keyless endpoint: model list drift (2026-11-17, oversee)

- GET https://oai.endpoints.kepler.ai.cloud.ovh.net/v1/models (no auth) listed 30 ids on 2026-11-17 15:10, chat ones:
  Qwen3.6-27B, nemotron3-omni-30b, Qwen3.5-397B-A17B, DeepSeek-V4.1-Flash-1017, gpt-oss-20b, qwen3.6-35b-a3b,
  Mistral-Small-3.2-24B-Instruct-2506, Qwen3.8-27B, qwen3-vl-30b-a3b, Meta-Llama-3_3-70B-Instruct, Qwen3.5-9B,
  gpt-oss-120b, laguna-xs-2.1, gemma-4-26b-a4b, Qwen2.5-VL-72B-Instruct, nemotron3-nano-30b.
- Retired (POST returns model_not_found): Mistral-Nemo-Instruct-2407, Qwen3-32B, Mistral-7B-Instruct-v0.3, Qwen3-Coder-30B-A3B-Instruct.
- Measured keyless, "17*23" -> 391 through the freellmpool proxy: DeepSeek-V4.1-Flash-1017 (0.6 s direct), gemma-4-26b-a4b (0.6 s),
  qwen3-vl-30b-a3b (0.5 s), qwen3.6-35b-a3b, Qwen3.8-27B, nemotron3-nano-30b, nemotron3-omni-30b (3/3 checks). laguna-xs-2.1 1/3.
- Some models return raw control characters inside JSON strings (Python json.loads needs strict=False); the proxy handles it.
- The provider has a per-IP rate limit; the pool's provider-wide circuit ovh/* opens for ~1-2 min under swarm load.
- Found because a swarm self-research row cited the endpoint (source given there: zilong-router PR https://github.com/sudtanj/zilong-router/pull/12 for the noAuth note).
- Automation: tools/provider-check.py ovh_sync() (daily) adds/disables models in freellmpool providers.toml.
