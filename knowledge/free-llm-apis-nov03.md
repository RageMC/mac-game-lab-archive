# Free LLM APIs (researched 2026-11-03)

Set up: freellmpool 0.13.0 (MIT, PyPI, `uv tool install freellmpool`) runs as LaunchAgent `local.claude-freellm`
(tools/freellm-proxy.sh, 127.0.0.1:8765/v1, OpenAI + Anthropic compatible). tools/llm.py = cloud first, local Ollama fallback
(never local while Wine runs). Used by local-digest.py and local-worker.py; `la-cloud` for agent work; `freellm` MCP in every
Claude Code session (user scope).

Keyless, working now: OVHcloud AI Endpoints (Qwen3.5-397B-A17B, gpt-oss-120b, Qwen3-Coder-30B, Llama-3.3-70B), Kilo Gateway
(~200 req/h/IP; Nemotron-3-Ultra-550B, MiniMax-M2.7, openrouter/free, kilo-auto/free), Pollinations (gpt-oss-20b, per-IP limit),
LLM7 (~60/h without token; its "pro" Claude/Gemini resale routes are paid — not used).
Need a free account key (user must sign up; put in ~/.config/freellm/keys.env, then
`launchctl kickstart -k gui/$(id -u)/local.claude-freellm`): OpenRouter (:free models, 20 rpm, 50/day or 1000/day after $10 ever),
Groq, Gemini AI Studio, Mistral, NVIDIA NIM, Cloudflare Workers AI (10k neurons/day), Cohere, HF router, Z.ai GLM (~1000/day),
ModelScope (2000 calls/day), Ollama Cloud, Requesty (200/day), Aion. Cerebras is now a one-time $5 trial.
Dead: GitHub Models (retired mid-2026; endpoint returns plain "OK"), Gemini CLI free tier (ended 2026-06-18).
Free agent CLIs: OpenCode + Zen free models, Kilo Code (Kilo Gateway free models).
Local: agent-fast = Qwen3.5-MoE 35B nvfp4, agent-smart = Qwen3.5 27B nvfp4 — already the recommended class for 64 GB M1 Max.
Sources: openrouter.ai/pricing, 0xzr.github.io/freellmpool provider list, github.blog changelog 2026-06-16, cheahjs/free-llm-api-resources.
