- 2026-11-07: exo (https://github.com/exo-explore/exo) checked with the user: only helps with 2+ Apple Silicon devices; the user has one Mac. Skip unless that changes.
- 2026-11-09: OmniRoute (https://github.com/cheaper-inference/OmniRoute, also diegosouzapw/OmniRoute; MIT, ~85k stars claimed). Verdict REJECTED for routing Claude Code / lab traffic. Evidence: (1) the setup guide (https://cdn.jsdelivr.net/gh/diegosouzapw/OmniRoute@main/docs/guides/SETUP_GUIDE.md) says to "connect at least one provider (OAuth or API key)" and create a gateway API key; every request and its prompt would pass through a third-party gateway and then to pooled upstream providers, so prompts leave our control. (2) The "free Claude/GPT" claims rely on pooled provider access, which is a terms-of-service and account-sharing risk. (3) The guide documents no data-destination list and no telemetry statement. (4) The 15-95% savings figure comes from upstream RTK/Caveman benchmarks and OmniRoute's own docs (RTK: 118k -> 23.9k tokens in its sample session; Caveman output ~65% avg); no independent measurement in a real Claude Code session was found (https://github.com/diegosouzapw/OmniRoute/wiki/RTK-Compression, https://github.com/diegosouzapw/OmniRoute/blob/main/docs/compression/COMPRESSION_GUIDE.md). Not installed, so no test run. Separate idea kept open: RTK-style command-output filtering could be tested alone as a lab token-saver (own source, no gateway). Sources: https://dev.co/ai/mcp/omniroute, https://instagit.com/diegosouzapw/OmniRoute/what-is-the-licensing-for-the-omniroute-project/

## x1xhlol/system-prompts-and-models-of-ai-tools (rejected 2026-11-09)
- Repo: https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools (about 144k stars, pushed 2026-10-12)
- What it is: static collections of system prompts and internal tool descriptions scraped from commercial AI products (Cursor, Devin, Windsurf, Claude Code, Lovable, v0 and others). No runnable tool, installer, package or API. Evidence: WebFetch of the repo page (2026-11-09) found only folder names, a README and a LICENSE; no executable content.
- Licence: the repo page lists GPL-3.0, but that covers the repo's own files, not the third-party prompt text it collects. Mirror listings disagree on this.
- Why rejected: nothing to automate or test, so the A/B step has no subject. The contents are proprietary prompts that companies did not publish, so reusing them carries copyright and terms-of-service risk. The lab does not use them.
- Sources: https://github.com/x1xhlol/system-prompts-and-models-of-ai-tools ; https://legost.in/en/open-source/system-prompts-and-models-of-ai-tools ; https://www.sourcepulse.org/projects/2410662 ; https://gitee.com/markhoo/system-prompts-and-models-of-ai-tools

## codegraph (colbymchenry/codegraph) - not installed, 2026-11-09
- What: local SQLite code knowledge graph (Rust parser, MIT) served to agents over MCP (`codegraph serve --mcp`, one tool `codegraph_explore`); installer edits CLAUDE.md and agent configs. No accounts or API keys. Telemetry is on by default (opt-out via `codegraph telemetry off` / `DO_NOT_TRACK=1`). Shell scripts are not a supported language.
- Claimed savings (vendor-run, 7 OSS repos, Opus 4.8): -62% tokens, -44% cost, -88% tool calls. Not independently verified.
- Why not now: (1) our work is mostly small Python/shell tools and logs, not a large codebase where symbol-graph lookup beats grep; (2) the context-mode A/B on runner `claude -p` (lab/CHANGES.md 2026-11-09) is still collecting data, and a second MCP server would confound it and add tool-description tokens to every run; (3) installer rewrites CLAUDE.md/agent configs, which conflicts with our per-role context files.
- Revisit: after the context-mode verdict (METRICS.md "Change review"), and only for a large codebase such as a Wine/DXMT/MoltenVK source tree under lab work (index it there, outside ~/claude-queue, telemetry off).
- src: https://github.com/colbymchenry/codegraph

## sickn33/agentic-awesome-skills (rejected 2026-11-09)
- What: MIT-licensed library of 2,926 generic `SKILL.md` playbooks (+ `aas` CLI / local MCP "AAS Core" for catalog search and plan preview). No account or paid service needed for the core.
- Why rejected: (1) the catalog (2,843 skill dirs listed via the GitHub tree API) has no Wine/Proton/CrossOver/DXMT/D3DMetal/MoltenVK/Steam/Mac-gaming skills; game-related names are only `game-development` (building games) and `unity-ai-game-creator`; the scout's "game diagnostics/fix skills" claim does not hold. (2) Reverse-engineering entries (`ghidra-reverse`, `macos-reverse`, `reverse-engineering`) are generic and we already have the Ghidra MCP and our own RE rules. (3) Skills add description tokens to every run, against the cost-cut goal, and would confound the running context-mode A/B (lab/CHANGES.md 2026-11-09). (4) Plan-preview/MCP install adds a third-party npm package with no matching need.
- Revisit: only if a Wine/Mac-compat skill pack appears; then read that single SKILL.md rather than installing the catalog.
- src: https://github.com/sickn33/agentic-awesome-skills

## morluto/rea (REA, rea-agents 6.8.0) — tested 2026-11-10, REMOVED (not kept)
Source: https://github.com/morluto/rea (MIT). Installed with node@24 via `rea-agents setup --client claude_code --yes` (MCP entry + a skill; both removed again; ~/.claude.json backup at ~/.claude.json.pre-rea-removal).
- Native path blocked: REA's Ghidra provider only accepts Ghidra 12.1.x ("verified with 12.1.4"); the existing Homebrew Ghidra 12.2 (/opt/homebrew/Cellar/ghidra/12.2/libexec) is rejected with `unsupported_version`. Not installing a second Ghidra (user said use the existing one). Rizin/Hopper/IDA paths not usable here without extra installs.
- .NET static path works without Ghidra: `inspect-managed-artifact` on InstallerMessage.exe (x86, IL-only, .NET Framework runtime 2.5) returned clean evidence in one call. Member dump is 280 KB, so it needs grep, not a read.
- For the same answer, `grep -a` on the PE gave the WinRT references directly (Windows.Foundation.UniversalApiContract, Windows.Media.Core, System.Drawing, mscorlib 4.0.0.0). A grep-only check does the same job.
- Verdict: the MCP adds a large tool list to every Claude Code session (against the token rules) and gave no measurable gain over grep/strings and the existing Ghidra MCP. Revisit only if the Ghidra provider accepts 12.2 (REA update) or a Mullion-native question needs a decompiler REA can drive.
- Evidence it was tested: tools/rea/ (npx cache), /tmp/rea-dd2 and /tmp/rea-test-winemetal.so (scratch, safe to delete).

## affaan-m/ECC (2026-11-10): REJECTED for now
Always-loaded skills/agents/hooks and a global installer conflict with the cost cut and the running context-mode A/B; no measured savings; single maintainer; no game-compat relevance. Full evidence: knowledge/ecc-harness-eval-nov10.md. Revisit after the context-mode verdict, and then only by copying single ideas.

## garrytan/gstack (2026-11-10) — REJECTED (scout claim "game compatibility testing" is wrong)
Sources: https://github.com/garrytan/gstack (README), https://augmentcode.com/learn/garry-tan-gstack-claude-code, https://codex.danielvaughan.com/2026/03/30/gstack-garry-tan-production-skills-toolkit/
- Real content: Claude Code slash-command skills for product/eng/design/QA/ship roles (/office-hours, /plan-ceo-review, /review, /qa, /browse, /ship, /canary, /cso, /benchmark). /benchmark = web page load and Core Web Vitals, not game fps. No game, Wine or GPU content in the README.
- Skill count is inconsistent across sources (23 in the About blurb, ~38 in the README tables, 13-31 in reviews).
- Install puts every skill into ~/.claude/skills, so each skill description costs tokens in every session. Conflicts with the user's rule against extra skills.
- Overlaps existing setup (runner, lab, QA via our own tools), so nothing it adds is missing.
- Update check on by default (GitHub requests); outside reviews send code to Codex/Claude under the user's login.
- Free and MIT, no accounts or paid services required. Not tested: no install, to avoid adding skill tokens to every session.
- Verdict: NO. Re-open only if a specific skill is needed for a web task.

## stablyai/orca (evaluated 2026-11-10, REJECTED for now)
Repo: https://github.com/stablyai/orca (MIT, desktop app for macOS/Windows/Linux plus iOS/Android). Sources: README via https://raw.githubusercontent.com/stablyai/orca/main/README.md ; telemetry page https://www.onorca.dev/docs/telemetry
- Fits the rules: MIT; no Orca account ("Orca has no account system"); no paid service in the README; telemetry opt-out exists (Settings > Privacy "Share anonymous usage data", or DO_NOT_TRACK=1 / ORCA_TELEMETRY_DISABLED=1). No piracy angle.
- Why not now:
  1. It is an interactive GUI orchestrator (Chat UI, worktrees, lead/worker agents). Our runner is headless `claude -p` under launchd and already runs parallel lanes (2026-11-09). Orca would add a second scheduler.
  2. It multiplies agent runs on the same Claude subscription. Our goal is lower Claude usage (2026-11-08 cost cut), so more parallel agents works against it.
  3. Games need one GPU: the parallel-agent gain is in research/tests, which the free-model swarm and lanes already cover.
  4. Its CLI/automations can "drive the browser and desktop apps"; that conflicts with the lab's keyboard/OCR rules and the local-AI-off game rule unless sandboxed, and the telemetry network path is undocumented beyond the page above.
- Not installed, not tested (no A/B possible without adding usage). Revisit only if the runner needs an interactive multi-worktree UI for a specific game port, and then with telemetry off and no desktop-control features.

## ponytail (DietrichGebert/ponytail), evaluated 2026-11-10
- Verdict: REJECTED for the lab. Not run here; no lab change applied.
- What it is: a prompt-only skill (skills/ponytail/SKILL.md, AGENTS.md) that makes coding agents write less code. MIT. No account, no paid service. Installed as a Claude Code plugin, which changes the behaviour of every session on this Mac.
- Why not: the lab's bottleneck is game testing and measurement, not code volume. Its gains apply to feature code; the lab's fixes are small env/config changes. Lab code is also governed by the "never lower settings / verify by measurement" rules, which a "write less" prompt does not help with.
- Evidence (sources):
  - Repo README (fetched): https://github.com/DietrichGebert/ponytail
  - Vendor-run benchmark, Haiku 4.5, 12 tickets x4 runs: -54% lines, -20% cost, -27% time, -22% tokens (vendor numbers) — https://pasqualepillitteri.it/en/news/5720/ponytail-ai-skill-less-code
  - Vendor benchmark page, Opus 5.5, 39 tasks: -53% code, -26% cost, -41% time — https://github.com/DietrichGebert/ponytail (page summary)
  - JetBrains independent test (search snippet only; the page returned HTTP 403 to our fetch): measured -15% code, -10.3% cost, -11% time on 80 SkillsBench tasks, Sonnet 5 — https://blog.jetbrains.com/ai/2026/07/ponytail-skill-claude-tested/
- Reopen if: the lab starts generating large amounts of its own code (e.g. the research-to-sweep or patch-try pipelines) and a measured A/B on those shows a fall in tokens with no lost correctness.

## caveman (JuliusBrussee/caveman) — REJECTED 2026-11-10
- Source: https://github.com/JuliusBrussee/caveman (Apache-2.0; scout sweep, 118k stars). Details and sources: knowledge/caveman.md
- Why not installed: it is a skill/plugin, so its description loads into every session (against the cost-cut rules and the running context-mode A/B). Its savings are mostly output tokens; our spend is mostly re-sent input context. The CLI install also turns anonymous telemetry on by default and offers an optional sign-in cloud (Auto).
- Independent evidence is mixed: Claude Code 18.4% fewer total tokens (Sonnet 5, 60 tasks, subscription auth, modeled cost) vs Codex 3.9% (GPT 5.6 Terra). The 65% headline is an average of a 10-prompt API benchmark whose result files are not committed.
- Revisit: only after the context-mode verdict (METRICS.md "Change review"), as a lab-only A/B with telemetry off and no skill installed globally, scored on output tokens and answer correctness.

## thedotmack/claude-mem (2026-11-10) — REJECTED, not installed
Source: https://github.com/thedotmack/claude-mem (Apache-2.0, 115.5k stars, pushed 2026-11-10); README https://github.com/thedotmack/claude-mem#readme (fetched via gh api).
- Sign-in required: installer asks for a claude-mem account (email magic link). Breaks the "no accounts" rule. A `--provider` flag or `CLAUDE_MEM_ONLINE_OPTIN=false` skips it, but the README does not say how that works without an account; not tested.
- Paid path: the "claude-mem observer" starts a 30-day trial behind a checkout that asks for a card. Breaks the "no paid service" rule.
- Cost: an observer model (its own or the user's Anthropic plan) compresses every session. That spends tokens on every run, against the cost-cut goal. Its own pitch is "runs off-plan", a cost-shifting model.
- Data: captures everything the agent does; anonymous telemetry is ON by default (`npx claude-mem telemetry disable`); cloud sync is opt-in. Conflicts with the rule to send no private data to outside services.
- Install footprint: Bun + uv workers, Claude Code hooks, an MCP search server (3 tools), and it can disable Claude Code's native auto-memory. Conflicts with the running context-mode A/B and the per-role context files.
- The vendor's token-savings figures ("~10x") are its own and were not measured here.
- Revisit only if: a fully keyless local observer is documented, telemetry can be off from the start, and a lab-only A/B (lab/CHANGES.md) shows lower total tokens after the context-mode verdict.

## Nutlope/hallmark (rejected 2026-11-10)
Design skill (MIT, 52k stars, Together AI) that builds/lints/audits landing pages and websites (50 themes, photo library, browser lint for "AI-slop" layouts). Fixes nothing in Wine/D3D/Mac game compatibility; the scout's claim ("fewer manual corrections in game fixes") does not hold. Only possibly useful if we ever build a public web page. Not installed; no CHANGES.md entry (no change made). (src: https://github.com/Nutlope/hallmark README)

## addyosmani/agent-skills (rejected 2026-11-10)
MIT, 25 generic engineering-process skills (spec, TDD, code review, CI/CD, frontend, API design), 9 slash commands, 4 personas; install via `npx skills add` or Claude plugin. No account/paid service/telemetry stated. Nothing on Wine/DXMT/D3DMetal/Mac gaming or reverse engineering (debugging skill is a generic reproduce-localize-fix workflow; devtools skill is web-only). Scout's claim ("accelerate game compatibility fixes via RE/diagnostics") does not hold. Adding skills costs per-run tokens with no measured benefit; not installed, no A/B run. Same verdict as sickn33/agentic-awesome-skills. Revisit only if a Wine/graphics-debugging skill appears. (src: https://github.com/addyosmani/agent-skills)

## Panniantong/Agent-Reach (rejected 2026-11-10)
MIT, CLI wrapping yt-dlp/Jina Reader/Exa/bili-cli with fallback lists for GitHub, web, YouTube, Bilibili, V2EX (no login) and Reddit/X/XiaoHongShu (login; it copies the Chrome session of the user's main account). Install is "let the agent run docs/install.md" (uv; PyPI name is a different project). Not installed, README read only. Rejected: (1) the no-login channels we need (GitHub, web) are already covered by gh, WebSearch/WebFetch, kb and free-model fanout; (2) Reddit/Twitter need a logged-in browser session, which breaks the no-account rule; (3) scraping with anti-bot workarounds breaks when platforms change; (4) adds a tool/skill description to every session, against the cost cut and the context-mode A/B. Revisit only if a game-fix source is reachable ONLY through it without login (e.g. YouTube transcripts via yt-dlp alone, which we can call directly). (src: https://github.com/Panniantong/Agent-Reach)

## dragonked2/alphacode (2026-11-10) — REJECTED, not installed
- MIT Rust coding agent, 583 stars, 120 commits. README (https://github.com/dragonked2/alphacode) says the no-key "built-in free model" lane is "designed to work without an API key" but names no model, server, account or telemetry terms: unknown data destination (same reason OmniRoute was rejected). Other providers need their own keys.
- Install is `curl ... | bash`; desktop automation needs macOS Accessibility + Screen Recording grants (security-setting change we must not make unattended).
- Gain over existing stack (free-model pool via fanout/la-cloud/freellmpool, Ghidra MCP, runner) is nil: it is another agent loop, not a Wine/Mac-gaming tool. Revisit only if it documents the free lane's backend and offers a keyless local-Ollama-only mode.

## headroomlabs-ai/headroom (2026-11-10) — DEFERRED, not installed
- Apache-2.0 local compression layer (library, proxy `headroom proxy`, `headroom wrap claude`, MCP server); no account needed, but anonymous telemetry is ON by default (provider/model IDs, OS/arch; env vars disable). Source: https://github.com/headroomlabs-ai/headroom (README, fetched 2026-11-10).
- Its own benchmarks (self-run): 21% code search, 30-57% agent scenarios, >90% only for repeated JSON/log lines; prose compresses little. Compression is lossy in-prompt (originals retrievable via CCR within a TTL). README itself points to a paid Enterprise tier for larger savings.
- Why not now: (1) `wrap claude`/proxy would put every runner `claude -p` call (OAuth login) behind a local proxy: risk of breaking auth/pacing usage reads and the login-failure breaker, and it confounds the running context-mode A/B (lab/CHANGES.md 2026-11-09); (2) our spend is mostly re-sent input context made of prose/system context, where it saves little; (3) telemetry default + HF model download.
- Revisit: after the context-mode verdict, and only the library/`compress()` on bulk JSON/log files we feed to free models (no proxy, telemetry off, in a scratch venv outside ~/claude-queue).

## AsherJN/recall v1.6.3 (2026-11-10) — DEFERRED for the lab, not installed; ideas worth reusing
- Apache-2.0 macOS app (notarized DMG 245 MB, brew tap `asherjn/recall`), Overwatch only. Stack: Wine built from CodeWeavers' CrossOver source + Rosetta + patched DXMT (DX11->Metal). Needs macOS 26.5+, 85-95 GB, a Blizzard account (user-only sign-in), and Input Monitoring permission (a macOS prompt nobody can answer unattended). Overwatch is online with anti-cheat: running a third-party Wine wrapper risks the user's account, and it is not in the lab's games. Sources: https://github.com/AsherJN/recall (README, docs/HOW-IT-WORKS.md, docs/INSTALLATION.md, fetched 2026-11-10).
- Its numbers are self-reported (M1 Pro 16 GB, vs CrossOver 26.3 D3DMetal, 1080p Low): +70% avg fps, 4.9x 1% lows, 95% fewer stutters. Not verified by us.
- Reusable DXMT/Wine ideas for our D3D11 games (try via DXMT sweep, record in notproton-overlay.json if applied): keep Apple lossless texture compression on when a texture is flagged UAV but never written; translate shaders in background at creation and dedupe identical ones; persist pipeline cache and pre-warm the costliest at launch; wake-on-completion GPU waits + frame pacing from the last 96 frames; third swapchain buffer; cheaper fullscreen scale pass; direct HID mouse reads (not relevant to the lab).
- Revisit only if the user asks to play Overwatch, or if its DXMT/Wine patches get published as a separate fork we can diff.

## VoltAgent/awesome-agent-skills (rejected 2026-11-10)
- What it is: MIT link list (README ~244 KB) of 1000+ skills that point to other repos or officialskills.sh pages; it has no code of its own to install.
- Why rejected: (1) a grep of the full README for wine/proton/crossover/steam/vulkan/moltenvk/gpu/game/ghidra found no Mac-gaming, Wine or GPU-compat skills. The only hits were web-game dev (openai/develop-web-game), blender-kiln, a video tool, and morluto/rea, which is already evaluated (tasks eval-rea). The scout's "game compatibility diagnostics" claim does not hold. (2) Skills add description tokens every run, which conflicts with the cost cut and the running context-mode A/B. (3) Same conclusion as sickn33/agentic-awesome-skills and addyosmani/agent-skills above.
- src: https://github.com/VoltAgent/awesome-agent-skills

## NousResearch/hermes-agent (2026-11-10) — REJECTED
- Verdict: general-purpose self-improving agent (TUI, Telegram/Discord/Slack gateways, cron, subagents, skills). Scout claim "automates game diagnostics and native porting research" is wrong: README says nothing about games, Wine or compatibility.
- Needs model-provider credentials (Nous Portal subscription, OpenRouter, OpenAI or own endpoint): breaks no-account / no-paid-service rule, or duplicates our runner + free-model swarm + wiki. Installer is `curl | bash`; messaging gateways need accounts. Telemetry not documented.
- Not installed, nothing to measure; no lab/CHANGES.md entry.
- Revisit only if it gains a documented keyless local-model mode AND a game-compat workflow we lack.
- (src: https://github.com/NousResearch/hermes-agent README, fetched 2026-11-10)

## mvanhorn/last30days-skill (2026-11-10) — REJECTED
Repo https://github.com/mvanhorn/last30days-skill (MIT, v3.34.1). Multi-source research skill (Reddit/X/YouTube/HN/Polymarket/web) synthesized by the host Claude.
- Test (scratch /tmp/l30, HOME isolated, no install): topic "Dragon's Dogma 2 Mac CrossOver DXMT", keyless sources only. Result: Reddit HTTP 403 Blocked, HN 0 stories, keyless web "unavailable", 0 evidence items in 9.6 s.
- Inside Claude Code it refuses retrieval without a `--plan` (the host Claude must write the plan and synthesize), so it costs Claude tokens, against the cost cut and the free-model-first rule.
- Useful sources need keys/logins (Brave/Serper key, X browser session, ScrapeCreators, yt-dlp+Bluesky password) -> breaks the no-accounts rule. Installing as a skill adds a description to every session (conflicts with the context-mode A/B).
- Our swarm (GAME-RESEARCH.md, research-to-sweep) already covers game-specific searching with free models.

## context-mode (2026-11-11, A/B closed: no clear win -> OFF)
Runs 2026-11-09..11 from runner.log ctxmode= + logs/*.jsonl total_cost_usd (on n=32, off n=97; task mix differs, not randomized).
- lab haiku: off $0.055 (n13) vs on $0.028 (n20), turns 8.1 vs 9.4 (confounded by task mix/time)
- lab sonnet: off $0.126 (n10) vs on $0.270 (n5), cache_create 23k vs 39k, turns 5.3 vs 15.4 (worse)
- ops haiku: off $0.071 (n17) vs on $0.015 (n4); ops sonnet: off $0.335 (n23) vs on $0.279 (n3, too few)
- No hook-errors.log, no tool breakage seen; 1 error on sonnet-lab on-arm (off arm had 5).
Verdict: mixed/inconclusive, sonnet lab (where cost matters) worse -> tools/context-mode/OFF touched. Not offered for user sessions.

## 2026-11-11: mcptoon (activeing123/mcptoon) — REJECTED (not installed)
- Claim: on-demand MCP schema retrieval, 71,929 -> 581 tokens (-99.2%, synthetic 255-tool sample); zero deps, pure Python, Apache-2.0, no account/paid service. (src: https://github.com/activeing123/mcptoon README)
- Why no fit: Claude Code here already defers MCP tool schemas (the session lists tools by name only and loads schemas via ToolSearch), and the runner's per-role context slices already cut the rest. Our baseline MCP schema load is small (freellm, ghidra, docs: all deferred), so the 99% saving applies to a cost we do not pay. Runner cost rise was task mix (Opus audits/deep dives), see CHANGES.md 2026-11-08.
- Risks: `quickstart`/`sync` rewrite agent configs across 103+ clients (same objection as codegraph); adds a gateway process in front of tools; README is promotional (star requests). Not tested: no measurable benefit to test against, so no keep/revert A/B was run.
- Revisit only if we enable many always-loaded MCP servers.

- awesome-ralph (snwfdhmp) 2026-11-11: link list for Ralph loops; already covered by our runner/sweeps. knowledge/awesome-ralph-eval-nov11.md

## awesome-claude-code-mods (karanb192) — rejected 2026-11-11
Catalogue (8,204 mods, "independent scan, not official") of Claude Code mods (JS/TS plugins that change the interface; needs Claude Code 2.1.287+, Node 18+). Install is `/plugin install mod-finder --marketplace karanb192/awesome-claude-code-mods` plus `/reload-plugins`. README only read; nothing installed. No accounts or paid service needed.
Rejected: (1) it is a directory, and the README claims no token savings; (2) the relevant mods are interactive-UI (flightdeck, lot-map, status lines) and the runner uses headless `claude -p`, so they do nothing there; (3) cache-tax warms the cache with real tokens and needs a 1 h cache, which costs usage rather than saving it; (4) plugins add load to every session, against the cost cut (same reason as the context-mode A/B, lab/CHANGES.md 2026-11-11); (5) no game-compat relevance.
Revisit only for a single named mod if a measured gap appears in METRICS.md. (src: https://github.com/karanb192/awesome-claude-code-mods)

## soju (BCD1210/soju) — 2026-11-11
Rejected for the lab: second Wine stack that installs its own bottles and can change Steam setup (user's own Steam games); not installed. Details and sources: knowledge/soju-eval-nov11.md.

## Heroic Games Launcher (evaluated 2026-11-11, scout popular-tools find)
- Verdict: REJECTED for the Proton claim (the scout's reason is wrong). Revisit only if Heroic ships Proton for macOS.
- Evidence: Heroic FAQ says Proton "allows running Windows games on Linux" and never mentions macOS; the macOS Wine options are Wine-Crossover (Gcenx winecx, "based on Crossover 23"), Wine-Staging/Devel (Gcenx), D3DMetal/GPTK (Apple Silicon only), DXMT, and CrossOver (paid, third-party, "not officially supported by Heroic"). Source: https://www.heroicgameslauncher.com/faq ; https://github-users.yhajoa.workers.dev/Heroic-Games-Launcher/HeroicGamesLauncher/wiki/Using-Heroic-on-a-Mac-computer
- Overlap: Heroic on macOS only wraps the same Wine/CrossOver/D3DMetal/DXMT layers the lab already runs directly (NotProton, CrossOver, Gcenx builds), so it adds a launcher layer and no new compat layer.
- Not tested: no install, no game launch (lab rules; no game run was requested). Test would need the lab's game slot and is not worth it for a launcher with no new layer.
- Sources: https://github.com/Heroic-Games-Launcher/HeroicGamesLauncher ; https://www.heroicgameslauncher.com/faq ; https://support.codeweavers.com/heroic-games-launcher-in-crossover

## Ebony-Vinyl/dsh-our-free-model (evaluated 2026-11-11)
- Verdict: REJECTED. It is a plugin for "dsh" (DeepSeek Harness, another client), not for Claude Code or our runner; nothing to install into the lab.
- Evidence: README_EN says the "free" models are just OpenCode's Zen gateway (opencode.ai) and Kilo AI's public free pool (kilo.ai), plus a 76-provider list needing the user's own keys. Kilo model cards state prompts may be logged. Free usage is counted per egress IP and one 429 opens a 6 h breaker; it ships an exit-proxy (mihomo) to dodge that. "No usage cap" is therefore false in practice.
- Overlap: our freellm pool already routes keyless free models (including Kilo); its OpenAI-compatible local port and token savers (RTK compaction) duplicate freellm and context-mode work. No new model access.
- Risk: owner-pushed announcement feed and in-app self-update (remote code path) running in a client; rate-limit evasion via proxy rotation is not something we should adopt.
- Not tested: no install (no host app; nothing to measure). 70k stars/trending look inflated by a QQ-group promo repo; unverified.
- Source: https://github.com/Ebony-Vinyl/dsh-our-free-model (README_EN.md)
- 2026-11-11 Silo (mikaelhug/Silo): REJECT, same Wine+GPTK+DXMT stack as ours in a GUI, needs Apple ID/Steam login, self-update; kept 2 ideas (D3DMetal has no D3D10; per-exe AppDefaults DLL routing). knowledge/silo-eval-nov11.md

## ComposioHQ/awesome-claude-skills (rejected 2026-11-11)
- What it is: Apache-2.0 curated list (README ~40 KB) of Claude skills/plugins, plus a promoted "connect-apps" plugin that needs a Composio account/API key and routes actions through Composio's cloud MCP gateway.
- Why rejected: (1) grep of the full README for wine/proton/crossover/directx/d3d/vulkan/metal/game finds nothing relevant (only "Proton" = Mercury MCP, a team-agent tool); (2) the headline feature needs an account + API key (RULES: no accounts/paid service); (3) duplicate of already-rejected skill catalogues (VoltAgent, sickn33, addyosmani); no game-compat skill to accelerate fixes.
- Not tested: no install, nothing to measure; no change to lab/CHANGES.md.
- Source: https://github.com/ComposioHQ/awesome-claude-skills

## TLin-Y/SteamAnyAspectRatioMods (rejected 2026-11-13)
- What it is: MIT repo (57 stars) of 135 per-game aspect-ratio/ultrawide ASI plugins (mostly Lyall's), loaded via Ultimate ASI Loader; works under Wine/Proton. No account or payment.
- Why rejected: (1) it fixes ultrawide/FOV stretching in specific games, not NotProton/CrossOver display distortion; (2) none of the 135 Steam appids match any lab game (checked against lab/<appid> dirs; DD2 2054970 is not listed); (3) the M1 Max's 16:10 panel is not an aspect-ratio problem and ASI patches do not raise fps.
- Not tested: no install, nothing to measure; no change to lab/CHANGES.md. Revisit only if a lab game from its list (e.g. RE2/3/4, Palworld, MH Rise, P5R) shows letterboxing/stretching.
- Source: https://github.com/TLin-Y/SteamAnyAspectRatioMods

## Paritok-4b-v1 (2026-11-13)
REJECTED: lossy token-compression proxy (122->109/300 SWE-bench solved), needs local 4B model + ANTHROPIC_BASE_URL proxy; see paritok-eval-nov13.md. Source: https://github.com/Paritok-official/paritok-4b-v1

## nWave (https://github.com/nWave-ai/nWave) — REJECTED 2026-11-13
- MIT, Python 3.11+, `uv tool install nwave-ai`. It is a delivery-workflow/role-prompt framework (`nwdes` handoff records, briefs, review packets) that installs INTO a coding host (Claude Code, Codex, OpenCode, Cursor...). It supplies no models; the host runs them.
- Scout's reason ("free keyless agents reduce Claude dependency") is wrong: it adds no free model. Installing into Claude Code adds agents/skills/hooks, i.e. more context tokens per run, against the token-cost rules. Optional remote TYPESAFE_API_KEY (Jev) service is not wanted.
- Not installed; nothing to keep/revert. Nothing game-specific (no Wine/Mac porting help). (src: https://github.com/nWave-ai/nWave README)

## MacGacha (deruta74/MacGacha, GPL-3.0, pushed 2026-11-17) — REJECTED 2026-11-19
- Launcher only for Genshin / Honkai: Star Rail / ZZZ; needs a HoYoverse account login (user-only) and launches the games via anti-cheat workarounds (jadeite, Steam launcher shim) that "may conflict with the ToS ... a ban is possible" (README lines 113, 124). Anti-cheat bypass is off-limits for the lab; not usable for other games. Not installed, nothing changed. (src: https://github.com/deruta74/MacGacha README)
- Only possibly useful piece: its own "MacGacha Wine 11.22" source build (release wine-11.22-macgacha-1.0, includes upstream crypt32 fix, fork base dbc-hbin Wine 11.20). Could be A/B'd as a runner for non-anti-cheat games; not queued (no failing game needs it). (src: same README line 77)
- Earlier note: knowledge/oct29-launcher-wave-cpuid-framegen.md, knowledge/macos26-27-prefix-init-and-d3dmetal-occlusion-nov16.md
- RocketRide (rocketride-org/rocketride-server): parked 2026-11-20, see knowledge/rocketride-eval-nov20.md

## siliconium (sirdankdabs/siliconium), rejected 2026-11-20
- Verdict: REJECTED, not tested on this Mac.
- The scout note said "native Apple-silicon builds". The README says otherwise: it is a Wine engine (built on Wine, DXVK, DXMT, MoltenVK) run through Rosetta 2, with Plutonium, IW4X and BOIII/Ezz as game clients. It is translation, like NotProton and CrossOver, so it adds no native speed-up. (src: https://github.com/sirdankdabs/siliconium README; https://github.com/sirdankdabs/siliconium/blob/main/README.md)
- Its own FPS table (M1 Pro, 2560x1440) is the only performance evidence; it was not reproduced here.
- Rule conflict: the README credits Steamless (atom0s) and a "Steam API replacement" and offers "offline campaign tools" (DRM removal). The lab must not use DRM-removal tools (RULES.md). Plutonium/IW4X/BOIII are unofficial online clients.
- Overlap: Windows-game translation is already covered by our NotProton/CrossOver lane. Its useful parts (x87sidecar, DXMT, DXVK-async) are already on the watch list via knowledge/ notes from 2026-11-20 (x87sidecar, nvmac).
- Sources: https://github.com/sirdankdabs/siliconium ; https://github.com/athei/x87sidecar ; https://github.com/Lifeisawful/rosettax87 (credited in README)

## therealjkvalentine/i76-everywhere (evaluated 2026-11-24, scout popular-tools find)
- Not native: it is a patch kit for the original 1997 exe, run on Mac through Wine (Sikarugir Wine 10). It needs a GOG copy of Interstate '76, which the user doesn't own (not on Steam; Heroic GOG library empty). Nothing to test, nothing installed.
- Reusable Wine registry/env notes for old DirectDraw games: knowledge/i76-everywhere-eval-nov24.md.
- Sources: https://github.com/therealjkvalentine/i76-everywhere ; .../docs/guides/MAC-BUILD.md

## uucz/moyu (evaluated 2026-11-24, scout popular-tools find)
- Anti-over-engineering rules + Node diff linter / Claude Code Stop hook (blocks turn end if score > 6). Doesn't reduce Claude calls (scout's reason wrong); own benchmark: pooled LOC change not significant (p=0.25), gains mostly on Haiku 4.5/Sonnet 4.
- Offline test on last 12 triptych commits: 10 scored 0, max 5 (never would block); only hits were false positives (new feature files, test dir not recognized). Not installed. Details: knowledge/moyu-eval-nov24.md.
- Sources: https://github.com/uucz/moyu ; .../benchmark/results.md ; .../linter/README.md
