# la-cloud died on one rate-limited model; retry wrapper (2026-11-20 oversee)

## Found
- Swarm self-research wrote nothing from 11-19 09:11 to 11-20 09:05 (topics 0-9 all ran; state.json updated). The 04:30
  oversee fix (agent-models cache) and the 05:17 self-repair (skip open-circuit models) did not end it.
- Hand test 08:30: `la-cloud --new ... web_fetch` failed twice: 0.5 s and 37 s, both "502 all_providers_exhausted
  (nvidia/nemotron-3-ultra-550b-a55b: skipped (persistent circuit open))".
- Cause: la-cloud sets AGENTILOOP_MODEL to ONE model, so the proxy has no fallback target. The free pool runs at its
  rate limits (route_health.json at 08:35: aion, cohere, gemini, groq, kilo, requesty, llm7, openrouter, zhipu provider
  circuits open; nemotron-ultra rate_limit open for seconds). freellmpool's acquire_many() (route_health.py) returns no
  lease while a route is open OR half_open (one 30 s probe lease), so a flicker kills the request, and agentiloop has
  no retry flag (`--help`: only -m/--model, --resume, --continue).
- cloud-agent-models.json at 06:31 held only 4 models, all on the nvidia provider: one provider flicker = no model.
- swarm.bounded() sent agent stderr to DEVNULL, so empty rounds left no error to read.
- A non-allowed tool (model called mcp_duckduckgo_search) makes agentiloop prompt on stdin; with a live stdin it waits
  until the timeout (my interactive test: 500 s). Headless runs had /dev/null stdin already.

## Fixed
- ~/.local/bin/la-cloud is now a /usr/bin/python3 wrapper (backup backups/la-cloud.bak-retry-1120): on a provider error
  (429/502/503/504, exhausted, circuit open, rate limit, timeout) it retries up to 4x on another closed-circuit verified
  model after max(10 s x try, time until that circuit closes, cap 60 s); `--new` again if no tool ran yet, else
  `--continue` the saved session for the -C dir with a "continue the task" prompt. Pinned LA_MODEL (probes, cloud loop
  rotation) is never retried; LA_CLOUD_NORETRY=1 off switch; stdin=/dev/null when not a tty.
- tools/swarm.py bounded(): agent stderr -> lab/swarm-self/agent-stderr.log (capped 2 MB -> 500 KB), stdin /dev/null.
- tools/agy-lane.py log(): cap 2 MB -> 500 KB (log was 2.3 MB of start/wait rc=75 pairs).
- Tests: tests/la-cloud-retry.sh, tests/swarm-bounded-stderr.sh (both pass).

## Verified
- Stub test: provider error after a tool call -> retry on a different model with --continue -> rc 0, JSON passed through.
- Real round: swarm.self_research(6) wrote self-6.md (1.9 KB) and a new SWARM-SELF.md section at 09:05, the first since
  11-19 09:11. (Quality low: mostly Linux/NVIDIA items, rejected in the inbox.)
- agy-run resume (11-19 fix) works: conv 092dff40 slice 1 SUCCESS, eeea5581 slice 2 SUCCESS after two print_timeouts.

## Sources
- https://portkey.ai/blog/retries-fallbacks-and-circuit-breakers-in-llm-apps/ (switch provider on 429 instead of backing off)
- https://dev.to/mudassirworks/why-rate-limits-kill-your-ai-agents-in-production-and-the-patterns-that-actually-work-20n6
- https://prajwalamte.github.io/Production-AI-Patterns/patterns/reliability/circuit-breaker (half-open single probe)
- local: freellmpool route_health.py acquire_many(), aio.py "persistent circuit open"
