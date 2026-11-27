

## 2026-11-05 14:22 search: new free LLM API providers no signup no API key keyless OpenAI-compatible
> REJECTED (supervisor 2026-11-07): Pollinations/OVH/Kilo/LLM7 keyless routes are already in the pool (freellmpool providers health: pollinations/llm7/ovh ok); failover + dead/latency tables already in tools/llm.py; LLM7 key, Groq, HF, Cloudflare need accounts (user adds keys later).
# System Improvements for freellmpool + Ollama Swarm

## Ideas from Researched Pages

- **Add Pollinations as a keyless route to the freellmpool** | Pollinations offers 4 enabled routes with no API key needed, anonymous rate-limited per IP — adds capacity without any signup friction | https://0xzr.github.io/freellmpool/free-llm-api-providers-list.html | small

- **Add OVHcloud AI Endpoints keyless tier to the pool** | 17 enabled routes (chat + embeddings + Whisper) accessible anonymously without a key — significantly expands the pool's keyless capacity | https://0xzr.github.io/freellmpool/free-llm-api-providers-list.html | small

- **Add Kilo Gateway as a keyless route** | 13 enabled routes, anonymous at ~200 req/hour per IP — another no-signup option that increases pool resilience | https://0xzr.github.io/freellmpool/free-llm-api-providers-list.html | small

- **Register LLM7.io (optional key) for ~60/hr capacity** | LLM7 offers ~60/hr without a key and up to 500K tokens/day with one — low-friction registration adds meaningful throughput to the pool | https://0xzr.github.io/freellmpool/free-llm-api-providers-list.html | small

- **Route sensitive prompts through non-training providers only** | Google AI Studio, Mistral, and Cohere explicitly use inputs for model training outside EU/UK/EEA. Groq, OpenRouter, Cerebras, and Cloudflare Workers AI all say "No" to data training — route game-research prompts through those to keep context private | https://openrouter.ai/blog/tutorials/free-llm-apis-compared/ | small

- **Implement explicit failover logic across 2-3 providers** | OpenRouter's analysis recommends testing 2-3 options and implementing failover — the freellmpool pools routes but should also have a documented failover strategy (e.g., if freellmpool hits rate limits, fall back directly to Groq or Cerebras) | https://openrouter.ai/blog/tutorials/free-llm-apis-compared/ | small

- **Use the :free suffix convention for OpenRouter model selection** | OpenRouter supports appending `:free` to any model ID to guarantee a free-tier model — useful for ensuring the swarm always picks free models from the OpenRouter endpoint | https://www.dataiku.com/blog/best-llm-apis-for-developers | small

- **Add Groq LPU as a direct fallback for speed-critical tasks** | Groq's LPU hardware delivers 280-1000 tokens/sec on Llama 3.3 70B — when the swarm needs fast responses (e.g., quick idea panels), route directly to Groq instead of through the pooled proxy | https://www.dataiku.com/blog/best-llm-apis-for-developers | small

- **Monitor daily quotas per provider and rotate** | Multiple providers have per-day caps (Groq: 1000 req/day, Google: 1500 req/day, Cohere: ~100/day). Track usage per provider and rotate which models go through which provider to avoid hitting caps mid-research session | https://openrouter.ai/blog/tutorials/free-llm-apis-compared/ | medium

- **Use HuggingFace Inference for open-weight model testing** | HuggingFace offers $0.10/month free credits across hundreds of models — useful for testing alternative open-weight models that might perform better for game-specific research tasks | https://www.dataiku.com/blog/best-llm-apis-for-developers | small

- **Leverage the freellmpool's built-in usage tracking** | freellmpool tracks per-day usage as you go — use this to proactively switch providers before hitting caps rather than discovering throttling mid-task | https://0xzr.github.io/freellmpool/free-llm-api-providers-list.html | small

- **Consider Cloudflare Workers AI for edge-deployed inference** | 20+ models, no credit card, ~10K neurons/day — could be useful for lightweight inference tasks at the edge without adding signup overhead | https://openrouter.ai/blog/tutorials/free-llm-apis-compared/ | small


## 2026-11-05 18:29 search: freellmpool new providers release notes
> REJECTED (supervisor 2026-11-07): `providers health` has no --refresh in freellmpool 0.13.0 and llm.py already learns dead/latency from real calls (dead.json, latency.json updated 20:07); tokenmax fan-out+synthesis duplicates fanout.py ask/map, which also quote-verifies.
# freellmpool System Improvements — self-1.md

Ideas drawn from reading freellmpool's GitHub, CHANGELOG, CAPACITY, MCP, and provider-list pages.

- Adopt `freellmpool benchmark` before every agent session to seed fresh latency-aware routing | latency-aware routing (fast vs quality) is useless with stale timing data; benchmark probes each provider and updates the routing table so `FREELLMPOOL_ROUTING=fast` picks the truly fastest tier | source: github.com/0xzr/freellmpool (CHANGELOG, CAPACITY.md) | effort: small

- Run `freellmpool providers health --refresh` in a cron or pre-agent hook to keep a live picture of which free tiers are actually up | `capacity status` is cache-first and offline by default; `providers health` sends real test requests and reports latency or failure, catching 429s and downtime that stale cache misses | source: github.com/0xzr/freellmpool/blob/main/docs/CAPACITY.md | effort: small

- Use `freellmpool tokenmax` (fan-out to 2-5 models + synthesis) for the hardest reasoning tasks in the game-fix swarm | the swarm already splits logs across models; tokenmax does the same fan-out + synthesis pattern natively with live progress notifications, saving custom orchestration code | source: github.com/0xzr/freellmpool/blob/main/docs/MCP.md | effort: small

- Add the `grounded-reader` role for the system's reading/research tasks | freellmpool ships pre-built roles (coder, critic, summarizer, grounded-reader, long-context, cheap, fast, second-opinion); `grounded-reader` is explicitly designed for faithful Markdown reading without hallucination — ideal for reading docs, changelogs, and web pages | source: github.com/0xzr/freellmpool/blob/main/docs/MCP.md | effort: small

- Enable `FREELLMPOOL_ROUTING=quality` for the game-fix reasoning tasks and `FREELLMPOOL_ROUTING=fast` for trivial lookups | freellmpool's routing modes let you pick strongest-tier vs lowest-latency; quality saves stronger free models for harder prompts while fast handles triage/drafting cheaply | source: github.com/0xzr/freellmpool/blob/main/CHANGELOG.md | effort: small

- Use `freellmpool local discover` + `local import` to add the local Ollama (agent-fast) model into the pool | freellmpool can discover and import local LM Studio, Ollama, and llama.cpp endpoints as pin-only routes without LAN scanning; this would let the swarm also route to the local Ollama model alongside cloud free tiers | source: github.com/0xzr/freellmpool/blob/main/CHANGELOG.md | effort: small

- Run `freellmpool keys checklist --target 5` periodically to track which free-tier providers need manual keys to reach target capacity | the checklist shows exactly which providers to configure and what env vars to set, keeping the pool growing as new free tiers appear or old ones change limits | source: github.com/0xzr/freellmpool/blob/main/docs/CAPACITY.md | effort: small

- Use `freellmpool catalog sync` to pull the latest provider catalog without mutating routing | the advisory external catalog sync downloads a sanitized public list into local cache — it does not modify packaged providers.toml or add routes automatically — keeping the pool fresh with new free-tier providers | source: github.com/0xzr/freellmpool/blob/main/docs/CAPACITY.md | effort: small

- Adopt the `metaswarm` profile for the agent swarm's architecture | freellmpool ships a metaswarm profile mirroring: one free/cheap worker lane through the local proxy, one larger reviewer lane, and paid escalation only for final review — matches the existing "swarm splits logs across models with quote verification" pattern | source: github.com/0xzr/freellmpool/blob/main/CHANGELOG.md | effort: small

- Use `freellmpool mcp` with `free_llm_panel` and `free_llm_second_opinion` for quote-verified multi-model consensus | the MCP server exposes panel (2-5 models at once) and second-opinion tools that do exactly what the swarm already does — but natively, with live progress and synthesis | source: github.com/0xzr/freellmpool/blob/main/docs/MCP.md | effort: small

- Run `freellmpool doctor` as a pre-flight check before agent sessions | doctor checks version/config/quota/cache/catalog state and exits non-zero for malformed TOML, wrong config types, or catalog validation failures — catching setup issues before they waste API calls | source: github.com/0xzr/freellmpool/blob/main/docs/CAPACITY.md | effort: small

- Use `freellmpool tailnet serve` to expose the proxy on the Tailscale network for cross-machine agent access | if the swarm spans multiple machines, tailnet serve on the 100.x address lets other nodes route through the same pooled free tiers without duplicating the proxy | source: github.com/0xzr/freellmpool/blob/main/CHANGELOG.md | effort: small

- Pin `Requesty` as an additional keyed free-tier provider (5 routes enabled, 200 req/day on zero-priced models, no card) | Requesty was added in 0.13.0 with zero-priced models enabled; it adds capacity without requiring a credit card | source: github.com/0xzr/freellmpool/blob/main/CHANGELOG.md | effort: small

- Use `freellmpool quota_wise` to get headroom advice before hitting rate limits | the tool outputs local-counter-only advice: wait for UTC rollover, lower fan-out, or make an explicit paid choice — preventing wasted fan-out when a provider is near quota | source: github.com/0xzr/freellmpool/blob/main/docs/MCP.md | effort: small


## 2026-11-06 02:13 search: multi-agent LLM swarm orchestration techniques verify answers majority vote
> REJECTED (supervisor 2026-11-07): already in place: hard verifiers first (fanout.py drops claims whose quotes/numbers are not verbatim in the source; 29 kept/2 dropped on this file), mixed-vendor checks (haiku/sonnet runs + opus advisor + separate haiku verify run), anti-giveup in code (lab_focus_guard, LAB_CAP deep dives). Hash-chained ledgers/JIT broker: no measurable gain for this system.
# Multi-Agent LLM Orchestration & Verification Techniques — self-3.md

Synthesized from: Horizon, QWED-Verification, OWL, Looprail, Verity-Harness.
Format: `- <adoption> | <why> | <URL> | <effort>`

## Routing & Orchestration

- **Route through deterministic heuristics before embedding classifier** | Horizon's router uses code heuristics first (v1.2), then an embedding classifier — measured 0/100 misroutes on LiveCodeBench vs 59/100 with v1.1, proving deterministic first-path eliminates misrouting tax entirely | https://github.com/Vexp-ai/horizon | small

- **Best-of-N with adaptive budget beats blind parallel sampling** | Horizon's agentic repair loop scores 44.0 on LiveCodeBench vs 38.0 for best-of-8 at −38% tokens (34.8k vs 56.4k per problem) — sequential search with objective feedback beats blind parallel sampling and keeps a single trace in RAM | https://github.com/Vexp-ai/horizon | small

- **Mixed-vendor loops: cheap model checks expensive one** | Looprail lets each node pick its agent, so a cheap model reviews an expensive one and a critic panel spans providers — catches what three copies of one model never will | https://github.com/saimeda32/looprail | small

- **Fresh-context iterations (Ralph loop pattern)** | Looprail's `context: fresh` rebuilds an executor's prompt each iteration from goal, plan, feedback, and on-disk notes — prevents context drift across loop iterations | https://github.com/saimeda32/looprail | small

- **Self-planning loops from plain-English goals** | Looprail's planner with `generates: graph` proposes the execution graph from a goal; a different model reviews it and a gate holds it for approval — eliminates manual graph construction | https://github.com/saimeda32/looprail | medium

- **JIT capability broker — mount tools on demand** | Verity's `verity broker` catalogs repos/skills without installing, mounts on demand through a vet gate (unvetted instruction-surfaces BLOCKed), leases with TTL, auto-releases disk — unbounded tool-shelf without bloat or supply-chain risk | https://github.com/FutronPrime/verity-harness | medium

## Verification & Truth-Gating

- **Hard verifiers hold final authority; neural judges rejected** | Horizon explicitly rejects neural judges (two documented null results) — if it didn't execute, it isn't verified. Hard verifiers (sandboxed test execution, symbolic math) hold final say | https://github.com/Vexp-ai/horizon | small

- **Deterministic engines for claim verification (SymPy, Z3, SQLGlot, AST)** | QWED provides deterministic proof engines: SymPy for math, Z3 for logic/satisfiability, SQLGlot for SQL structure, Python AST for code safety — a claim that can't be checked is never reported as verified (fails closed) | https://github.com/QWED-AI/qwed-verification | small

- **Fails closed: uncheckable claims never pass** | QWED's core design: if a claim falls outside supported engines, it returns `UNVERIFIABLE`/`BLOCKED` — never `VERIFIED`. This prevents hallucinated verification from masquerading as truth | https://github.com/QWED-AI/qwed-verification | small

- **Anti-overconfidence gate: force model to prove it's not guessing** | Verity's calibration gate makes a model prove its answer isn't a confident guess — measured lifting current-info accuracy from 8% to 91% across 5 models (+12 to +14 per model, deterministic) | https://github.com/FutronPrime/verity-harness | medium

- **Verify in discrimination mode: separate model re-checks** | Verity forces re-checking by a separate/cheaper model in "did this really work? prove it" pass — never self-grading in generation mode. For local-only: the same model in a fresh pass, never self-grading | https://github.com/FutronPrime/verity-harness | medium

- **Blind review: critic sees actual diff, not worker's narrative** | Looprail's `blind: true` shows the reviewer the real workspace diff, never the worker's own story — prevents the worker from rationalizing past failures | https://github.com/saimeda32/looprail | small

- **Anti-gaming rails: protect files are hashed** | Looprail's `protect: tests` hashes test files and framework configs — "make the tests pass" can't be won by editing them; `no_weaker_tests: true` fails any iteration that drops assertions | https://github.com/saimeda32/looprail | small

- **Hash-chained evidence ledger** | Looprail's `ledger: true` records every verdict into a hash-chained, repo-committable audit file; `--verify` recomputes the chain and names the exact break — tamper-evident verification trail | https://github.com/saimeda32/looprail | small

- **SHA-256 proof references on every verified claim** | QWED's `VERIFIED` status always carries a `proof_ref`, a SHA-256 commitment to the evidence — every verified claim is traceable to its proof | https://github.com/QWED-AI/qwed-verification | small

- **Policy guards for deterministic rules (SystemGuard, ConfigGuard, RAGGuard)** | QWED ships 9 policy guards applying deterministic rules: shell command blocking, file path restrictions, secrets detection, retrieval context validation, outbound data control, data residency enforcement | https://github.com/QWED-AI/qwed-verification | small

## Repair & Self-Correction

- **Agentic repair loop: generate → run frozen tests → feed concrete failure → retry** | Horizon's repair loop freezes tests before the loop, feeds only objective feedback (tracebacks, expected vs got), and keeps total budget ≤ best-of-N budget — adaptive, not wasteful | https://github.com/Vexp-ai/horizon | small

- **Self-correct and persist: research the obstacle itself** | Verity agents research the obstacle (GitHub/Reddit/X/StackOverflow) on a wall and force a different approach instead of quitting — enforced mechanically by a Stop-hook + server-side guard, not model goodwill | https://github.com/FutronPrime/verity-harness | medium

- **Anti-giveup guard: "impossible" is forbidden until logs are read** | Verity's Stop-hook blocks concluding "it's down / not authenticated / only you can" without in


## 2026-11-06 02:25 search: LLM hallucination detection grounding quotes verification cheap
> REJECTED (supervisor 2026-11-07): uqlm white-box scorers, Lookback Lens, CoE need logits/attention the keyless APIs do not expose; LettuceDetect/SIMURG add a model per call. fanout.py's verbatim quote check is the cheap deterministic equivalent and already runs.
# self-4.md — Ideas to Improve This System

## 1. Adopt deterministic "model proposes, tools decide" verification (reverify pattern)

**What to adopt/change:** Replace or augment the current quote-verification approach with a two-phase pipeline: the LLM proposes claims, then a deterministic tool (disassembler, pattern-matcher, byte-reader, or file-existence check) verifies each claim against ground truth. Only claims that pass the deterministic check are treated as facts. This is the core pattern from [reverify](https://github.com/2akouwu/reverify): "the model proposes; the tools verify" — on 71 real Windows system files, the AI's textbook answer was wrong 97% of the time, and reverify caught every one with 0 false VERIFIED on 475 known-false claims.

**Why it helps this system:** Your swarm currently does quote verification (checking that quoted text matches source), which catches verbatim hallucinations but not semantic ones (wrong API names, incorrect Wine config options, fabricated env vars). A deterministic gate — e.g., checking that a claimed DLL override actually exists in the Wine prefix, or that a registry key is valid — would catch hallucinations that pass quote verification but are still wrong.

**Source URL:** https://github.com/2akouwu/reverify

**Effort:** small

---

## 2. Add uncertainty quantification scorers from uqlm (black-box + white-box)

**What to adopt/change:** Integrate scorers from [uqlm](https://github.com/cvs-health/uqlm) to assign a confidence score (0–1) to each LLM response before it's used. Use black-box scorers (semantic entropy, exact match, non-contradiction probability) that work with any LLM including free cloud ones behind the proxy, and white-box scorers (min token probability, length-normalized sequence probability) for models that expose token probabilities. The LLMPanel scorer lets you use a panel of LLM judges (e.g., your swarm models) to cross-check claims.

**Why it helps this system:** The swarm splits logs across models — adding a per-response confidence score lets you filter out low-confidence responses before they influence decisions. Black-box scorers require no API keys and work with Ollama/local models. White-box scorers give single-generation scoring (minimal latency, zero extra cost) for models that support it. Ensemble scorers combine multiple individual scorers for more robust estimates.

**Source URL:** https://github.com/cvs-health/uqlm

**Effort:** small

---

## 3. Implement attention-based "Lookback Lens" for contextual hallucination detection

**What to adopt/change:** Add a lookback-ratio classifier that measures the ratio of attention weights on the provided context versus the model's own generated tokens. A linear classifier on these ratios detects contextual hallucinations — when the model attends more to its own prior generations than to the provided context, hallucination is likely. This is from [Lookback-Lens](https://github.com/voidism/Lookback-Lens), which achieved 0.914 AUROC on test and transfers across models (a detector trained on a 7B model works on a 13B model without retraining).

**Why it helps this system:** Your system provides context (research findings, logs, docs) to LLMs. The lookback lens detects when the LLM is ignoring that context and making things up instead. Since it only needs attention weights (available from most models), it's cheap to run as a post-hoc check on every response.

**Source URL:** https://github.com/voidism/Lookback-Lens

**Effort:** small

---

## 4. Add span-level grounding verification (LettuceDetect) for partial hallucinations

**What to adopt/change:** Add a span-level hallucination detector that localizes exactly which parts of an LLM response are unsupported, contradictory, or fabricated — not just a binary "clean/flagged" verdict. Use [LettuceDetect](https://github.com/KRLabsOrg/LettuceDetect) which returns exact character spans with confidence scores and categories (contradiction, numerical, etc.). The encoder model (ModernBERT-based, ~210M params) runs locally and is fast; the generative model (Qwen-2B) emits typed spans in one pass.

**Why it helps this system:** Quote verification catches verbatim hallucinations, but your system also needs to catch partial hallucinations — e.g., a response that is mostly correct but has one fabricated Wine config option or wrong registry path. Span-level detection pinpoints exactly which claims to re-check or discard.

**Source URL:** https://github.com/KRLabsOrg/LettuceDetect

**Effort:** small

---

## 5. Add streaming corruption detection (SIMURG) for mid-generation failures

**What to adopt/change:** Add a streaming integrity monitor that watches the token stream character-by-character and detects decoding corruption (repetition loops, cross-lingual drift, regurgitation, structural breakdown) in real time. [SIMURG](https://github.com/doofzoff/SIMURG) achieves 97.5% stream-level TPR with ~590 chars detection latency, using only numpy (no model, no GPU). It holds the first 350 chars in a buffer, verifies them clean, then aborts mid-stream if corruption is detected — so the user never sees bad tokens.

**Why it helps this system:** When your swarm models or the local Ollama model degrade mid-generation (common with quantized or small models), the output can silently become garbage. SIMURG catches this before the user sees it and triggers a retry. The rule tier works out-of-the-box with zero training; the learned tier adds robustness. Conformal calibration gives a finite-sample guarantee on the false-alarm rate.

**Source URL:** https://github.com/doofzoff/SIMURG

**Effort:** small

---

## 6. Add output-free self-evaluation via Chain-of-Embedding (CoE)

**What to adopt/change:** Add a self-evaluation layer that uses latent space chain-of-embedding to detect hallucinations without any additional LLM calls. [Chain-of-Embedding](https://github.com/Alsace08/Chain-of-Embedding) tracks hidden states during inference and produces a CoE score


## 2026-11-06 03:16 search: Steam Proton compatibility tool macOS NotProton Mullion MetalSharp news
> PARTLY QUEUED (supervisor 2026-11-07): Highball DB already in knowledge/highball-*.md; FEX/Rosetta and backend switching already in game-lab. NEW: Unity windowed default (-screen-fullscreen 0 when UnityPlayer.dll) and IL2CPP robuffer forwarder are not in game-lab.py -> tasks-held/20261107-2015-unity-il2cpp-defaults.md (held while the lab is paused). lsteamclient bridge: large, defer; Kaon steam_dev.cfg force-platform: would touch the user's Steam for native games, REJECTED.
# self-7.md — Windows Game Stack Improvements from macOS Wine Projects

Synthesized from: NotProton, Kaon, Neutron, Highball, MacWineGames.
Format: `- <what to adopt/change> | <why> | <URL> | <effort>`

## Steam Play Integration & lsteamclient

- **Port Proton's lsteamclient to macOS dylib (NotProton/Neutron pattern)** | Both NotProton and Neutron port Valve's Linux lsteamclient to a macOS dylib that loads the x86_64 slice of steamclient.dylib, letting a game's steam_api64.dll talk to the real Steam over a bridge — eliminates the need for a visible Windows Steam client running in CrossOver, which is the single biggest simplification for our stack | https://github.com/shirty445/NotProton | high

- **PE forwarder stubs for DRM compatibility** | Neutron's `src/peforward.py` writes pure PE export forwarders (no code, no .data) under Steam's expected names (steamclient.dll, steamclient64.dll) that forward every export to the real lsteamclient bridge — solves "Application load error 3:0000065432" when DRM wrappers look for a module by literal name | https://github.com/mont127/Neutron | medium

- **Stub steam.exe for Steam presence signals** | Neutron ships a tiny prebuilt `steam_stub.c` that provides the running process the DRM/API checks for — the lsteamclient bridge needs a real process to attach to, and this stub fills that gap without any real Windows binary | https://github.com/mont127/Neutron | small

- **Per-game compatibility tool forcing in Steam UI** | NotProton adds "Force the use of a specific Steam Play compatibility tool" per-game in Steam Properties > Compatibility — lets you pin Dragon's Dogma 2 to a specific Wine/D3DMetal build while leaving native macOS games to their native build | https://github.com/shirty445/NotProton | medium

## Steam Library Management

- **Classify games as macOS vs Windows-only before touching them** | Neutron's `scan` command classifies installed games into native macOS (leave to Steam) vs Windows-only (wire through Wine) — never forces Steam's platform to Windows globally, which would drag native Mac games onto their Windows depots and break them | https://github.com/mont127/Neutron | small

- **Shared library trickery for path alignment** | Kaon connects the macOS Steam client's library to the Windows + CrossOver Steam client's library by creating a temporary sparse disk image, adding it as a second library in Steam Storage, then rewriting its path to point at the CrossOver bottle — aligns paths so the macOS Steam client and Windows Steam client in CrossOver share the same game files | https://github.com/natbro/kaon | medium

- **`@sSteamCmdForcePlatformType windows` in steam_dev.cfg** | Kaon's simplest trick: put `@sSteamCmdForcePlatformType windows` in `~/Library/Application Support/Steam/Steam.AppBundle/Steam/Contents/MacOS/steam_dev.cfg` to make the macOS Steam client offer Install/Play buttons for Windows games — a brute-force but effective way to get Windows depots without full Steam Play | https://github.com/natbro/kaon | small

- **Metadata refresh watcher** | Neutron sets up a watcher that re-applies the macOS launch entry when Steam refreshes an app's metadata (appinfo.vdf update) — the overlay doesn't survive a metadata refresh, so the watcher puts it back automatically | https://github.com/mont127/Neutron | small

## Graphics Backend Strategy

- **Per-game renderer selection from a compatibility database** | Highball's core innovation: every game gets a verified renderer verdict (DXMT, D3DMetal, DXVK, WineD3D) from an open CC0 database at gethighball.com/database — you know what works before you download, and the database is free for anyone to reuse | https://github.com/gauthierpiarrette/highball | medium

- **Open, CC0 compatibility database as the product** | Highball's database tracks verified runs, per-game renderer verdicts, frame rates, and kernel-anti-cheat blocklists with provenance on every claim — separates verified runs from community reports from machine-derived predictions so you always know confidence level | https://github.com/gauthierpiarrette/highball | large

- **SHA-256-pinned upstream engine builds** | Highball assembles engines from pinned, SHA-256-verified upstream builds (Gcenx's Wine, DXMT, Sikarugir runtime) — every patch and build script is public in `spike/`, the artifact is a checksummed GitHub release asset, and patches go upstream (e.g. MoltenVK #2825) — zero trust, full auditability | https://github.com/gauthierpiarrette/highball | medium

- **DXMT hooks in winemac.drv and ntdll (CrossOver 26.3 pattern)** | NotProton's recommended runner uses CrossOver 26.3's Wine 11 with D3DMetal hooks in `winemac.drv` and `ntdll` plus msync — this is the most mature DirectX-to-Metal path available for macOS Wine builds | https://github.com/shirty445/NotProton | small

- **FEX vs Rosetta per-game selection** | NotProton supports both FEX and Rosetta Wine versions, recommending Rosetta as default but letting you pick FEX per-game — useful for testing which backend handles a specific game's GPU behavior better | https://github.com/shirty445/NotProton | small

## Game Auto-Detection & Fix Application

- **Auto-detect game type and apply targeted fixes** | MacWineGames' `play.sh` auto-detects: Direct3D 11 (applies DXVK d3d11.dll + d3d10core.dll), Unity (`UnityPlayer.dll` → launches windowed with `-screen-fullscreen 0`), IL2CPP (`GameAssembly.dll` → adds WinRT robuffer forwarder), OpenXR/VR (disables VR pre-init, backs up original boot.config) — all fixes live inside the game folder, never touching the system | https://github.com/synion/mac-wine-games | medium

- **Unity windowed-launch default** | MacWineGames auto-detects Unity games by presence of `UnityPlayer.dll` and launches with `-screen-fullscreen 0` to avoid the fullscreen crash — a common fix that should be in our baseline config | https://github.com/synion/mac-wine-games | small

- **IL2CPP robuffer forwarder** | MacWineGames auto-detects IL2CPP games by `GameAssemb


## 2026-11-06 03:30 search: ProtonDB API GitHub game fixes database scraping tools
> DEFERRED (supervisor 2026-11-07): game research is paused (lab/PAUSE). protondb lookups already exist in tools/game-lab.py; unofficial mirror protondb.max-p.me noted for the next lab triage. Self-hosting a MongoDB dump / NLP ETL: large, no measured need.
# self-9.md — Ideas to Improve This System

## 1. Adopt the ProtonDB unofficial API (protondb.max-p.me) as a local cache layer | The system already researches games via web — instead of scraping HTML pages on every query, use the structured ProtonDB API (https://protondb.max-p.me/games/<appId>/reports/) to fetch compatibility reports, tiers, and fix suggestions in JSON. This is exactly what protondb-community-api wraps, and the raw endpoints are free and keyless. Caching ProtonDB data for Dragon's Dogma 2 and other pinned games before testing saves research time and gives the swarm structured data to reason about. | https://github.com/trsnaqe/protondb-community-api | small

## 2. Self-host the protondb-community-api code locally with the downloadable MongoDB dump | The repo (https://github.com/trsnaqe/protondb-community-api) provides the full Go source plus a downloadable database dump (Aug 2023) at https://drive.google.com/file/d/1tE8T7TRjxYlZpw2qKaKWv9NneR6m7dP8/view. Running this locally gives the system a searchable, queryable knowledge base of Windows-games-on-Linux compatibility reports — game summaries, tier ratings, and fix notes — all without an account. The system can then query "what fixes worked for DX12 games on Wine" before testing. | https://github.com/trsnaqe/protondb-community-api/blob/main/README.md | medium
REJECTED (oversee 2026-11-19): the lab already reads ProtonDB per game via the keyless summaries API (protondb.com/api/v1/reports/summaries/<id>.json, cited in wiki dragons-dogma-2-part-3); a local Mongo dump/ETL/dashboard adds upkeep with no game-fps gain, and the lab is paused for the user's project.

## 3. Integrate the protondb-scraper-etl NLP pipeline for analyzing ProtonDB reports | The hisyam99 project (https://github.com/hisyam99/protondb-scraper-etl) performs sentiment analysis (VADER), POS tagging, NER, stemming/lemmatization, and N-gram analysis on ProtonDB user reports, then categorizes them into topics (performance, bugs, compatibility). The system could run this pipeline on fresh ProtonDB data to extract structured fix suggestions — e.g., "which DLL overrides most often fix DX12 stuttering" — and feed those findings to the idea panels. This is free, keyless, and uses only open-source NLTK. | https://github.com/hisyam99/protondb-scraper-etl/blob/main/README.md | medium
REJECTED (oversee 2026-11-19): the lab already reads ProtonDB per game via the keyless summaries API (protondb.com/api/v1/reports/summaries/<id>.json, cited in wiki dragons-dogma-2-part-3); a local Mongo dump/ETL/dashboard adds upkeep with no game-fps gain, and the lab is paused for the user's project.

## 4. Use protondb-cli (Rust, keyless) for fast single-game lookups during testing | The hypeedev protondb-cli (https://github.com/hypeedev/protondb-cli) is a lightweight Rust CLI that fetches game summaries, ratings, and Steam Deck compatibility from the ProtonDB API. The system can invoke it inline during testing to quickly check "has anyone reported success getting this game running on Wine/CrossOver?" without a full scrape. Compiles from source with no dependencies. | https://github.com/hypeedev/protondb-cli/blob/main/README.md | small
REJECTED (oversee 2026-11-19): the lab already reads ProtonDB per game via the keyless summaries API (protondb.com/api/v1/reports/summaries/<id>.json, cited in wiki dragons-dogma-2-part-3); a local Mongo dump/ETL/dashboard adds upkeep with no game-fps gain, and the lab is paused for the user's project.

## 5. Adopt the protondb-scraper-etl's caching pattern (temp JSON → SQLite) for the system's own data store | The ETL pipeline stores raw ProtonDB API responses in temp_games.json and temp_reports.json, then transforms and loads into a SQLite database with tables for notes, word_freq, bigram_freq, and trigram_freq. The system should adopt this same pattern: cache raw ProtonDB API responses locally, then build a SQLite DB that the swarm agents can query for compatibility patterns, rather than re-scraping every time. | https://github.com/hisyam99/protondb-scraper-etl/blob/main/README.md | small
REJECTED (oversee 2026-11-19): the lab already reads ProtonDB per game via the keyless summaries API (protondb.com/api/v1/reports/summaries/<id>.json, cited in wiki dragons-dogma-2-part-3); a local Mongo dump/ETL/dashboard adds upkeep with no game-fps gain, and the lab is paused for the user's project.

## 6. Run the protondb-scraper-etl's visualization outputs as a dashboard for pinned-game status | The ETL pipeline generates bar plots, pie charts, word clouds, and scatter plots showing issue distributions, sentiment, and term frequencies. The system can use these visualizations to quickly see at a glance how many ProtonDB reports mention a given issue (e.g., "DXVK", "vulkan", "dll override") for Dragon's Dogma 2, helping prioritize which fixes to test first. | https://github.com/hisyam99/protondb-scraper-etl/blob/main/README.md | small
REJECTED (oversee 2026-11-19): the lab already reads ProtonDB per game via the keyless summaries API (protondb.com/api/v1/reports/summaries/<id>.json, cited in wiki dragons-dogma-2-part-3); a local Mongo dump/ETL/dashboard adds upkeep with no game-fps gain, and the lab is paused for the user's project.

## 2026-11-08 23:55 search: LLM hallucination detection grounding quotes verification cheap
- adopt a grounding instruction that tells the model to answer from what retrieval returned | reduces hallucinations by forcing the model to stay grounded in the retrieved documents | https://github.com/rocketride-org/rocketride-server/pull/2084 | small
- adopt GSAR grounding recovery for the Evidence-Preserving Reducer | reduces hallucinations by recovering 35–55% of rejected receipts | https://github.com/NVlabs/SoL-Pi/issues/96 | medium
- adopt a PRD for a Python-based platform that audits small business websites for Agentic Engine Optimization (AEO) readiness | improves system accuracy by ensuring websites are optimized for AI search responses | https://github.com/jcarlin/aeo-yo/issues/1 | large
- adopt drama detection for YouTube transcripts (Drama Watch v1) | improves system accuracy by detecting and flagging dramatic content in transcripts | https://github.com/chrislacey89/civic-mirror/issues/48 | medium
- adopt author authority guards for argumentative-flow, compression, terminology-normalization, and outlier-sentence-detector | improves system accuracy by ensuring consistent and reliable outputs | https://github.com/seandavi/scriptorium/pull/166 | medium


## 2026-11-09 04:05 search: Wine CrossOver D3DMetal DXMT new release Apple Silicon gaming
- Adopt upstream doitsujin/dxvk via KosmicKrisp alongside DXMT | Adopting upstream doitsujin/dxvk via KosmicKrisp alongside DXMT would enable support for modern DirectX 9, 10, and 11 games on macOS, improving compatibility and performance for a wider range of Windows games. | https://github.com/frankea/Whisky/issues/264 | medium
- Use DXMT for D3D10/D3D11 games | DXMT provides better performance and compatibility for D3D10 and D3D11 games compared to D3DMetal, making it a better choice for running these games on macOS. | https://github.com/NixOS/nixpkgs/pull/519111 | small
- Implement FEX support for CrossOver | Implementing FEX support for CrossOver would allow for better performance and compatibility for running Windows games on Apple Silicon Macs, as FEX is designed to run x86_64 Windows software on ARM64 Apple Silicon. | https://github.com/NotProtonNot/NotProton/issues/3 | medium
- Monitor macOS 28 Rosetta changes and ARM64 Wine runtime watch | Keeping an eye on changes in macOS 28 regarding Rosetta and ARM64 Wine runtime would help in ensuring compatibility and performance of Windows games running on macOS. | https://github.com/noosxe/gogo/issues/81 | large


## 2026-11-11 14:20 search: new free LLM API providers no signup no API key keyless OpenAI-compatible
- Add Ashna, Atria, GapGPT and Hooshyar API-key providers (incl. Iran regional coverage) | Add new providers to freellmpool | https://github.com/cheaper-inference/OmniRoute/pull/14308 | small
- Add free OpenAI-compatible providers (extra-providers.json) | Expand provider list for more options | https://github.com/sudtanj/zilong-router/pull/12 | small
- freellmpool — keyless-capable OpenAI-compatible LLM API gateway | Keyless gateway for better load balancing | https://0xzr.github.io/freellmpool/ | medium
- Free LLM API, No Key: Models You Can curl Right Now | Directly accessible models for quick testing | https://blockrun.ai/signal/free-llm-api-no-key-models-you-can-curl | small
- Awesome Free LLM APIs Reference - OpenTools | Comprehensive list of free LLM APIs | https://opentools.ai/resources/awesome-free-llm-apis | small
- Free-LLM — Open Directory of Free AI & LLM APIs | Directory of free LLM APIs for exploration | https://github.com/nejib1/Free-LLM | small


## 2026-11-12 02:39 search: multi-agent LLM swarm orchestration techniques verify answers majority vote
The content of the self-3.md document


## 2026-11-12 06:49 search: LLM hallucination detection grounding quotes verification cheap
- Implement grounding and verification for LLMs | Reduces hallucinations and improves accuracy | https://nalar.dev/reduce-llm-hallucinations-with-grounding-and-verification/ | medium
- Use source-based AI answers | Provides more accurate and reliable information | https://parallel.ai/learn/grounding-llm | small
- Detect hallucinations using techniques such as fact-checking and source evaluation | Improves the reliability of LLM responses | https://www.callmissed.com/blog/hallucination-detection-techniques | large


## 2026-11-12 20:29 search: Steam Proton compatibility tool macOS NotProton Mullion MetalSharp news
- NotProton updates | keep NotProton up to date | https://github.com/NotProtonNot/NotProton/releases | small
- MetalSharp updates | keep MetalSharp up to date | https://metalsharpmac.com/ | small
- NotProton and Bridgeplay | improve compatibility with Windows Steam games | https://kocys.com/article/notproton-bridgeplay-windows-games-on-macos | medium
- NotProton and Mullion | improve compatibility with Windows Steam games | https://www.ithinkdiff.com/notproton-steam-play-macos/ | medium

REJECTED (oversee 2026-11-13): blockrun.ai keyless API - every requested model is served by nemotron-3-nano-30b; provider-check 2/3 in 110.5 s (knowledge/oversee-findings-nov13-0720.md).
REJECTED (oversee 2026-11-13): 2026-11-12 grounding/hallucination articles and NotProton/MetalSharp news links - generic, nothing concrete to test; fanout grounding already does quote verification.


## 2026-11-13 08:50 search: new free LLM API providers no signup no API key keyless OpenAI-compatible
- Add OpenAlex and arXiv search to find new keyless LLM providers | Expands discovery of new models without manual search | https://github.com/yuvve/yeda/issues/388 | medium
- Integrate Ashna, Atria, GapGPT, and Hooshyar providers | Adds new regional and open-source LLM options | https://github.com/cheaper-inference/OmniRoute/pull/14308 | small
- Implement Bring Your Own Key (BYOK) for user-specific API keys | Allows flexible integration of user-provided models | https://github.com/edspencer/bragdoc-ai/issues/405 | medium
- Add free OpenAI-compatible providers from extra-providers.json | Increases the pool of available keyless models | https://github.com/sudtanj/zilong-router/pull/12 | small
- Monitor OmniRoute PRs and issues for new provider candidates | Keeps the system updated with the latest LLM providers | https://github.com/bloodf/durindoor/issues/1073 | large

  - REJECTED (oversee 2026-11-15): generic/issue-tracker links, no concrete keyless endpoint; BYOK and regional providers need accounts; extra-providers.json hunt already runs (provider-check.py).

## 2026-11-13 12:51 search: freellmpool new providers release notes
- Add Requesty free models provider | Adds more free models to the pool | https://github.com/0xzr/freellmpool/pull/134 | small
- Fix refresh provider catalog and harden proxy compatibility | Ensures the provider catalog is up-to-date and improves proxy stability | https://github.com/0xzr/freellmpool/pull/116 | small
- Add frontier free providers and AA-calibrated routing | Adds new free providers and improves routing for better performance | https://github.com/0xzr/freellmpool/pull/80 | medium
- Fix refresh catalog and add JSON model output | Enhances catalog refresh and adds JSON model output for better integration | https://github.com/0xzr/freellmpool/pull/96 | small

  - REJECTED (oversee 2026-11-15): Requesty already live via the user's key (2026-11-13); catalog/routing PRs are upstream freellmpool internals, picked up on the next `uv tool upgrade` (providers.toml backups exist).

## 2026-11-14 05:09 search: Wine CrossOver D3DMetal DXMT new release Apple Silicon gaming
- Adopt the latest ARM64 Wine runtime for better compatibility with macOS 28 Rosetta changes | Ensures better performance and compatibility with newer macOS updates | https://github.com/noosxe/gogo/issues/81 | medium
- Integrate upstream doitsujin/dxvk via KosmicKrisp alongside DXMT | Improves Direct3D 10/11 support and performance | https://github.com/frankea/Whisky/issues/264 | medium
- Monitor Steam Play macOS support developments | Potential improvements in gaming performance and compatibility | https://github.com/ValveSoftware/Proton/issues/1344 | small
- Investigate and fix issues with D3DM initialization | Ensures better compatibility with games that require D3DM | https://github.com/NotProtonNot/NotProton/issues/3 | small
- Update dxmt to version 0.80 | Improves Direct3D 10/11 support and performance | https://github.com/NixOS/nixpkgs/pull/519111 | medium
  - REJECTED for now (oversee 2026-11-15): lab paused for the user's Triptych project; DXMT/Wine runtime releases are tracked in WATCH.md, no game to test them on until the lab restarts.


## 2026-11-17 03:09 search: agentic coding loop self-improving agent techniques reflection
- Adaptive reflection cycles | Improves system performance by regularly evaluating and refining processes | https://github.com/chrono-meta/forge-harness/issues/102 | medium
- Multi-agent collaboration frameworks | Enhances coordination and efficiency among multiple agents | https://github.com/chen742/Awesome_multi-agent-system/issues/4 | large
- Research-integrated continuous improvement | Ensures the system stays updated with the latest research and technologies | https://github.com/dddd2024/Nerelan/issues/612 | large
- DSPy for self-improving pipelines | Compiles declarative language model calls into self-improving pipelines, enhancing system adaptability | https://github.com/jjakimoto/research-issues/issues/1954 | medium
- Agentic AI principles | Provides a framework for building more autonomous and efficient AI systems | https://agentic.ai/what-is-agentic-ai | small
- Agentic AI explained | Offers insights into the principles and applications of agentic AI, useful for system improvement | https://mitsloan.mit.edu/ideas-made-to-matter/agentic-ai-explained | small
  - REJECTED (oversee 2026-11-17): generic agentic-AI/reflection items with no concrete change to test (issue links are unrelated repos' trackers); nothing to measure.


## 2026-11-17 11:57 search: new free LLM API providers no signup no API key keyless OpenAI-compatible (recovered by oversee from self-0.md 11:57; dropped by the schema filter)
- Add AI Horde as a keyless OpenAI-compatible route in freellmpool: its front-end accepts anonymous requests (lowest priority, no fixed cap, no account/key/payment) serving Gemma 4 E4B IT, Qwen3 4B, Llama 3.2 1B, L3 8B Stheno — a free always-on fallback lane for the swarm when keyless providers rate-limit | https://github.com/nejib1/Free-LLM | small
- Add OpenCode Free as a keyless route: the zilong-router PR documents OpenCode Free as a noAuth keyless endpoint (same path as OVHcloud), giving the swarm another no-account/no-key OpenAI-compatible lane | https://github.com/sudtanj/zilong-router/pull/12 | small
- Enrich the existing keyless OVHcloud route with concrete model IDs it serves anonymously (gpt-oss-120b, qwen3.6-35b-a3b, DeepSeek-V4.1-Flash, laguna-xs-2.1, 2 req/min per IP per model, OpenAI-compatible at oai.endpoints.kepler.ai.cloud.ovh.net/v1, verified live with no auth header) so the pool can target specific large free models instead of guessing | https://oai.endpoints.kepler.ai.cloud.ovh.net/v1/models | small
- Add the free-LLM directory repos (open-free-llm-api/awesome-free-llm-apis, nejib1/Free-LLM, Chibbit-99/freetoken) to a periodic scan that diffs their provider lists for newly-added keyless/noAuth endpoints, so the swarm auto-discovers new no-account lanes instead of relying on a static list | https://github.com/open-free-llm-api/awesome-freellm-apis | medium
- When picking keyless routes for the swarm, prefer providers that do NOT block datacenter/VPN IPs: the OpenRouter 2026 comparison notes many free tiers aggressively block datacenter ranges, so probe each candidate from this box and drop any that 403 the host's IP, keeping only reachable keyless lanes | https://openrouter.ai/blog/tutorials/free-llm-apis-compared/ | small
- Use freetoken's per-provider throughput (TPS) and per-provider free-token-allowance figures (e.g. GPT-OSS 20B ~780 tok/s on Groq, 240 on Cloudflare; Inception/Mercury ~1000 tok/s) as static priors to seed freellmpool's latency-aware routing before live benchmarks fill them in | https://github.com/Chibbit-99/freetoken/pull/3 | medium

APPLIED: OVHcloud model IDs (row 3) - GET /v1/models listed 7 chat models the pool lacked; all answered 17*23=391 via the proxy; added to providers.toml, 4 retired ones disabled; ovh_sync() in provider-check.py now diffs daily (oversee 2026-11-17 15:40).
APPLIED (partly): scan for new keyless endpoints (row 4) - done for OVH via ovh_sync(); directory-repo diffing not built (provider_hunt already searches every 2 h).
REJECTED: AI Horde (row 1) - anonymous queue-based service, not OpenAI-compatible, minutes of latency; not useful for swarm jobs.
REJECTED: OpenCode Free (row 2) - OpenCode Zen free models are allowed only inside the OpenCode app (see free-llm-keyed-providers memory).
REJECTED: datacenter-IP probe (row 5) - this is a home Mac, not a datacenter IP; provider-check already tests every route live.
REJECTED: freetoken TPS priors (row 6) - the pool measures latency live (route_health ewma); static priors add nothing.


## 2026-11-17 16:37 search: freellmpool new providers release notes
- Upgrade the freellmpool proxy to 0.13.0 (latest on GitHub + PyPI) to get the connection-slot rollover fix that eliminates spurious 503s at the proxy's 128-connection hard cap (soak: 2,400 requests at concurrency 128, zero failures) — the swarm runs parallel lanes, so this prevents false route failures under load | https://github.com/0xzr/freellmpool/pull/116 | small
- Upgrade to 0.13.0 for the required `created` Unix timestamp in non-streaming OpenAI-compatible chat responses, which fixes strict OpenAI clients (e.g. the web-research agent's LLM-extraction/SDK callers) that reject responses missing it | https://github.com/0xzr/freellmpool/pull/116 | small
- Wire the local Ollama model (agent-fast) into the pool with `freellmpool local discover` then `freellmpool local import --name ollama --yes`: discovery is read-only (no LAN/process scan, no credential) and import keeps it pin-only (auto=false) out of auto-routing — a keyless local lane that satisfies the no-account/no-key constraint | https://github.com/0xzr/freellmpool | small
- Use `freellmpool models --json` (0.13.0, PR #96) so the runner queries the enabled/configured model set as a stable machine-readable array instead of parsing human-readable table text | https://github.com/0xzr/freellmpool/pull/96 | small
- Call `freellmpool capacity status --target 5` and `freellmpool providers health` before dispatching swarm work: health sends one tiny request per provider and reports latency/failure, so the swarm skips dead or rate-limited routes instead of hitting them | https://github.com/0xzr/freellmpool/blob/main/docs/CAPACITY.md | small
- Add `freellmpool doctor` to the runner's pre-flight: it is a local, no-network diagnostic that exits non-zero on malformed TOML / wrong config table types / catalog validation failures, catching config breakage before a lane fails mid-task | https://github.com/0xzr/freellmpool/blob/main/docs/CAPACITY.md | small
- Run `freellmpool catalog sync` then `freellmpool catalog status` periodically: it downloads a sanitized public provider list into the local cache WITHOUT modifying providers.toml or adding routes to auto-routing, so the swarm can discover newly-added keyless lanes without trusting unvetted auto-imports | https://github.com/0xzr/freellmpool/blob/main/docs/CAPACITY.md | medium
- Install the Metaswarm profile (`freellmpool profile install metaswarm` / `freellmpool init --yes --agent metaswarm --tailnet`): it mirrors this system's posture — one free/cheap worker lane + one larger reviewer lane + explicit paid escalation — so the Claude-runner + free-swarm + local-Ollama design maps onto a supported config | https://github.com/0xzr/freellmpool | medium
- Enable AA-calibrated capability routing (bundled capability_scores.json, PR #80) so the pool routes harder tasks to higher-capability models and easy tasks to cheap ones, improving task-to-model fit across the swarm | https://github.com/0xzr/freellmpool/pull/80 | medium
- Seed latency-aware routing with `freellmpool benchmark` before long sessions and set FREELLMPOOL_ROUTING=fast so the swarm prefers the lowest-latency provider, cutting wall-clock on parallel lanes | https://github.com/0xzr/freellmpool | small
- Expose the pool as an MCP server (`freellmpool mcp`) so the local tool-using web-research agent can call it as an MCP tool instead of bespoke HTTP | https://github.com/0xzr/freellmpool | small
- Point Claude-style agents at the pool via the experimental Anthropic-compatible bridge (ANTHROPIC_BASE_URL=http://localhost:8080, ANTHROPIC_AUTH_TOKEN=dummy, ANTHROPIC_MODEL=auto, CLAUDE_CODE_ENABLE_GATEWAY_MODEL_DISCOVERY=1) so the runner and swarm run against pooled free tiers without changing their code | https://github.com/0xzr/freellmpool | small
- Keep the keyless providers (Pollinations, OVHcloud, Kilo Gateway, plus LLM7 key-optional) as the no-account backbone: they are the only pool members that satisfy the "no account/key/payment" constraint, and a fresh install can answer without signup when one is up | https://0xzr.github.io/freellmpool/ | small
- Provision the proxy with `uvx freellmpool` for one-command, reproducible bring-up (~19s to first free reply on a clean Python 3.12 env, no keys when a keyless route is up) | https://github.com/0xzr/freellmpool | small
- Keep Vercel AI Gateway and Requesty disabled: both are keyed/priced (Vercel needs a $5/mo credit + FREELLMPOOL_ENABLE_VERCEL opt-in; Requesty needs REQUESTY_API_KEY), so they violate the no-account/no-key constraint — only enable if a key is already owned | https://github.com/0xzr/freellmpool/pull/134 | small
- Bind the proxy to loopback and require a bearer key only if ever exposed (default is loopback), and treat it as no privacy layer since prompts go to the chosen upstream provider — keep it local/single-user as designed | https://liminalfinds.com/articles/freellmpool-one-local-faucet | small
- Rely on the pool's built-in routing behavior for the swarm: it defaults to least-used-first, cools down after 429s, and in quality mode reserves stronger free models for harder prompts (daily counters reset UTC midnight) — so per-lane load spreads across free tiers automatically | https://0xzr.github.io/freellmpool/ | small
- Pin the free embeddings and audio-transcription (Whisper) routes that 0.13.0 catalogues so the web-research agent can offload embedding/transcription subtasks to free tiers through the same OpenAI-compatible endpoint | https://0xzr.github.io/freellmpool/ | small


REJECTED (oversee 2026-11-17 21:30): freellmpool 0.13.0 upgrade/created-timestamp/models --json - already installed (`freellmpool --version` = 0.13.0 = PyPI latest). Profiles, capability routing, Anthropic bridge, catalog sync, embeddings: no concrete gap; the proxy already does latency routing and runs on loopback; local Ollama stays outside the pool on purpose (PAUSE-LOCAL and game-run unloads are enforced in llm.py, not the pool).

## 2026-11-17 21:01 search: best small local LLM for Apple Silicon M1 Max Ollama MLX tool calling speed
- Install `swap-guard` as a launchd agent (auto-`sudo purge` when stale swap > 1 GB) — macOS does not reclaim swap after a model unloads, and stale swap costs 28–31% tok/s on small models even with 40 GB free RAM; `agent-fast` is a small model so it is hit hardest, and the watchdog only purges when no model is actively generating | https://j3n0v4.github.io/apple-silicon-llm-guide/workarounds/swap-impact/ | small
- Set `OLLAMA_KEEP_ALIVE=0s` so the model unloads immediately after each verify job instead of staying resident 5 min (during which macOS pages part of it to disk and contaminates the next run's memory) — directly reduces the swap tax on the burst-and-unload pattern the local lane already uses | https://j3n0v4.github.io/apple-silicon-llm-guide/workarounds/swap-impact/ | small
- Run `sudo purge` (or `asimon clean --stop-ollama`) before each benchmark/verify batch to get a clean baseline — a single purge before a test run eliminates the ~30% swap tax that otherwise skews `tok_s` and `score` measurements in `model-bench.json` | https://j3n0v4.github.io/apple-silicon-llm-guide/workarounds/swap-impact/ | small
- Upgrade Ollama to v0.40+ so the MLX engine is the default on Apple Silicon — MLX gives 1.6–2x faster prompt processing and token generation vs the old Metal backend, and the local lane is the system's keyless fast route | https://andrew.ooo/posts/ollama-mlx-apple-silicon-review/ | small
- Switch the local model to an NVFP4 build (e.g. `gemma4:e4b-nvfp4`) instead of a GGUF q4_K_M — NVFP4 roughly halves the quality loss of 4-bit quantization vs unquantized bf16 and generates ~20% faster, so verify jobs get better quality at the same speed | https://ollama.com/blog/mlx-performance | small
- Pick `gemma4:e4b-nvfp4` as the default local verify model — 60.4 tok/s, 8/10 quality, only 9.3 GB RAM, supports single + parallel tool calls and `tool_choice:required`, the right fit for a small fast local lane on M1 Max 64 GB | https://j3n0v4.github.io/apple-silicon-llm-guide/benchmarks/tool-calling/ | small
- For the harder reasoning/contract tasks, route to `qwen3-coder:30b` (55.7 tok/s, 10/10 quality, best parallel + `tool_choice:required` tool calling) rather than the small model — gives the swarm a local high-quality lane that still fits in 64 GB | https://j3n0v4.github.io/apple-silicon-llm-guide/benchmarks/tool-calling/ | medium
- Enable Ollama's new snapshot/prefix-caching system for agent workflows — every tool call resends the whole transcript, so caching shared prefixes (system prompt, tool defs, ingested files) avoids reprocessing tens of thousands of tokens per task, cutting latency on the swarm's multi-request jobs | https://ollama.com/blog/mlx-performance | medium
- Enable MTP (multi-token-prediction) speculative decoding for Gemma 4 / Qwen 3.5 — Ollama reports up to ~90% faster with coding agents (Aider polyglot benchmark), a big win for the local lane's token generation | https://andrew.ooo/posts/ollama-mlx-apple-silicon-review/ | medium
- Do NOT use `deepseek-r1:14b` for tool-calling verify jobs — it cannot do parallel tool calls or `tool_choice:required` and its thinking tokens leak malformed JSON into the call; route reasoning to it but keep tool calls on `gemma4:e4b-nvfp4` / `qwen3-coder:30b` | https://j3n0v4.github.io/apple-silicon-llm-guide/benchmarks/tool-calling/ | small
- Set `OLLAMA_CONTEXT_LENGTH` explicitly (default is only 2048) to the size the job needs, but do not request 128K unless required — longer context means a larger KV cache and more memory pressure on 64 GB, and the context-length footgun silently slows the model | https://willitrunai.com/blog/mlx-vs-ollama-apple-silicon-benchmarks | small
- For maximum raw local throughput use `oMLX`/`mlx-lm` directly instead of Ollama — MLX is 15–30% faster and ~10% less memory than Ollama's wrapper, so the swarm's most latency-sensitive local lane can bypass the Go wrapper overhead | https://willitrunai.com/blog/mlx-vs-ollama-apple-silicon-benchmarks | medium
- Use `qwen3.6:35b-a3b-nvfp4` as the MoE sweet spot (54.3 tok/s, 9/10 quality, only 3B active params, ~22 GB) when a larger local model is needed without filling RAM — efficient enough to co-reside with the small verify model on 64 GB | https://j3n0v4.github.io/apple-silicon-llm-guide/ | medium
- Detect swap impact live with `sysctl vm.swapusage` and `memory_pressure` (alert when pressure 30%+ / state WK) so the runner can stop a degraded local lane before it produces bad verify scores | https://j3n0v4.github.io/apple-silicon-llm-guide/workarounds/swap-impact/ | small
REJECTED (oversee 2026-11-17 21:30): Ollama >= 0.40 MLX engine + NVFP4 local model - already in place (ollama 0.40.14; agent-fast = qwen3.5-family 27.8B nvfp4). sudo purge / swap-guard - needs the user's password, not allowed unattended. OLLAMA_KEEP_ALIVE=0 - the local worker reuses the model all day; reloading 18 GB per job costs more than swap. gemma4:e4b / qwen3-coder:30b as extra lanes - not tested here; model-bench.py is the place if the local lane ever lags.


## 2026-11-18 01:26 search: multi-agent LLM swarm orchestration techniques verify answers majority vote
- Implementing a majority vote system among LLMs | Improves the accuracy of answers by verifying them across multiple models | https://github.com/chen742/Awesome_multi-agent-system/issues/2 | medium
- Utilizing a graph engineering approach for self-improving AI | Enhances the system's ability to adapt and learn from its interactions | https://www.chengjianglong.com/ml/R-Prompt_Context_Harness_Graph_Engineering_SOTA_Updated.html | large


## 2026-11-19 09:11 search: multi-agent LLM swarm orchestration techniques verify answers majority vote
- Adopt a multi-agent system where each agent specializes in a specific task | Improves efficiency and accuracy by leveraging the strengths of each agent | https://getmulti.ai/ | medium
- Implement a voting mechanism for answer verification | Ensures accuracy and reliability of the information provided by the agents | https://github.com/chrono-meta/forge-harness/issues/102 | small
- Use a majority vote system for decision-making | Enhances the reliability of the system's decisions by reducing the impact of individual biases | https://github.com/chrono-meta/forge-harness/issues/102 | medium
- Integrate a diverse set of models | Increases the robustness and versatility of the system by incorporating different perspectives and capabilities | https://getmulti.ai/ | large
- Adopt a dynamic workflow system | Allows the system to adapt to different tasks and improve efficiency by automatically selecting the best model for each task | https://getmulti.ai/ | medium
- Implement a context engineering approach | Improves the system's ability to handle long-horizon tasks by managing context effectively | https://github.com/chrono-meta/forge-harness/issues/102 | small
- Use a hierarchical memory architecture | Enhances the system's ability to retain and retrieve relevant information over time | https://github.com/chrono-meta/forge-harness/issues/102 | medium
- Adopt a self-improving harness loop | Enables the system to continuously improve its performance by learning from its execution traces | https://github.com/chrono-meta/forge-harness/issues/102 | large
- Implement a trace-conditioned skill revision system | Improves the system's ability to refine and enhance its skills based on execution traces | https://github.com/chen742/Awesome_multi-agent-system/issues/2 | medium
- Use a majority vote system for answer verification | Ensures the accuracy and reliability of the information provided by the agents | https://github.com/chrono-meta/forge-harness/issues/102 | medium
- Integrate a diverse set of models | Increases the robustness and versatility of the system by incorporating different perspectives and capabilities | https://getmulti.ai/ | large
- Adopt a dynamic workflow system | Allows the system to adapt to different tasks and improve efficiency by automatically selecting the best model for each task | https://getmulti.ai/ | medium
- Implement a context engineering approach | Improves the system's ability to handle long-horizon tasks by managing context effectively | https://github.com/chrono-meta/forge-harness/issues/102 | small
- Use a hierarchical memory architecture | Enhances the system's ability to retain and retrieve relevant information over time | https://github.com/chrono-meta/forge-harness/issues/102 | medium
- Adopt a self-improving harness loop | Enables the system to continuously improve its performance by learning from its execution traces | https://github.com/chrono-meta/forge-harness/issues/102 | large
- Implement a trace-conditioned skill revision system | Improves the system's ability to refine and enhance its skills based on execution traces | https://github.com/chen742/Awesome_multi-agent-system/issues/2 | medium

REJECTED (2026-11-19 oversee): 11-18 01:26 and 11-19 09:11 rounds (majority vote, specialised agents, diverse models, dynamic workflow, context engineering, hierarchical memory, self-improving harness, trace skill revision) - generic, no concrete change; already in place as fanout.py two-model grounding, swarm_roles epsilon-greedy A/B, knowledge wiki, model-score ranking. Rows were 50% verbatim repeats; swarm.py now drops repeat rows before writing.


## 2026-11-20 09:05 search: automated game compatibility testing Wine Proton CI screenshots fps
- Adopt the complete 22-export DirectDraw proxy from CrimsonSkiesFix PR #23 to enable native Windows HAL and allow Windows-only games to run via Wine/CrossOver on Mac. | This resolves the core incompatibility that blocks Windows games from initializing video on macOS, as shown by Halo Infinite and CrimsonSkiesFix diagnostics. | https://github.com/legluondunet/CrimsonSkiesFix/pull/23 | medium
- Update NVIDIA drivers to version 615.71.09 (or newer) to fix performance halving and crashes in games like Halo Infinite. | The driver update resolved access violations and restored performance to match Windows benchmarks, directly improving game compatibility and FPS on M1 Max via Wine. | https://github.com/ValveSoftware/Proton/issues/5030 | small
- Set VKD3D_CONFIG=descriptor_heap when running Halo Infinite via Wine to prevent GPU hangs and reduce FPS loss. | Using the correct configuration avoids GPU hangs (Xid 109) and halves FPS, aligning performance with benchmark expectations. | https://github.com/ValveSoftware/Proton/issues/5030 | small
- Enforce consistent benchmark settings (same resolution, preset, upscaler) when comparing FPS across systems to ensure fair performance measurement. | The user defines "runs perfectly" as matching benchmark FPS at same settings; mismatched settings invalidate comparisons and hinder optimization. | https://github.com/ValveSoftware/Proton/issues/5030 (comment about benchmark settings) | small
- Implement DPI-aware initialization handling (e.g., proper high-DPI scaling) to prevent "Failed to initialize video" on Windows 11, as seen in CrimsonSkiesFix issue #22. | Correct DPI handling avoids early video init failures caused by logical/physical resolution mismatches, enabling games to start on Windows 11 and thus on macOS via Wine/CrossOver. | https://github.com/legluondunet/CrimsonSkiesFix/issues/22 | medium
REJECTED (oversee 2026-11-20 09:10): NVIDIA 615.71 driver update (Linux/NVIDIA only, nothing to do on an M1 Max); "enforce same benchmark settings" (already a user rule + RULES.md); CrimsonSkiesFix DirectDraw proxy and DPI init (one game's fix, not a system change; belongs in GAME-COMPAT if that game is ever tested). VKD3D_CONFIG=descriptor_heap: Linux/NVIDIA GPU-hang workaround for Halo Infinite; note only, for a vkd3d-proton lane test when the lab resumes. Round itself proves la-cloud works again after the retry wrapper (first non-empty round since 11-19 09:11).


## 2026-11-20 21:17 search: ProtonDB API GitHub game fixes database scraping tools
- Adopt ProtonDB public API endpoint `https://www.protondb.com/api/v1/reports/summaries/{appId}.json` for automated game compatibility lookups | Provides tier (borked/bronze/silver/gold/platinum/pending), confidence, score, total reports, and trending tier without authentication; enables pre-filtering games before testing | https://www.protondb.com/api/v1/reports/summaries/1245620.json | small
- Integrate ProtonDB Gateway analysis API (`https://protondb.schelstraete.org/api/v1/analysis/{appId}?user_gpu_vendor=amd&user_proton_version=10`) for per-game working status, confidence scoring, trend direction, freshness, and warnings | Gives actionable "working/not working/unknown" verdict with confidence level and trend, tailored to AMD GPU + Proton 10 (close to M1 Max via DXMT/MoltenVK); helps prioritize games that currently work | https://github.com/bschelst/protondb-decky/blob/main/src/actions/gateway.ts | small
- Scrape ProtonDB Gateway reports history API (`/api/v1/reports/history/{appId}`) for monthly positive/negative report trends over 5 years | Detects regressions (game updates breaking compatibility) and long-term stability; avoids wasting time on recently-broken games | https://github.com/bschelst/protondb-decky/blob/main/types/gateway.ts | small
- Scrape ProtonDB Gateway settings tips API (`/api/v1/reports/settings/{appId}`) for launch options/environment variables from positive community reports (min 2 reports each) | Auto-discovers working `PROTON_*`, `DXVK_*`, `VKD3D_*`, `WINE_*` env vars per game; feeds directly into NotProton/CrossOver overlay config | https://github.com/bschelst/protondb-decky/blob/main/types/gateway.ts | small
- Scrape ProtonDB Gateway Proton versions API (`/api/v1/reports/versions/{appId}`) for per-Proton-version success rates | Identifies which Proton/Wine version works best for each game; maps to choosing Wine-GE, Proton-GE, or CrossOver engine version in the lab | https://github.com/bschelst/protondb-decky/blob/main/types/gateway.ts | small
- Cache ProtonDB API responses locally (SQLite/JSON) with TTL (e.g., 24h for summaries, 7d for analysis) to avoid rate limits and speed up repeated lookups | The protondb-decky plugin uses IndexedDB caching with staleness check; same pattern prevents hammering APIs during batch game scans | https://github.com/OMGDuke/protondb-decky/blob/main/src/hooks/useBadgeData.ts | small
- Add ProtonDB tier + Gateway working-status as metadata to the game queue (knowledge/wiki) so the runner can sort/skip: prioritize "working" + high-confidence games, defer "not_working" or "unknown" | Turns community data into scheduling intelligence; aligns with priority 2 (Windows-only games that don't run at all) by surfacing likely-runnable titles first | https://protondb.schelstraete.org/ | medium
- Export ProtonDB Gateway's "playability declined" list (games that recently broke) as a watchlist to re-test automatically when Proton/Wine/DXMT updates | Catches regressions early; the gateway already tracks this — mirror it locally and trigger re-runs on toolchain updates | https://protondb.schelstraete.org/ | medium
- Use Steam Store API (`https://store.steampowered.com/api/appdetails/?appids={appId}`) to detect native Linux/macOS builds and skip Wine testing for those | Avoids wasting lab slots on games that already run natively; the protondb-decky plugin does this for `linuxSupport` flag | https://github.com/OMGDuke/protondb-decky/blob/main/src/actions/protondb.ts | small
- Build a local "game fix database" (JSON/SQLite) merging: ProtonDB tier, Gateway analysis, settings tips, version breakdown, and our own test results — keyed by Steam AppID | Single source of truth for the runner; enables "what worked for others" lookup before trying new backends/DLL overrides; persists across lab sessions | https://github.com/bschelst/protondb-decky/blob/main/src/actions/gateway.ts | medium
REJECTED (oversee 2026-11-20 22:05): ProtonDB summaries API already used (swarm.py -> lab/protondb-tiers.json, game-lab ranking). ProtonDB Gateway (protondb.schelstraete.org) analysis/settings/versions/history all return HTTP 401 Unauthorized (tested curl 1245620): needs a key, not allowed. Steam appdetails native-build skip: already in game-lab.py (platforms). Local cache/fix-DB: lab/compat-db.json + protondb-tiers.json already cover it.


## 2026-11-21 05:22 search: multi-agent LLM swarm orchestration techniques verify answers majority vote
- Add deterministic contract-based handoff validation (Maat-style) between swarm agents | Prevents error propagation across agent handoffs; measured +7.7% to +29.1% rubric score in 5/6 workflows, 17-53% cost reduction where halts occur early | https://arxiv.org/abs/2609.34017 | medium
- Implement Conditional Progressive Pruning (CPP) for multi-agent debate verification | First MAD framework to fully outperform consistency baselines under strict cost limits; outperforms all existing MAD frameworks on dominated benchmarks | https://arxiv.org/abs/2609.33974 | medium
- Adopt 8-probe pre-debate screen to predict collapse risk in swarm verification | Unadjusted family-level association with conditional-collapse risk: Spearman ρ = 0.893 (p = 0.0123); localizes many collapses to first debate round | https://arxiv.org/abs/2609.35279 | small
- Add task-DAG-based topology routing to agent-composer (AdaptOrch) | Dynamic selection among parallel/sequential/hierarchical/hybrid topologies yields 12-23% improvement over static single-topology baselines with identical models | https://arxiv.org/abs/2602.16873 | medium
- Implement Self-Harness three-stage loop (Weakness Mining → Harness Proposal → Proposal Validation) for autonomous harness improvement | Up to 132% relative gains on Terminal-Bench-2.0, SWE-bench Verified, AppWorld across 9 model-benchmark combinations | https://arxiv.org/abs/2606.09498 | large
- Prune agent context to last 5 tool calls + automated summarization in swarm workers | 91.6% task completion at 553K tokens vs 71% at 1.48M tokens (63.9% reduction); validates context-doctor approach | https://arxiv.org/abs/2606.10209 | small
- Add failure-class taxonomy and bounded recovery for orchestration failures (Self-Healing Orchestrators) | Classifies tool timeouts, malformed args, stale context, retry loops, unverified intermediates; maps each to targeted recovery with trajectory verification | https://github.com/chrono-meta/forge-harness/issues/102 | medium
- Adopt Planner/Generator/Evaluator three-agent harness pattern for complex tasks | Without Evaluator: 20 min/$9/broken; with full P→G→E loop: 6 h/$200/functionally correct; sprint contracts = Done-When definitions | https://github.com/chrono-meta/forge-harness/issues/102 | medium
- Add cross-evaluator/shared-state concurrency guards and delegation ancestry tracking (AXIOM-MESH RT-CONC-011, RT-DELEG-016) | Prevents compromised-child grafting and shared-state corruption; validated via executable negative fixtures | https://github.com/Zoverions/AXIOM-MESH/issues/1575 | medium
- Implement contestability bindings for authorized swarm actions (draft-pinto-agent-authz-contestability-01) | Cryptographically commits authorization to versioned contestation path; prevents post-effect forum/URL substitution | https://github.com/Zoverions/AXIOM-MESH/issues/1575 | medium
- Add A2ABreak-inspired negative fixtures: context ownership binding, multi-hop identity preservation, capability attestation requirement | 11 protocol-level A2A vulnerabilities under full-compliance threat model; context injection, credential harvesting, self-asserted skills | https://github.com/Zoverions/AXIOM-MESH/issues/1575 | medium
- Adopt Waggle's anonymous local law for swarm coordination without fixed roles | Shared policy over bounded local views retains 96% oracle quality, transfers without retraining, adapts to population changes | https://arxiv.org/abs/2609.34136 | large
- Add cache-aware context ordering (TokenPilot) for multi-turn swarm loops with shared KV context | Exploits KV-cache reuse across agent turns to reduce inference cost without accuracy loss; complements summarization | https://github.com/chrono-meta/forge-harness/issues/102 | small
- Add state-degradation detection to harness-doctor L3 (session state drift across turns) | Enterprise survey: 65% of AI failures = Harness Defects (Context Drift, Schema Misalignment, State Degradation) | https://github.com/chrono-meta/forge-harness/issues/102 | small
- Surface AdaptOrch DAG topology taxonomy as decision aid in agent-composer when dispatching 2+ agents | Routing by dependency graph shape (parallel/sequential/hierarchical/hybrid) outperforms "tasks independent?" heuristics | https://arxiv.org/abs/2602.16873 | small
- Add MCP tool response verbosity as explicit detection signal in context-doctor | Enterprise finding: verbose MCP responses cause context overflow and stale-state errors; quality over quantity validated | https://github.com/chrono-meta/forge-harness/issues/102 | small


## 2026-11-21 09:25 search: freellmpool new providers release notes
- Add Requesty provider with 5 zero-priced models (nvidia/nemotron-3-super-120b-a12b, nvidia/nemotron-3-ultra-550b-a55b, google/gemma-4-31b-it, nvidia/muse-glimmer-30b, nvidia/nemotron-3-nano-omni-30b-a3b-reasoning) | Expands the keyless free model pool for the swarm; 200 req/day/account, no card needed; models vetted via 3 repeat live calls | https://github.com/0xzr/freellmpool/pull/134 | small
- Add Morph and Vercel AI Gateway as new frontier free-tier providers with conservative per-model quota hints | Adds 2 more free providers (Morph: 3 fast models ~200 req/month; Vercel: 5 high-rated models ~$5/mo Hobby credit); enables AA-calibrated quality routing via model-name normalization and bundled Artificial Analysis capability scores | https://github.com/0xzr/freellmpool/pull/80 | small
- Enable strict mypy on entire src/freellmpool in CI (was 4 helper modules) | Catches type errors early across 49 source files; fixed 392 errors; prevents regressions in the gateway the swarm depends on | https://github.com/SaraSalemAI/freellmpool/pull/6 | medium
- Add connection-slot wait (_CONNECTION_SLOT_WAIT_SECONDS) in proxy to absorb worker-slot rollover at 128-connection cap | Eliminates spurious 503s under load; soak test: 2,400 requests at concurrency 128, zero failures, balanced across 12 route types | https://github.com/0xzr/freellmpool/pull/116 | small
- Include required `created` Unix timestamp in non-streaming OpenAI-compatible chat responses | Fixes compatibility with strict clients (Vercel AI SDK, Firecrawl LLM extraction) that reject responses without it | https://github.com/0xzr/freellmpool/pull/116 | small
- Integrate `freellmpool capacity status --target N` and `freellmpool providers health` into system health monitoring | Gives instant local snapshot of which free providers are healthy/low_quota/exhausted/invalid_key/missing; `providers health` sends real probe to distinguish missing key from rate-limited/down | https://0xzr.github.io/freellmpool/capacity-management.html | small
- Use model-name normalization (_MODEL_NAME_ALIASES) and bundled capability_scores.json for frontier quality routing | Normalizes provider-specific aliases (e.g., morph-glm52-744b → glm-5.2) to shared benchmark identities; routes to highest-scoring available model per Artificial Analysis scores | https://github.com/0xzr/freellmpool/pull/80 | small
- Correct ModelScope per-model quota from 500 to 200 rpd in catalog and docs | Accurate capacity planning for the swarm; prevents overstating headroom | https://github.com/0xzr/freellmpool/pull/80 | small
- Update certifi to 2026.10.23 in Docker image (addresses GHSA-6q48-6c7w-9gw2 critical advisory) | Removes compromised emSign intermediate roots; container trust store stays current | https://github.com/SaraSalemAI/freellmpool/pull/6 | small
- Harden quota file parsing: treat malformed JSON (non-object root, non-object day bucket) as empty instead of raising AttributeError | Prevents quota-store crashes from corrupted local state; treats positive overflow as exhausted quota | https://github.com/SaraSalemAI/freellmpool/pull/6 | small


## 2026-11-21 18:00 search: LLM hallucination detection grounding quotes verification cheap
- Implement retrieval-aware prompt instructions that detect when search returns nothing and add grounding or abstention instructions | This directly addresses the core hallucination problem in your system - when retrieval fails, models often answer from memory. The prompt node should detect empty retrieval and instruct the model to say "I don't have the information" rather than inventing answers. This prevents hallucinations at the source before they reach guardrails. | https://github.com/rocketride-org/rocketride-server/pull/2084 | medium
- Add configurable grounding enforcement in guardrails with require_grounding field | This adds a safety net where guardrails can block answers that state facts when no source documents were provided. Under Strict mode, this would replace invented figures with a refusal message, preventing hallucinated data from reaching users. | https://github.com/rocketride-org/rocketride-server/pull/2084 | medium
- Implement GSAR grounding recovery for evidence-preserving reducer with 35-55% recovery rate | This three-tier approach (proceed/regenerate/replan) could recover 35-55% of rejected receipts that your current system throws away. Instead of discarding outputs that don't perfectly match evidence, it would attempt cheap rewrites first, then expensive replans only when needed. | https://github.com/NVlabs/SoL-Pi/issues/96 | large
- Add native thinking budget to Gemini models for better reasoning without output bloat | Using Gemini 2.5 Flash's thinkingConfig.thinkingBudget parameter gives dedicated reasoning tokens before structured output. This replaces prompt-engineered chain-of-thought and provides cleaner reasoning that doesn't compete with output schema space. | https://github.com/chrislacey89/civic-mirror/issues/48 | small
- Implement two-pass verification for evidence quotes to prevent hallucinated citations | After LLM returns evidence quotes, verify each one actually appears in source text (case/whitespace tolerant). Drop incidents if quotes don't verify; downgrade tier if fraction fail. This catches hallucinated citations before they're stored. | https://github.com/chrislacey89/civic-mirror/issues/48 | small
- Adopt fault-recoverable posture for AI workflows with automatic detection and cheap fixes | Design workflows where faults are visible and fixing them is cheap. Instead of relying on humans to catch subtle errors in polished prose, use guardrails that automatically block, flag, or constrain failures through provenance requirements, schema checks, and rollback-by-default execution. | https://matthodges.com/posts/2026-04-10-ai-politics-fault-tolerance/index.html | large
- Implement permission ladder for agent capabilities with minimal default access | Start with read-only agents (retrieve, summarize, draft), then expand to write agents with versioning/audit logs, then send/publish agents with approvals. This bounds blast radius and prevents fault-intolerant workflows from the start. | https://matthodges.com/posts/2026-04-10-ai-politics-fault-tolerance/index.html | medium


## 2026-11-22 06:31 search: Steam Proton compatibility tool macOS NotProton Mullion MetalSharp news
- Implement Steam Deck Verified program for Mac | Steam's Deck Verified program rates games based on performance on SteamOS, which could be adapted for Mac compatibility testing with Wine/CrossOver | https://www.pcmag.com/reviews/steam-for-pc | medium
- Add Steam Big Picture mode for Mac gaming interface | Big Picture mode provides a console-like interface optimized for living room gaming, which would improve the Mac gaming experience when using compatibility layers | https://www.pcmag.com/reviews/steam-for-pc | small
- Integrate Steam Remote Play Together for cooperative Windows games | Remote Play Together adds online functionality to local co-op games without requiring the friend to own the game, expanding multiplayer options for Windows games on Mac | https://www.pcmag.com/reviews/steam-for-pc | medium
- Implement Steam's recommendation engine for compatibility layer optimization | Steam's personalized recommendation system could be adapted to suggest the best compatibility settings (Wine/Proton/CrossOver) for specific games based on user hardware | https://www.pcmag.com/reviews/steam-for-pc | large
- Add Steam Workshop integration for compatibility mods | Steam Workshop allows community-created mods and could be used to share compatibility fixes, DLL overrides, and configuration files for Windows games on Mac | https://www.pcmag.com/reviews/steam-for-pc | medium
- Implement Steam's video capture tool for performance benchmarking | Steam's built-in video recording could capture gameplay for performance analysis when testing Windows games on Mac compatibility layers | https://www.pcmag.com/reviews/steam-for-pc | small
- Add Steam Families for shared Mac gaming accounts | Steam Families allows sharing games among family members, which could be useful for testing multiple compatibility scenarios on the same Mac hardware | https://www.pcmag.com/reviews/steam-for-pc | small
- Integrate Steam's achievement system for compatibility testing metrics | Steam's achievement system could be adapted to track compatibility success rates and performance metrics across different games and compatibility layers | https://www.pcmag.com/reviews/steam-for-pc | medium
- Add Steam's screenshot tool for bug reporting | Steam's screenshot functionality could capture issues encountered when running Windows games on Mac for easier debugging and community support | https://www.pcmag.com/reviews/steam-for-pc | small
- Implement Steam's QR code login for easier Mac setup | Steam's QR code login feature could simplify the authentication process when setting up compatibility layers on Mac systems | https://www.pcmag.com/reviews/steam-for-pc | small


## 2026-11-22 10:39 search: agentic coding loop self-improving agent techniques reflection
- Implement daily frontier-digest logging and weekly self-evolution PR routine | Creates durable cross-run memory for configuration changes; the system records what works/fails per game and auto-applies fixes, preventing repeated failures. Games that were broken can be recovered without user intervention. | https://github.com/chrono-meta/forge-harness/issues/102 | medium
- Add meta-cognition reflection loop: after each game launch attempt, record success/failure, backend used, and config changes, then auto-select the best backend for that game next time | Enables the system to learn from each attempt (D3DMetal vs DXMT vs MoltenVK vs Wine vs CrossOver) and automatically pick the winning translation path, reducing manual troubleshooting. | https://agentic.ai/what-is-agentic-ai | medium
- Score agents across 9 dimensions (36-point scale) and log per-game agenticness metrics | Provides measurable feedback on what configuration/backend combinations actually work, enabling data-driven decisions rather than guesswork. | https://mitsloan.mit.edu/ideas-made-to-matter/agentic-ai-explained | small
- Implement weekly "persona-innovator Mode F" run that reads last 7 days of logs, generates improvement PR drafts, and applies HITL merge | Systematic self-improvement cycle that captures frontier signals (new Wine patches, D3DMetal updates, MoltenVK releases) and proposes concrete config changes. | https://github.com/chrono-meta/forge-harness/issues/102 | large
- Adopt prompt engineering improvements from bookmark-organiser issue #14 for configuring Wine/DXMT env vars and DLL overrides | Better-formatted, tested prompts for translation layer config reduce misconfiguration and improve success rate of getting games running. | https://github.com/cameronyule/bookmark-organiser/issues/14 | small
- Track per-game successful backends (D3DMetal/DXMT/MoltenVK/MoltenVK+FEX) in a knowledge wiki | Creates a lookup table so the system knows which translation layer works for which game/version, avoiding trial-and-error on re-runs. | https://github.com/chrono-meta/forge-harness/issues/102 | small
- Add reflection-on-failure: when a game launch fails, automatically try the next-best backend from the knowledge base before notifying user | Reduces time-to-play from hours to minutes; the system self-corrects rather than requiring user to investigate. | https://agentic.ai/what-is-agentic-ai | medium
- Log and reuse successful DXMT/MoltenVK vendor/device ID spoofing configs per game | Avoids re-discovering ID spoofing parameters; once a config works, it's cached and reused. | https://github.com/chrono-meta/forge-harness/issues/102 | small
- Implement "harness-core self-evolution routine" as durable store (knowledge/shared/harness-core/) | Persists improvements across runner restarts and model swaps; the system evolves its own Wine/CrossOver configs over time. | https://github.com/chrono-meta/forge-harness/issues/102 | large
- Add multi-agent log splitting with quote verification across cloud LLMs + local Ollama | Ensures consistent troubleshooting advice across the swarm; verified quotes prevent conflicting suggestions from different models. | https://github.com/chen742/Awesome_multi-agent-system/issues/4 | medium


## 2026-11-22 18:51 search: new free LLM API providers no signup no API key keyless OpenAI-compatible
- Add BlockRun keyless endpoint to freellmpool provider list | BlockRun offers 6+ free models with no signup, no API key, and 131K-1M context windows via https://blockrun.ai/api/v1 | https://blockrun.ai/signal/free-llm-api-no-key-models-you-can-curl | small
- Add OVHcloud AI Endpoints to freellmpool keyless providers | OVHcloud provides 8+ free models with 2 req/min per IP, no signup, EU data privacy via https://oai.endpoints.kepler.ai.cloud.ovh.net/v1 | https://freellmapi.co/free-llm-api-no-signup | small
- Add Kilo Gateway to freellmpool keyless providers | Kilo Gateway offers 18+ free models with 200 req/hr per IP, no signup, multimodal support via https://ai-gateway.kilo.ai/api/v1 | https://freellmapi.co/free-llm-api-no-signup | small
- Add AI Horde to freellmpool keyless providers | AI Horde provides community-run models with no signup, anonymous key 0000000000, via https://oai.aihorde.net/v1 | https://freellmapi.co/free-llm-api-no-signup | small
- Add zilong-router extra-providers.json to freellmpool catalog | zilong-router maintains 19+ free providers including Gemini, Zai, ZenMux, OrcaRouter, Nararoute, Xkiro, Opper, Experiential, Requesty, Aihubmix, Routeway, Gonka, Hetzner, FreeInference, OVHcloud, Scaleway, Lightning, WandB | https://github.com/sudtanj/zilong-router/pull/12 | medium
- Implement freellmpool capacity status monitoring | Track real-time health of keyless providers (OVHcloud 2 req/min, Kilo 200 req/hr, AI Horde queue priority) to prevent rate limit failures | https://0xzr.github.io/freellmpool/ | small
- Add BlockRun retry logic for FREE_MODEL_FAILED errors | BlockRun's free models occasionally return cold start errors; implement automatic retry with exponential backoff | https://blockrun.ai/signal/free-llm-api-no-key-models-you-can-curl | small
- Add freellmpool local model discovery for Ollama | Enable seamless integration of local Ollama models with freellmpool's keyless provider pool for fallback capacity | https://0xzr.github.io/freellmpool/ | small
- Add freellmpool metaswarm adapter for model pool review | Use metaswarm adapter to review and select optimal models from keyless provider pool | https://0xzr.github.io/freellmpool/ | medium
- Add freellmpool benchmark + latency-aware routing | Implement tier-based routing with preference for lowest-latency keyless providers (OVHcloud, Kilo, AI Horde) | https://0xzr.github.io/freellmpool/ | medium


## 2026-11-23 02:53 search: freellmpool new providers release notes
- Enforce strict mypy on entire freellmpool package in CI | Catches 392 type errors across 49 files; prevents regressions in proxy, router, quota, CLI that affect routing reliability | https://github.com/SaraSalemAI/freellmpool/pull/6 | medium
- Harden quota file parsing: treat malformed JSON/non-object as empty, overflow counters as exhausted | Prevents quota-store crashes from corrupted state; keeps routing decisions safe under disk corruption | https://github.com/SaraSalemAI/freellmpool/pull/6 | small
- Fix CLI provider creation crash when no model discovered | Avoids None.strip() crash during provider onboarding; prints clear "model is required" error | https://github.com/SaraSalemAI/freellmpool/pull/6 | small
- Update certifi to 2026.10.23 in Docker image | Fixes critical trust-store advisory (GHSA-6q48-6c7w-9gw2); removes compromised emSign roots | https://github.com/SaraSalemAI/freellmpool/pull/6 | small
- Add Requesty free provider (5 enabled zero-priced models, 200 req/day/account) | Expands free model pool with NVIDIA Nemotron, Gemma routes; no card needed; opt-in via REQUESTY_API_KEY | https://github.com/0xzr/freellmpool/pull/134 | medium
- Model Requesty quota as account-wide (route RPD = 0) | Prevents capacity.py from overstating headroom; routing respects true 200/day/account limit | https://github.com/0xzr/freellmpool/pull/134 | small
- Document Requesty privacy flags (NVIDIA routes: training + 30-day retention) | Lets users avoid routes that retain prompts for training; critical for sensitive game-lab logs | https://github.com/0xzr/freellmpool/pull/134 | small
- Add `created` timestamp to non-streaming OpenAI-compatible proxy responses | Fixes Vercel AI SDK / Firecrawl LLM extraction compatibility; unblocks strict clients | https://github.com/0xzr/freellmpool/pull/116 | small
- Add connection-slot wait before 503 (_CONNECTION_SLOT_WAIT_SECONDS) | Eliminates spurious 503s under load; soak: 2,400 requests at concurrency 128, zero failures | https://github.com/0xzr/freellmpool/pull/116 | small
- Refresh Pollinations catalog: add gpt-oss, remove retired mistral | Keeps catalog current; 3 repeat anonymous HTTP 200 completions verified for gpt-oss | https://github.com/0xzr/freellmpool/pull/116 | small
- Add Morph and Vercel AI Gateway as frontier free providers | Adds 8 new high-quality routes (Morph: 3 models, Vercel: 5 models) with conservative RPD hints | https://github.com/0xzr/freellmpool/pull/80 | medium
- Normalize Morph aliases to canonical benchmark names via _MODEL_NAME_ALIASES | Enables AA-calibrated routing to compare Morph models fairly against other providers | https://github.com/0xzr/freellmpool/pull/80 | small
- Correct ModelScope per-model quota from 500 to 200 req/day | Aligns catalog with actual free tier; prevents routing from overusing exhausted routes | https://github.com/0xzr/freellmpool/pull/80 | small
- Bundle updated Artificial Analysis capability scores for frontier models | Drives quality routing with current scores (glm-5.2, minimax-m3, deepseek-v4-pro, etc.) | https://github.com/0xzr/freellmpool/pull/80 | small


## 2026-11-23 07:02 search: best small local LLM for Apple Silicon M1 Max Ollama MLX tool calling speed
- Use LoRA adapters with llama.cpp instead of downloading abliterated Flash Next models | Reduces storage and memory requirements while providing equivalent model capabilities | https://reddit.com/r/LocalLLaMA/comments/1xxawbh/why_download_abliterated_flash_next_models_when | small
- Adopt llama.cpp v1.0.0 stable API for Apple Silicon M1 Max | API stability after 3.5 years enables reliable integration with Wine/CrossOver for Windows games | https://news.google.com/rss/articles/CBMiowFBVV95cUxNeENwbzMwWkFqaVBZSzRTVU9ReUdCeXdONkdxYjdrazVhV3RucUI3RjZ6SzBkQ2JqSW14S3d1bmtIbXZBVzVxVFJiYlpZd0NFUS1QLUJ4ZUE5NkRNekttaXc4ZlRBLUoycXc4UXZZQUFOT3pMSlFCbXJ5T0E3ODM5eWhKZXJTdVJ5a1ZjRG1RaDVRXzdlVVhzSlhpMXVRSDQxTmtr | small
- Use RustingStrata pure-Rust GGUF inference engine with CUDA/Vulkan backends | Alternative to llama.cpp with potentially better performance on M1 Max via Vulkan | https://reddit.com/r/LocalLLaMA/comments/1xrw6uv/rustingstrata_vs_llamacpp_deepseekv41flash_q2_249 | small
- Leverage MLX backend (Apple Silicon native) for local LLM inference | Native Metal support for M1 Max provides optimal performance without translation layers | https://github.com/paiml/aprender/issues/6730 (CRUX-K-21) | small
- Use Gemma.c single C file inference engine for CPU-only scenarios | Minimalist approach for low-resource environments, useful for swarm coordination | https://reddit.com/r/LocalLLaMA/comments/1xxq01s/project_gemmac_gemma_123_multimodal_inference_in | small
- Implement TraceKV low-rank KV cache compression for reasoning VLMs | Reduces memory pressure on M1 Max during long-context inference | http://arxiv.org/abs/2611.15569v1 | medium
- Apply SoScale second-order scale search for FP4 quantization | Enables 4-bit quantization with better accuracy for smaller model footprints | http://arxiv.org/abs/2611.16426v1 | medium
- Use User-Schedulable Approximations for Quantized Tensor Programs | Optimizes quantized tensor programs for ARM CPU efficiency on M1 Max | http://arxiv.org/abs/2611.17526v1 | medium
- Leverage The Noise Floor of a Quantization Comparison research | Understands engine-specific effects in quantization comparisons for accurate benchmarking | http://arxiv.org/abs/2611.15671v1 | medium
- Use STEALTH steganographic text encoding for secure model communications | Hardware-agnostic secure communication for swarm coordination | http://arxiv.org/abs/2611.16928v1 | medium
- Implement NVidia Dynamo integration for inference optimization | TensorRT-LLM style optimizations for M1 Max via CoreML export | https://github.com/paiml/aprender/issues/6730 (CRUX-K-19) | large
- Add ONNX Runtime backend support for model interoperability | Enables cross-platform model deployment with M1 Max via ONNX | https://github.com/paiml/aprender/issues/6730 (CRUX-K-18) | large
- Implement Prometheus /metrics endpoint for monitoring | Production-ready metrics for swarm agent health monitoring | https://github.com/paiml/aprender/issues/6730 (CRUX-K-07) | small
- Add OpenTelemetry traces for inference spans | Observability for distributed agent workflows | https://github.com/paiml/aprender/issues/6730 (CRUX-K-08) | small
- Use RustingStrata atomic-free path for flat torch.unique on MPS | Performance optimization for PyTorch MPS backend on Apple Silicon | https://github.com/pytorch/pytorch/issues/77764 | small
- Implement native Metal kernel for Poisson distribution in PyTorch MPS | Enables stochastic sampling operations on M1 Max | https://github.com/pytorch/pytorch/issues/77764 | small
- Use fast native-Metal path for flat unique on MPS | Optimized unique operations for vision-language models | https://github.com/pytorch/pytorch/issues/77764 | small
- Leverage Liquid AI LFM2.5-230M with MLX, llama.cpp, vLLM, SGLang, ONNX support | Multi-backend model for flexible deployment on M1 Max | https://news.google.com/rss/articles/CBMi1wFBVV95cUxPMlNJdnBmOE02Q2M2RlJxbVdKZFhEbHlzTTlMZmZSVF9MUnE3X09XdzZvTkFFN0tieWdxdzNRRURuSGJqTGpVck1kOHNaeURPbm50V3VXeTRVaVlHY0JKWjBxRUtOUHhSejU0MjVpSDFidV9KSkg4YnZSOEhBYXV6UTFablM2c3pBWmlRY3ZNX0ZrQ3NfNFk3Q3QyTVlsR2wybkptQ1RYc0dabW5QMXFMcVJ5a0dDMVM1N2hNUkJlMXR1eF82NkhLN0loUUlsVnBsSkRFR2F3dw | small
- Use xorbitsai/inference for unified model serving | Single interface for local and cloud LLMs, simplifies swarm agent model management | https://github.com/xorbitsai/inference | small
- Implement LearningCircuit local-deep-research for autonomous web research | Agent-powered research tool for continuous system improvement | https://github.com/LearningCircuit/local-deep-research | medium


## 2026-11-23 11:14 search: LLM hallucination detection grounding quotes verification cheap
- Adopt grounding instructions and require_grounding enforcement in prompt and guardrails to force LLM answers to be based on retrieved documents, preventing hallucination when no documents are present | Ensures LLM outputs are grounded in evidence, reducing false answers in game testing and debugging | https://github.com/rocketride-org/rocketride-server/pull/2084 | medium
- Implement GSAR-style grounding recovery (regenerate step) for rejected LLM outputs, allowing one corrected attempt before fallback | Recovers 35–55% of rejected receipts and cuts token cost, improving efficiency of game testing pipelines | https://github.com/NVlabs/SoL-Pi/issues/96 | medium
- Build a structured query bank and simulation history for LLM interactions (inspired by AEO platform PRD) to provide evidence for grounding and hallucination detection | Enables systematic evaluation and grounding of game LLM behavior | https://github.com/jcarlin/aeo-yo/issues/1 | large
- Integrate drama detection framework with categorical drama levels and confidence scores for LLM output assessment | Provides cheap, structured detection of hallucinations in game LLM responses | https://github.com/chrislacey89/civic-mirror/issues/48 | small


## 2026-11-23 15:20 search: Wine CrossOver D3DMetal DXMT new release Apple Silicon gaming
- Adopt upstream DXVK 3.x via KosmicKrisp alongside DXMT | Provides D3D9/D3D10 support on macOS with Vulkan 1.4, fixing the gap where DXVK 1.10.3 is frozen and D3DMetal lacks D3D9. Measured 2.4x faster D3D9 performance than WineD3D in Portal and Sonic Adventure DX. | https://github.com/frankea/Whisky/issues/264 | large
- Implement FEX ARM64 Wine runtime for macOS 28+ | Eliminates Rosetta dependency for future macOS versions, enabling native ARM64 gaming. Highball engine already provides working ARM64 Wine with MoltenVK/D3DMetal support. | https://github.com/noosxe/gogo/issues/81 | large
- Add DXMT arm64ec support for native Apple Silicon gaming | DXMT currently only supports x86_64 via Rosetta. Native arm64ec build would eliminate translation overhead and improve performance for D3D10/11 games. | https://github.com/NixOS/nixpkgs/pull/519111 | medium
- Integrate Steam Play macOS support with GPTK/DXMT | Valve could enable Windows game downloads on macOS with optional translation layer configuration, leveraging existing open-source Wine/DXMT infrastructure. | https://github.com/ValveSoftware/Proton/issues/1344 | large
- Implement D3DMetal backend switching in NotProton | Currently FEX CrossOver can't use D3DMetal. Adding Rosetta/FEX selection would enable D3DMetal usage on Apple Silicon without requiring full CrossOver reinstall. | https://github.com/NotProtonNot/NotProton/issues/3 | medium
- Add KosmicKrisp + DXVK 3.x backend to CrossOver | Provides modern Vulkan 1.4 D3D9 support alongside existing D3DMetal/DXMT. Requires upstream Mesa fillModeNonSolid and geometry shader support. | https://github.com/frankea/Whisky/issues/264 | large
- Implement MetalFX upscaling for DXMT | Apple's MetalFX could provide FSR/DLSS-style upscaling for DXMT games, improving performance without requiring proprietary D3DMetal. | https://appletoolbox.com/how-to-run-windows-games-on-mac-wine-crossover-and-parallels-compared/ | medium
- Add D3D12 support to DXMT | Currently DXMT only supports D3D10/11. Native D3D12 support would reduce dependency on proprietary D3DMetal and improve performance for modern games. | https://github.com/NixOS/nixpkgs/pull/519111 | large
- Implement game-specific backend optimization in CrossOver | Auto-select optimal graphics backend (DXMT/D3DMetal/DXVK) based on game requirements and hardware capabilities, reducing manual configuration. | https://support.codeweavers.com/en_US/miscellanous/advanced-settings-in-crossover-mac-26 | medium
- Add RDR2-specific D3DMetal patches to CrossOver | Custom fixes for descriptor stride, dual-source blending, and ntdll issues that prevent RDR2 from running properly on Apple Silicon. | https://github.com/ishaanzee/rdr2-mac-engine | medium
- Implement Forza Horizon 5 D3DMetal compatibility in CrossOver | Game-specific patches for fatal errors, missing objects, and crashes that currently prevent FH5 from running on D3DMetal. | https://community.pcgamingwiki.com/files/file/4186-forza-horizon-5-d3dmetal-fix-for-crossover-mac/ | medium


## 2026-11-23 19:27 search: automated game compatibility testing Wine Proton CI screenshots fps
- Add a pure-Python PE32 export checker (like tools/verify_ddraw_exports.py) to validate Wine/DXMT/D3DMetal DLL export tables before use | Catches incomplete export tables that break game initialization — the 3-export DirectDraw proxy failed "Failed to initialize video" while the 22-export proxy worked on native Windows 11 | https://github.com/legluondunet/CrimsonSkiesFix/pull/23 | small
- Add Windows x86 loader smoke checks that verify each DLL export by name and ordinal (same address) | Ensures all required game DLL entry points are present and callable before launch, preventing silent failures | https://github.com/legluondunet/CrimsonSkiesFix/pull/23 | small
- Add automated PE-machine and deployment ZIP validation to the bottle/build pipeline | Catches malformed or incomplete Wine/CrossOver packages before they reach the user, as done for the DirectDraw proxy deployment ZIP | https://github.com/legluondunet/CrimsonSkiesFix/pull/6 | small
- Add synthetic unit tests for game launch scenarios (mode changes, counter resets, zero-duration clocks, excluding failed attempts) | Regression-proofs compatibility fixes and catches edge cases automatically; the proxy's scene-correlator has bounded synthetic tests covering these | https://github.com/legluondunet/CrimsonSkiesFix/pull/6 | medium
- Add automated malformed ISO/rollback/migration tests for game installers | Tests installation robustness across different media types and failure scenarios; ScorchedPlanetFix added these for CUE/IMG and ISO ingestion | https://github.com/legluondunet/ScorchedPlanetFix/pull/36 | medium
- Add SHA-256-locked file verification for game assets and Wine components | Ensures file integrity before launch, preventing corruption-related failures; ScorchedPlanetFix verifies 66 OEM files / 315,947,520 bytes against committed SHA-256 manifests | https://github.com/legluondunet/ScorchedPlanetFix/pull/36 | small
- Implement automated FPS/frame-count measurement (frames rendered, elapsed time, triangles, Z-planes) | Provides measured performance data to compare against PC benchmarks; ScorchedPlanetFix measured 6,514 frames in 133.968s, 2,409,833 triangles, 654,991 Z-planes under Wine-staging | https://github.com/legluondunet/ScorchedPlanetFix/pull/36 | medium
- Run Wine-staging integration tests as part of the compatibility pipeline | Tests with the latest Wine-staging fixes that may improve game compatibility; ScorchedPlanetFix validated under Wine-staging 11.17 and 11.19 | https://github.com/legluondunet/ScorchedPlanetFix/pull/36 | small
- Automate collection of system info (GPU, driver version, kernel) and game logs on launch failure | Provides diagnostic data for troubleshooting without manual user intervention; Halo Infinite reporters attach proton logs, steam logs, and system info reports | https://github.com/ValveSoftware/Proton/issues/5030 | small
- Implement owner-confirmed A/B comparisons of different Wine versions/configs | Empirically determines which configuration works best for each game; CrimsonSkiesFix compared native Windows HAL with and without the proxy, and 3-export vs 22-export control proxies | https://github.com/legluondunet/CrimsonSkiesFix/pull/23 | medium

### 2026-11-23 supervisor decisions
- REJECTED: Add a pure-Python PE32 export checker to all Wine/DXMT/D3DMetal builds - CrimsonSkiesFix #23 verifies the explicit export names and ordinals of one DirectDraw proxy. The C control ran on native Windows. No corresponding lab-owned PE32 export regression was established in this audit.
- REJECTED: Add x86 loader and deployment ZIP tests based on CrimsonSkiesFix #23/#6 - the cited checks are for a specific native Windows proxy and packaging pipeline. Neither a lab artifact with the same contract nor a lab load failure attributable to it was identified.
- REJECTED: Implement game-specific backend auto-selection in CrossOver - CodeWeavers already documents per-game Auto selection in CrossOver 26. Backend performance claims still need matched runs.


## 2026-11-24 16:23 search: multi-agent LLM swarm orchestration techniques verify answers majority vote
- Adopt a transition ledger that records collapse/correction/onset per debate run with signed intervention utility | Lets the swarm distinguish answer improvement from answer collapse in majority-vote panels, so a changed answer isn't blindly trusted | https://arxiv.org/abs/2609.35279 | medium
- Adopt Conditional Progressive Pruning (CPP) for multi-agent debate: prune agents conditionally round-by-round instead of running all to completion | Keeps debate cost under the strict cost limit while still beating consistency baselines; directly applicable to the swarm's quote-verification panels | https://arxiv.org/abs/2609.33974 | medium
- Add a deterministic contract-based governance layer for agent-to-agent handoffs (no LLM in the validation path) | Stops error propagation between swarm agents; versioned workflow contracts validate handoffs before downstream agents consume them | https://arxiv.org/abs/2609.34017 | medium
- Adopt a Planner → Generator → Evaluator three-agent loop with sprint contracts (shared file on disk) | Empirically validated: full P→G→E loop produces functionally correct output vs broken output without Evaluator; gives the swarm a concrete verify step | https://github.com/chrono-meta/forge-harness/issues/102 | medium
- Add paired adversarial evaluation with multi-juror scoring and disagreement resolution | More reliable than isolated benchmarks for detecting regressions; upgrades steel-quench's single-pass adversarial review to a two-pass judged verdict | https://github.com/chrono-meta/forge-harness/issues/102 | medium
- Adopt a council of up to 7 models answering independently, then a chosen judge cross-checks and writes one verdict | Gives the swarm a concrete majority-vote/verdict mechanism for high-stakes answers; surfaces consensus, contradictions, blind spots | https://getmulti.ai/ | small
- Adopt a three-stage self-improvement loop: weakness mining from traces → harness proposals → regression-gated validation | Validates the "autonomous self-verification before commit" architecture; closes the loop that currently requires manual triage | https://github.com/chrono-meta/forge-harness/issues/102 | large
- Add DAG-based topology selection (parallel/sequential/hierarchical/hybrid) to agent dispatch | Orchestration topology is the dominant system-level lever when models converge; concrete improvement for agent-composer dispatch | https://github.com/chrono-meta/forge-harness/issues/102 | medium
- Add selective retention of recent tool interactions + compact summarization to context-doctor | 91.6% task completion at 553K tokens vs degradation at ~32K; validates context pruning over raw window expansion | https://github.com/chrono-meta/forge-harness/issues/102 | small
- Adopt anytime-valid e-process / log-evidence wealth for adaptive candidate settlement | Prevents best-of-N search from manufacturing false confidence; conserved evidence capital invariant | https://github.com/pashamango/minutta-rp-pr-cycle-lab/issues/168 | medium


## 2026-11-25 00:27 search: best small local LLM for Apple Silicon M1 Max Ollama MLX tool calling speed
- Adopt qwen3.6:27b as primary local model (19 GB RAM) with deepseek-r1:14b (11 GB) for reasoning and qwen2.5-coder:1.5b (1.3 GB) for background sub-agents | Matches the proven 3-model portfolio for Apple Silicon; 64 GB RAM allows all three loaded simultaneously with headroom for macOS and game VMs | https://github.com/cbartens/bkit/issues/243 | small
- Switch sub-agent models via CLAUDE_CODE_SUBAGENT_MODEL env var instead of maintaining duplicate agent files | Uses Claude Code's built-in model precedence hierarchy (env var > invocation > frontmatter > parent) to swap local/cloud per sub-agent without config drift | https://github.com/cbartens/bkit/issues/243 | small
- Evaluate NariQ sub-3-bit quantizations (e.g., Qwen3.8-27B at ~10 GB) for agentic tool-calling workloads | Retains near-BF16 quality on long-horizon agentic tasks at 100K+ context; frees RAM for game translation layers (D3DMetal/DXMT) | https://github.com/ranjithrajv/awesome-cpu-first-ai/issues/25 | medium
- Benchmark vLLM vs llama.cpp vs Ollama for multi-user local serving on M1 Max | SitePoint benchmark shows vLLM can outperform Ollama/llama.cpp for concurrent requests; relevant for swarm of cloud LLMs + local model | https://github.com/ranjithrajv/awesome-cpu-first-ai/issues/25 | medium
- Test HF Transformers with GGUF backend for parity with llama.cpp speed | Recent finding: HF Transformers now matches llama.cpp GGUF speed (2026); could simplify stack by using transformers directly for some workloads | https://github.com/ranjithrajv/awesome-cpu-first-ai/issues/25 | medium
- Add OpenMOSS/MOSS-TTS-Nano (100M params) for real-time CPU TTS if voice feedback needed | Tiny footprint (runs on CPU), multilingual, voice cloning, 48 kHz stereo; zero GPU contention with game translation | https://github.com/ranjithrajv/awesome-cpu-first-ai/issues/25 | small


## 2026-11-25 04:31 search: LLM hallucination detection grounding quotes verification cheap
- Add require_grounding flag to swarm hallucination guard: when retrieval lane dispatched but returns empty, force abstention or verify claims need sources via LLM judge (SOURCE/NONE verdict) | Prevents models from answering from memory when retrieval finds nothing — the exact failure mode in the swarm's log-splitting pipeline where empty retrieval currently passes hallucination check | https://github.com/rocketride-org/rocketride-server/pull/2084 | small
- Track retrieval-lane dispatch signal separately from document content in swarm nodes | Distinguishes "retrieval ran, found nothing" (needs grounding enforcement) from "no retrieval in this pipeline" (plain chat/summarizer, should not trigger grounding) — fixes false blocks on non-RAG paths | https://github.com/rocketride-org/rocketride-server/pull/2084 | small
- Implement three-tier GSAR recovery (proceed/regenerate/replan) for swarm evidence reducer instead of binary accept/reject | Recovers 35–55% of rejected receipts with one cheap rewrite; only expensive replan when regeneration fails — reduces frontier model calls and improves log reduction coverage | https://github.com/NVlabs/SoL-Pi/issues/96 | medium
- Add byte-for-byte quote verification against source logs in swarm evidence reducer | Current quote verification likely allows near-misses (whitespace drift, truncated tokens, "repaired" text); exact match prevents hallucinated evidence from reaching frontier model | https://github.com/NVlabs/SoL-Pi/issues/96 | small
- On regeneration retry, feed back the exact quotes that failed verification so model can correct them | GSAR shows naming failed quotes beats blind re-ask 22 vs 10 rescues on default model; targeted correction is cheaper than full replan | https://github.com/NVlabs/SoL-Pi/issues/96 | small
- Use structured LLM-as-judge with Pydantic-validated JSON for swarm analysis nodes (hallucination detection, idea panels) | Guarantees parseable output, enables confidence scoring, cross-model agreement, and cost tracking per call — replaces ad-hoc prompt parsing | https://github.com/jcarlin/aeo-yo/issues/1 | medium
- Add per-call cost tracking and hard budget caps to swarm orchestrator | Prevents runaway spend from cloud LLM swarm; dry-run mode projects spend before committing; logs tokens and USD per call for audit | https://github.com/jcarlin/aeo-yo/issues/1 | small
- Implement two-pass verification in swarm: schema validation → quote verification against source text | Civic Mirror's verifyAmounts pattern: after LLM returns, assert each evidence_quote appears in rawText (case/whitespace tolerant); drop incident if no quotes verify | https://github.com/chrislacey89/civic-mirror/issues/48 | small
- Use native thinking budget (Gemini 2.5 Flash thinkingConfig.thinkingBudget=4096) for swarm reasoning before structured output | Replaces prompt-engineered CoT; reasoning tokens don't count against output budget, returns result.reasoning for prompt iteration, more reliable than "think step by step" | https://github.com/chrislacey89/civic-mirror/issues/48 | small
- Add unique indexes on natural keys (run_id, model, prompt_version) for swarm idempotent storage | Prevents duplicate assessments on re-runs; storage-stage short-circuit (select by natural key → return existing) matches Civic Mirror's db-enforced pattern | https://github.com/chrislacey89/civic-mirror/issues/48 | small
- Format game logs with inline timestamps before passing to swarm LLM for analysis | Enables accurate timestamp extraction in incident/claim detection; handles both Wine logs and native Mac logs uniformly via helper function | https://github.com/chrislacey89/civic-mirror/issues/48 | small


## 2026-11-25 08:47 search: Wine CrossOver D3DMetal DXMT new release Apple Silicon gaming
- Adopt Highball's ARM64 Wine engine (engine-arm64-wine-11.18, 2026-10-20) with its MoltenVK-arm64, vkd3d-proton/DXVK arm64 overlays and D3DMetal "tsshim" as a watch item; test the entitlement-signed loader via Highball.app. | Gives a downloadable ARM64 Wine runtime ahead of macOS 28 dropping Rosetta for x86_64 Wine; Highball's FEX WoW64 runs 32/64-bit x86 within 20 percent of Rosetta on a compute loop (M4, macOS 27) — a measured result. The tarball's own loader is ad-hoc signed and cannot run x86-64 code, so it is not usable standalone yet. | https://github.com/noosxe/gogo/issues/81 | large
- In NotProton/CrossOver bottle selection, prefer the Rosetta version for games that need D3DMetal; use DXMT on the FEX (Apple Silicon) version, and do not offer the D3DM toggle on FEX. | D3DMetal only works with CrossOver's Rosetta version; on the FEX version CrossOver silently switches to a different graphics path and games break (models don't load, Metal HUD doesn't show D3DM). NotProton always picks the Apple Silicon side when present, so this must be an explicit choice. | https://github.com/NotProtonNot/NotProton/issues/3 | small
- Package/adopt DXMT 0.80 (already in NixOS nixpkgs master) and keep it as the D3D11 backend of choice where it beats D3DMetal. | DXMT is anecdotally faster than Apple's proprietary D3DMetal for D3D11 because it does not get translated through D3D12; DXMT 0.80 (2026-04-23) is the latest release. It depends on GPTK patches to Wine (winemac.drv changes) and needs Xcode at build time only. | https://github.com/NixOS/nixpkgs/pull/519111 | small
- Track each CrossOver release (26.3.0: Wine 11.0, D3DMetal 3.0, DXMT v0.72; 26.0.0: Wine 11.0, vkd3d 1.18, D3DMetal 3.0, DXMT v0.72, many game fixes) and re-apply the notproton-overlay after every update. | Each release rebases Wine and updates D3DMetal/DXMT/vkd3d with concrete game-compat fixes (Death Stranding 2, Helldivers 2, Diablo IV, Epic/GOG launchers, etc.); the overlay keeps lab changes persistent across updates per the 2026-11-09 and 2026-11-12 conventions. | https://www.codeweavers.com/crossover/changelog | medium
- Do not bundle or redistribute D3DMetal.framework; obtain it only via the Game Porting Toolkit (non-commercial use). | App Store Connect rejects bundles containing D3DMetal.framework (com.apple. bundle identifier), and the GPTK license limits distribution to non-commercial purposes — so D3DMetal must remain a GPTK-sourced component, not a redistributable. | https://developer.apple.com/forums/tags/graphics-and-games | small
- Nothing useful: Proton#1344 (Steam Play macOS support). | Valve removed macOS support from Proton itself; Steam Play on macOS is not coming, so the system must rely on Wine/CrossOver/DXMT/D3DMetal directly and not wait for Valve. | https://github.com/ValveSoftware/Proton/issues/1344 | small


## 2026-11-26 01:23 search: ProtonDB API GitHub game fixes database scraping tools
- Implement ProtonDB data scraping and analysis pipeline | Access to 34,769 games with 400,906 community reports provides real-world compatibility data for Wine/CrossOver optimization | https://protondb.schelstraete.org/ | medium
- Deploy ProtonDB Community API locally for real-time compatibility queries | Provides structured API access to game compatibility data with automatic updates every 31 days | https://github.com/Trsnaqe/protondb-community-api | large
- Integrate ProtonDB tier-based game classification system | Categorize games by Platinum/Gold/Bronze/Bork tiers to prioritize testing and optimization efforts | https://github.com/Trsnaqe/protondb-community-api | small
- Use ProtonDB decky plugin architecture for Steam integration | Display compatibility badges directly in Steam library for quick game status assessment | https://github.com/OMGDuke/protondb-decky | medium
- Implement automated ProtonDB report aggregation and trend analysis | Track compatibility changes over time to identify newly broken games and optimization opportunities | https://github.com/bdefore/protondb-data | large
- Create ProtonDB-based game tagging system for Steam library | Automatically categorize games by compatibility status using existing Python scripts | https://github.com/CorruptComputer/ProtonDB-Tags | small
- Build ProtonDB stats dashboard for system performance monitoring | Track success rates, broken games, and Steam Deck compatibility to measure improvement effectiveness | https://protondb.schelstraete.org/ | medium
- Implement ProtonDB report versioning for historical compatibility tracking | Maintain versioned data structures to analyze how compatibility changes over Proton/Wine versions | https://github.com/Trsnaqe/protondb-community-api | large
- Create ProtonDB-based game recommendation engine | Suggest games with high compatibility ratings for testing and optimization based on community feedback | https://github.com/bdefore/protondb-data | medium
- Integrate ProtonDB graphics card performance data | Analyze performance differences across GPU types to optimize for M1 Max specific characteristics | https://protondb.schelstraete.org/ | large
