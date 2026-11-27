# context-mode eval (2026-11-09)
- Repo https://github.com/mksglu/context-mode (ELv2, claims zero telemetry; 4 listed network calls, all user-triggered). Needs Node >=24.15; brew node@24 (24.22.2, keg-only, system node stays v23.5).
- Git repo has no start.mjs (built release). Use npm package `context-mode` (2.1.7) installed in tools/context-mode/npm; plugin dir = node_modules/context-mode (.claude-plugin/plugin.json, hooks/claude-code.json, server.mjs).
- `claude -p --plugin-dir <dir>` works headless (tested haiku: ctx_execute/ctx_batch/ctx_search/ctx_index/ctx_stats/... tools appear, hooks PreToolUse/PostToolUse/SessionStart). PATH must have node 24 first (plugin runs plain `node`). Using --plugin-dir avoids `claude plugin install`, which would write user settings.
- Hooks block full-file Reads >16 KB and cat/tail dumps (redirect to ctx tools): watch for lab tasks failing on this.
- A/B wiring: runner.py arm = crc32(tag)%2==0 for ops/lab roles; follow-up task tasks/20261111-0900-eval-context-mode-results.md.
Sources: https://github.com/mksglu/context-mode, https://newreleases.io/project/github/mksglu/context-mode/release/v1.0.96
