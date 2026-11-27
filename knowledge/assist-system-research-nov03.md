# Assist system (Claude + free keyless models + local Ollama): research and changes, 2026-11-03
Research done with the system itself: 6 web searches + 14 pages (27 chunks) read by free models in grounded map mode.
## Changes
- fanout.py map: deterministic grounding (MaXiMo000/sourced, ashyh123/grounding-verifier): every claim must carry a verbatim
  quote; code checks quotes (exact or 75% 4-gram match) and numbers against the source; BEST.md keeps only verified claim lines.
  On the research pages: 58 kept / 189 dropped (most dropped "quotes" came from the task's own system description = invented).
  A poorly grounded answer no longer ends the race. `--loose` disables it.
- fanout.py: 7-day result cache by sha256(prompt+chunk) (repeat of the 16-note benchmark: 1 s); per-service rate limits,
  cool-down on 429, retry until deadline (earlier the same day); NONE answers never win.
- freellm-assist.py hook: council-style consensus ranking (arXiv 2604.02923: agreement across heterogeneous models lowers
  hallucination): notes sorted by word-overlap agreement; KEEP 3 x 600 chars (injected text is re-read every later turn);
  skips replies under 40 chars without "?" (instant instead of ~15 s).
- BUG fixed: an f-string valid only on Python 3.12+ in fanout.py broke the hook (hooks run /usr/bin/python3 3.9), silently
  disabling free-model notes. New `tools/test-assist.sh` compiles every assist tool on 3.9 and unit-tests grounding.
- Local model: agent-fast already on the MLX runner, 54 tok/s decode on M1 Max; OLLAMA_NUM_PARALLEL 3.
## Benchmark (16 knowledge notes -> summaries)
| run | wall | Claude reads | verified |
|---|---|---|---|
| Claude alone | 22 s | ~35k tokens of notes | n/a |
| assist, first version | 201 s | ~11 KB | no (1 error / 16) |
| hedged + latency ranking | 75 s | ~11 KB | no |
| grounded (now) | 118 s | 7.2 KB (~1.8k tokens) | 60 claims verified, 10 dropped |
| grounded, repeat (cache) | 1 s | same | same |
## Not adopted (yet)
- LLM synthesis step in the hook (Mixture-of-Agents / Council synthesis): adds ~10-20 s per message; deterministic consensus instead.
- freellmapi (tashfeenahmed): self-updating signed catalog, per-key RPM learning, "fusion" mode; mostly key-based providers.
- MCP delegation servers (fegone/claude-code-delegate-local etc.): we already have la-cloud + freellm MCP.
- Batching small chunks into one call: would complicate per-file grounding; revisit if chunk counts get large.
Sources: github.com/MaXiMo000/sourced, github.com/ashyh123/grounding-verifier, arxiv.org/html/2604.02923v2,
arxiv.org/html/2606.07941v1, github.com/darrshangovender/cascade, github.com/tashfeenahmed/freellmapi,
code.claude.com/docs/en/prompt-caching, dev.to (UserPromptSubmit 60 s cache), thenewstack.io (Ollama MLX).
