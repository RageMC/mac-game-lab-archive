# RocketRide (rocketride-org/rocketride-server) evaluation, 2026-11-20

Verdict: PARKED. Not installed, not tested. Does not clearly reduce Claude usage; the one concrete path (local model via Ollama) is unverified.

Facts (sources):
- MIT license, primary language Python, 20,008 stars, last push 2026-11-20 (GitHub API via gh; https://github.com/rocketride-org/rocketride-server).
- Self-described "AI meta-harness" / AI development environment: pipelines saved as .pipe JSON, built visually in an IDE extension, executed by a C++ runtime; Python and TypeScript SDKs; built-in MCP server (https://github.com/rocketride-org/rocketride-server, README via WebFetch).
- Local run: IDE extension "Local" option, or Docker image ghcr.io/rocketride-org/rocketride-engine (amd64 only, so on this M1 Max it would run under emulation) (README via WebFetch).
- No sign-up for the local path; LLM nodes need a provider API key; RAG also needs a vector DB such as Qdrant (README via WebFetch).
- Does NOT state it reduces Claude API calls. Its only Claude mention is auto-detecting coding agents such as Claude and Cursor (README via WebFetch).
- The repo contains 57 code-search hits for "ollama" (gh search/code), so some Ollama support exists; not verified as a working provider.
- Third-party listings disagree on stars (5k-20k) and on the install package name (rocketride vs rocketride-ai); treat as unreliable (https://awesome.ecosyste.ms/projects/github.com%2Frocketride-org%2Frocketride-server, https://dev.co/ai/mcp/rocketride-server).

Why parked: the lab's goal is Windows games and Claude-usage savings; RocketRide is an agent-pipeline framework with no evidence it replaces Claude calls. Re-check only if an Ollama provider node is documented and a local pipeline is shown to run.
Smallest safe test if revisited: arm64-native or Python SDK only, local Ollama model, one pipeline, measure calls to Claude = 0.
