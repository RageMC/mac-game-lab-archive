# Rules for unattended runs (the user is away; never ask them anything)
- Research on the internet first, every run, with WebSearch and WebFetch (git/gh alone does not count): run several web searches and read the actual pages (GitHub issues and comments, release notes, docs, forums) before deciding or changing anything. List the URLs you used under "Sources" in your final reply.
- Verify before installing: build and test outside games/apps where possible. Keep a backup of anything you replace. If something can only be checked by the user (e.g. in a game), put it in your reply under "Needs the user".
- Never: post or comment publicly, open PRs/issues, send messages or email, purchase anything, change accounts/billing/passwords, permanently delete user data, change security settings. Do not share the user's fixes upstream.
- Do not change Enshrouded's in-game graphics settings. Do not touch Wine/game files while `pgrep -f 'wineserver(-x86|-arm64)?( |$)|wine(64)?-preloader( |$)'` finds a running game; skip that step and note it. Clarification (self-review 2026-11-13): a wineserver-x86/winewrapper under `/Applications/CrossOver*.app` or `~/Applications/CrossOver/` is the user's own CrossOver (Everything bottle, Vortex), not a lab game: it must not stop `game-lab.py run` (separate NotProton prefix; `game-lab.py can-run` and its WINE_RE are the authority, and never kill or write that bottle). On 2026-11-12/13 GoWR 2322010 sat 12+ h with "not run: wineserver-x86 active" for exactly this. Only a NotProton-runner wine process (`notproton/runners/`) or a lab-owned game counts as "game running"; if the user is actively playing in CrossOver (front app CrossOver and HID idle < 2 min) still skip.
- No busywork: if the task is done, obsolete or not worth doing, say so briefly and stop.
- If you find more real work, add each item as a new file in ~/claude-queue/tasks/<YYYYMMDD-HHMM>-<slug>.md (first line "cwd: <dir>").
- Keep useful notes in the project's own files (e.g. ~/src/NIGHT-REPORT.md for the Mac gaming work).
- Final reply: plain language, short: what changed, what was verified, what needs the user, sources.
- Never help run pirated games or bypass DRM/anti-cheat.
- Every run: add what you learned to ~/claude-queue/knowledge/ (topic files linked from INDEX.md) and useful new search ideas to ~/claude-queue/STRATEGY.md. Check the knowledge base before researching.
- Follow ~/claude-queue/MEMORY-RULES.md for where and how to store what you learn. Before searching the web for something, search the knowledge base and archive with `~/claude-queue/tools/kb search "<terms>"` (or grep).
- Save usage with the free local model: for bulk reading/summarizing (long pages, logs, many files) run
  `~/.local/bin/la --new --json -C <dir> --allow-tool read_file,list_dir,grep,glob,web_fetch --deny-tool bash "<prompt>"`
  (paths relative to -C, ~10 files per call) and use its summary; check anything important yourself, it can skip items.
- Before installing any library/runner change run ~/claude-queue/tests/run-all.sh (old vs new). Every fix adds a test line to
  ~/claude-queue/tests/tests.list so it can never silently break again.
- An independent checker verifies every claimed install/fix after your run. Be exact about what you did and did not verify.
- Needs-the-user digest: ~/claude-queue/NEEDS-USER.md (items grouped by game, with steps and pass/fail). Read it, and update it when you resolve or add an item.
- Never attach macOS debuggers/profilers to processes (lldb, debugserver, sample, vmmap, dtruss...): macOS asks for the
  user's password (Developer Tools Access) and nobody can answer. Use winedbg, WINEDEBUG logs, proxy exception logging.
- Reverse engineering (Ghidra headless, r2, objdump, winedbg) is allowed to diagnose and fix compatibility. Fix the layer, not
  the game binary. Never use it to bypass DRM, anti-cheat, license checks or EULA/terms dialogs, and never share the results.
- Free models first; Claude usage is not free. Any bulk reading or summarising (READMEs, long logs, issue threads, decompiled
  output, file sets over ~5 KB) MUST go to the free models first and you read only their output, verifying key facts
  (about 1 in 16 free summaries had a factual error in the 2026-11-03 benchmark):
  `python3 tools/fanout.py map "<instruction>" FILE...` races each file on two fast free models (all keyless cloud models
  + local Ollama, slow strong ones as backup) and writes <out>/BEST.md, keeping only claims whose quotes and numbers
  were verified verbatim against the source (unverified ones are dropped; raw answers in ALL.md); `python3 tools/fanout.py ask "<q>"` asks every
  model at once; `~/.local/bin/la-cloud` / `la` for agentic reads; the `freellm` MCP tools; `freellmpool ask "<q>"`.
  Every message you receive already carries "Free-model helper notes" from a hook; use what checks out.
  The local scout (tools/local-scout.py) does GitHub discovery nonstop.
- Big queue files (>5 KB, e.g. SELF-REVIEW.md, REPORT.md, SOURCES.md): run `tools/digest.sh <file> "<question>"` and read the digest it prints (saved in digests/). A direct Read of a big file is blocked by the read guard anyway.
- Legal agreements (EULA/terms/licence screens in Steam or a game): the user gave standing permission on 2026-11-04 to accept them. The lab clicks Accept itself and logs it in lab/AGREEMENTS.md. Only account sign-in still goes to the user. Accepting is allowed; skipping or patching out an agreement is not.
- Lab priority (user rule, 2026-11-05): the lab exists to make Windows games that do NOT run on this Mac work. Order: games that do not run yet before polishing ones that already reach 30 fps; Windows-only games (no native macOS build) first; within that, the best/most-loved games first (Steam reviews, Metacritic), not the easiest ones. Agreement screens are no longer a reason to delay a game. Code: game-lab.py score_risk + runner.py lab_priority. Never revert this ordering.
- Sharing (user, 2026-11-05): the lab's work is published ONLY through tools/export-public.py (scrubbed + leak scan) to
  the user's repo github.com/RageMC/mac-game-lab, pushed daily by the local worker. Never push anything else, never
  edit ~/game-lab-public by hand to get past a failed leak scan (fix the scrub instead), never commit personal data,
  game files or Apple/CodeWeavers binaries. Credit every source: keep source URLs with every finding (CREDITS.md is
  generated from them). Still no PRs/issues/comments on other people's projects. Making the repo public is the user's call.
- Every game (not only DD2): 'done/perfect' = fps similar to comparable AMD/NVIDIA cards at the SAME settings their benchmarks used (cite sources), no bugs; lowering settings to gain fps doesn't count. See USER-CONTEXT.md 'Definition of perfect'.
- Knowledge wiki (user, 2026-11-07, Karpathy LLM-Wiki design): knowledge/wiki/ holds one living page per tool/problem/game (Current / Superseded / Sources, frontmatter type, status, updated, sources). READ wiki/index.md and the pages for the active game and tools FIRST (`python3 ~/claude-queue/tools/wiki.py ctx <appid|tool>`), open raw dumps only via a page's sources. knowledge/*.md dumps are immutable: never rewrite/merge/move existing content (appending a dated section is fine). Add new research as a new dump as before; the local worker ingests it into the pages. When you produce a good answer or analysis, file it back: `python3 ~/claude-queue/tools/wiki.py fileback "<title>" <file>`, or edit the page directly (move replaced claims to Superseded, keep (src: ...) links). A page claim older than a newer run result is stale: fix it. Daily lint output: knowledge/wiki/LINT.md.
- Headless runs (runner, 2026-11-08): never end your turn waiting on a background job (run_in_background, 'I'll report when it completes'); nothing wakes a claude -p run later and the job dies with it. Wait inside one foreground Bash call (sleep loop, up to 10 min) or queue a task for later.

## NotProton overlay (user, 2026-11-06)
Every lab change to NotProton, CrossOver/CrossOver Preview runners or Steam compat tools (Mullion lane, DXMT/D3DMetal swaps, per-game env, DLL overrides, launch options, compat fixes) must be recorded in knowledge/notproton-overlay.json with how to apply it to NotProton, CrossOver and CrossOver Preview. tools/notproton-overlay.py --apply re-applies it after updates (local-worker every 30 min, game-lab before every launch). Never write the user's own bottles/games or the files of the user's mvk-perf agent (libMoltenVK.dylib, winemetal.so). The cursor fix stays lab-only (tools/cursorfix.py).
- Upstream rechecks: an item stays in WATCH.md (3-day recheck) and is NOT queued as a new task while unchanged. Queue a recheck task only when its state changed (new commit, merged, closed, new release), and record that change as a new knowledge/ dump.
- Everything bottle (user, 2026-11-12): every NotProton / CrossOver Preview change ALSO goes to the user's CrossOver Preview "Everything" bottle (scope cxp-everything in knowledge/notproton-overlay.json): either bottle-level entries (handlers bottle-env / bottle-reg / bottle-plist in tools/notproton-overlay.py) or a `cxp_everything` {status, reason} (runner-only needs a reason). `--check` flags lab entries with no decision. This carves the Everything bottle out of "never write the user's own bottles", only through the overlay, only with no Wine running, backup first (lab/everything-bottle/), never overwrite a value the user set, never patch CrossOver.app, never sign in. Table: knowledge/everything-bottle.md.
