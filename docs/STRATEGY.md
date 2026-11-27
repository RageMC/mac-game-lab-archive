# Research strategy (runner-maintained; full history in archive/STRATEGY-*.md)
Trimmed 2026-11-07 (was 9.8 KB; removed lines in archive/STRATEGY-removed-20261107.md). Older rounds: archive/STRATEGY-full-20261101.md, archive/STRATEGY-pre-upkeep-20261103.md.

## Productive angles
- GitHub issue/PR trackers via `api.github.com search/issues` with `updated:>2d` on MoltenVK, 3Shain/dxmt, NotProtonNot/NotProton, d3dmetal/crossover/sikarugir/kosmickrisp terms.
- Keep only wrapper/fix repos; skip recomp/decomp/ghidra-mcp/rexglue/xenonrecomp/n64recomp/launcher noise.
- READMEs and docs/ of small wrapper repos (Voile, trackmania-mac, Cellar, runeon-dxmt, steam-wine-macos27, WineForge, Wyn) give measured env/workaround facts.
- Single pages via `la` web_fetch are cheap (Phoronix, LunarG, GamingOnLinux, Carette blog, Uncork mouse numbers).
- Watch-check first: spend model time only on CHANGED items.


## Dead ends (recheck after 2026-11-04)
- Generic web searches: r/macgaming, AppleGamingWiki, CodeWeavers blog (403), ProtonDB, "anti-cheat CrossOver", "CX 27 Steam fixes", CX26 per-game lists.
- Repo searches with `pushed:>` and generic "KosmicKrisp + Wine" / "d3dmetal" repo searches: saturated. Use search/issues.

## Open questions and search ideas
- CrossOver 27: Preview notes after 20261015; Unity6 pointer shim need on CX 26.3; does CX27 keep 32-bit bottles; MetalFX frame-gen with DXMT; Rosetta retirement (macOS 28, late 2027).
- KosmicKrisp vs MoltenVK under Wine on M1: benchmarks; KK GitLab issues on indirect-count/compute codegen.
- winemac raw mouse (GCMouse/event tap) vs NSEvent coalescing; CGEventPostToPid background clicks.
- Steam: launch-option chooser without UI (`steam://launch/<appid>/dialog`, localconfig.vdf remember-choice); "AutoUpdateBehavior HighPriority"; stuck-paused downloads (grep content_log "update canceled", StateFlags 1026).
- Launcher auto-click: "winemac.drv accessibility AXButton", Vision OCR button location.
- Steamworks docs for store appdetails `platforms`/`type`; steamdb app type for the 23 unknown appids (cc=us&l=en does not fix success:false). Confirm ProtonDB endpoint against protondb.com, not third-party code.

- (2026-11-07) Hangs under DXMT/Mullion that look like "threads wait on a Metal queue forever": first check for a
  faulting unix call (Wine handle_syscall_fault unwinds past dispatch_sync). Search ideas: "MTLBinaryArchive
  serializeToURL crash macOS 27", "handle_syscall_fault dispatch_sync wine macOS", Mullion PRs touching
  _MTLBinaryArchive_serialize; open Mullion PRs daily (PR #175 archive shards). Measured DD2 targets: ComputerBase article 87472 page 2.

## Method notes
- DXMT fork tests under CX: confirm the loaded d3d11 (CX_DEBUGMSG +module SizeOfImage), or you are testing the bundled DXMT.
- Smoke test: launch, wait N s, check process alive + crash log, record in GAME-COMPAT.
- Cross-check any number the runner acts on against a second source; "impossible" readings are parse bugs.
- Usage endpoint: 307 HTTP 429s seen; use backoff from api-429 notes.
- Self-review at most once per 24 h unless a regression or new goal appears; tools/self-metrics.sh first.
- Every fix needs a test line in tests/tests.list or a NEEDS-USER check.
- Lab hand-offs citing a macOS prompt: first check whether our own tools caused it (`lab/shot-daemon.log` "refused", run logs grep `tell application`). A lab download "stalls": check console_log for "Shutdown" before blaming the network.
- Read big files via `la`/digests or narrow reads; the read guard blocks big whole-file reads.

## Standing leads
(Archived 2026-11-09 to archive/STRATEGY-standing-leads-20261109.md; rule-type bullets also live in RULES.md / USER-CONTEXT.md. Open search ideas: mesa-wine-gl docs.mesa3d.org KK page; MTLBinaryArchive getBinaryDataForKey hang; Mullion PRs for perf A/B; DD2 settings skipping visibility buffer.)

## Search ideas (older ones 11-07..11-11 in archive/STRATEGY-ideas-20261115.md)
- Karpathy LLM-Wiki follow-ups: qmd-style local search over wiki pages; Obsidian graph for orphans; agent-memory papers on contradiction/staleness detection; "Bases"/property views (kepano) for filtering by status/tool/game.
- AFlow (arXiv 2410.10762) full method (MCTS over workflow code, score feedback) if epsilon-greedy variants (tools/swarm_roles.py) plateau; MetaGPT SOP role documents for more roles (provider_hunt is already a strict row format).

## Search ideas (recent)
- 2026-11-20 round: short keyword repo searches (dxmt macos, kosmickrisp, moltenvk wine macos pushed:>6d) found nvmac/x87sidecar/vk-ngx-metalfx/rawr-silicon/siliconium; ports/wrappers by individuals are the current vein. Next: athei/x87sidecar issues, plutonium-mac-aio, Mesa MR 46529 comments.
- 2026-11-20 search ideas: "x87sidecar wow64cpu 32-bit CrossOver"; athei/wine-build cx-*-patched branches vs CX wow64cpu; Sikarugir Wine 10.0 32-bit mode; owned 32-bit x87-heavy Steam games for a before/after fps test.

- 2026-11-20 x87 32-bit: synthetic loop misses the hook for 32-bit on both CX and Sikarugir Wine 10.0; check ROSETTA_X87_PATH (Gcenx 10.0 HACK) and decode X87_PROFILE for the 32-bit block.

- 2026-11-20 round (haiku): repo search with short keywords (dxmt macos, kosmickrisp, x87sidecar, d3dmetal crossover, moltenvk wine, sikarugir) gave only 5 new repos; most hits already known. Next: GitHub search pushed:>3d for "sikarugir" and "hadron" forks; athei/x87sidecar issues; Warframe D3DMetal results (Javiergptrd).
- 2026-11-20 oversee: when a free-model job "writes nothing", read lab/swarm-self/agent-stderr.log first; search "<proxy> half-open circuit single model fallback" / "agent retry 429 switch model resume" for resilience patterns.

- 2026-11-20 self-review: search "statusline rate_limits json claude code" and "claude code /status polling oauth usage shared limit" for a no-poll usage source; "x87sidecar 32-bit hook Gcenx" for the lab trial.

## 2026-11-20 rounds (archived)
- GitHub pushed:>N-days short-keyword searches now saturated (2 of ~30 new); web angle open: GPTK 4 same-settings M1 Max results. Comparison class: M1 Max ≈ RTX 3060 Laptop (knowledge/m1max-comparison-class-nov20.md). Full text: archive/STRATEGY-rounds-20261120.md
- 2026-11-20 (late): web search on Wine mailing list (list.winehq.org) found MR 6866 for CS2 gs blocker; angle "winehq gitlab MR macOS <symptom>" is productive for engine-level blockers. Next: Wine MR 8101 follow-ups; Burst/Rosetta SIMD bug in CS2.
- Before queuing a single-game task: `tools/game-lab.py owned "<name>"` (no model); unowned games go to ~/src/GAME-COMPAT.md as one line, not a task. (2026-11-20)

## 2026-11-20 round
- Productive: repo searches "kosmickrisp+wine", "dxmt+macos+game", "mullion+wine+metal" with pushed:> 14 days (new finds: Kelter, truwa/doom2016-launcher, MetalVR). Check each hit against SOURCES.md with grep -F.
- Dead end: "crossover+bottle+script" (no results). Generic web search for 2026 fixes: mostly CodeWeavers forum posts.
- Watch for lookalike repos cloning a project's name (Mullion); verify the owner before using anything.
- Next: Kelter layer config; KosmicKrisp DOOM 2016 on macOS 26 fps; Mullion lookalike check on releases.

- 2026-11-20 self-review: search "claude code oauth usage 429 retry-after" and "oauth refresh 401 headless" on claudeissues.com and github.com/anthropics/claude-code to catch upstream fixes for the usage poller.

- (2026-11-21) New angle: repo searches for "maclauncher"/"procrastinine" and agent-profile repos (wiesson/mac-gaming) found KK+vkd3d-proton path. Next: procrastinine/maclauncher-builds releases daily, KOSMICKRISP.md "Compatibility with MoltenVK" section, M1-class results for KK.

- 2026-11-21 round 2: GitHub pushed:>10d searches return mostly unowned native ports (sims-legacy, generals). Productive: web search "CrossOver 26 ... GPTK" -> CodeWeavers forum threads on GPTK 4 graft. Next: check if lab tests GPTK 4 D3DMetal on games crashing under 3.0 (JWE1/2 owned? verify); winehq MR 9579/10419 status.
- 2026-11-21: when free-model answers drop, check ~/.config/freellmpool/route_health.json provider `p/*` circuits and failure_class before blaming models; per-message fan-outs must cap per provider (keyed quotas: OpenRouter 50/day, Cohere trial 1000/month).

## 2026-11-21 round 3
- Productive: "gptk+pushed:>10d" repo search found Lightscale; "dxmt+pushed" found ED-UP-Mac. Dead: d3dmetal/moltenvk/wine-arm64 short queries (no new). SCOUT.md was empty (scout idle?).
- Next: third-party Lightscale reports; Arm NSS on Metal; MetalGoose (Stallion77RepoOfficial) comparison; Elite DXMT planetary-gen crash fix thread.

- 2026-11-23: for aged queue entries, replay the real task against a temporary copy of the router's lane directories with the historical usage snapshot. Check priority, slot availability and delegate eligibility independently.

- 2026-11-23 supervisor search ideas: exact Wine runner build plus the known title and startup symptom, official backend capabilities by CrossOver release, and FEX hardware TSO support by runtime and fork. Require a matching artifact or upstream source before turning these into sweeps.

- 2026-11-24: for "same settings" benchmarks of older titles with no review-site GPU test, search YouTube "<GPU laptop> <game> benchmark" + PCGH "Grafikkarten-Benchmarks" + gamegpu.com; for CrossOver add-on tools (Lightscale etc.) read their GitHub issues for Preview/NotProton support before trialling.
- 2026-11-24: for old (1997-2003) DirectDraw/Glide games, search the game-specific fan patch kits on GitHub ("<game> Apple Silicon Wine", "dgVoodoo Wine macOS"); their MAC docs carry exact registry keys and Wine crash addresses. Check the store first (GOG-only games can't be tested without the user's purchase).
- 2026-11-24: when a 41303 (Wine 11.21) runner crashes ~1 min in with 0x7ff0.. pointers, search MacGameFix engine/patches/wine-11.21/ first (patch 0038 low-allocations); for unreleased NotProton fixes, list NotProton branches (plugin-pt3) and MacGameFix app/notproton-plugins/ORIGIN.md.
- 2026-11-24: for scout "token-saving"/"lean code" AI tools, check whether they cut model calls/tokens or only reshape diffs; run their linter offline on the last ~12 triptych commits (`git show <c> --format= | tool --stdin`) before any hook install.

## 2026-11-24 round
- New productive angle: GitHub repo search with "moltenvk wine macos", "kosmickrisp wine", "macos game wine patch" (pushed in last 7 days) surfaced 6 new repos.
- Dead end: CodeWeavers/WineHQ search for Star Trek Armada Mac (only Linux reports).
- Open: MetalVulkan releases (DXVK 7.0+), GPTK Patcher DLSS->MetalFX results, Vaelos CS2 DXMT routing vs upstream DXMT.
