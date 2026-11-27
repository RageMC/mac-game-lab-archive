---
type: tool
title: caveman (JuliusBrussee/caveman)
status: rejected
updated: 2026-11-10
---
# caveman
Verdict: rejected for now (see knowledge/rejected-tools.md).

What it is: terse-output skill/plugin for coding agents ("say less, read less"). Compresses replies and some tool output (logs, JSON, test output). Install: `npx @caveman-ai/cli@latest` (Node 22.13+), or `npx skills add JuliusBrussee/caveman -g`, or a Claude Code plugin marketplace add.

Sources:
- https://github.com/JuliusBrussee/caveman (README: license Apache-2.0; claims 33.2% fewer input tokens over 54 Claude Code runs; 54% cheaper with Auto on 85 tasks; telemetry on by default; Auto needs sign-in)
- https://pantheon-org.github.io/agentic-context/analysis/juliusbrussee-caveman/ (65% is "as reported"; measured output median ~50–53% by char proxy; "No fidelity measurement"; single run per prompt)
- https://dev.to/feed/barufa (post "Caveman Saves Tokens by Doing Less, Not Just Saying Less": Claude Code 1,595,199 -> 1,302,271 tokens (-18.4%), Codex CLI -3.9%; 60 tasks x 3 runs; cost modeled)
- https://dev.co/ai/frameworks/caveman and https://pantheon-org.github.io/agentic-context/benchmarks/juliusbrussee-caveman/ (reproduction harness; results not committed)

Why rejected: always-loaded skill cost per session; savings mostly output tokens while our spend is re-sent input; telemetry default; confounds the context-mode A/B.
