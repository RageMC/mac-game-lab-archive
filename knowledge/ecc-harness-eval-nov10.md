# ECC (affaan-m/ECC) evaluation, 2026-11-10

Verdict: REJECTED for now. Nothing installed. Revisit only after the context-mode verdict (lab/METRICS.md "Change review").

## What it is (README, fetched 2026-11-10)
- MIT license, not archived, pushed 2026-11-09, ~300k stars (gh api). Single maintainer.
- Claims 71 agents, 314 skills, 98 legacy command shims, hooks, rules, memory, "continuous learning", AgentShield scanner.
- Installs as Claude Code plugin `ecc@ecc`, or via `npx ecc-universal@2.2.3 install --guided` (writes to Claude scopes, hook profiles). Also Codex, Kimi, Cursor and others.
- Paid part is optional: GitHub App for private repos ("from $19/seat/mo"), sponsors. Core is free, no account needed for the OSS path.
- README says ECC never uploads diagnostics automatically; `ecc feedback` and uninstall form open public GitHub issues.
- Has an Itô client integration (device login, macOS Keychain). Not used by us; ignore.

## Why rejected
1. Always-loaded context: skills/agents descriptions and hooks are added to every run. Our cost-cut goal (user, 2026-11-08) and the running context-mode A/B would both be confounded. Same reason as sickn33/agentic-awesome-skills.
2. Installer writes global Claude config and hook profiles. Conflicts with our per-role context files (runner.py context_role) and with the "one install method per harness" rule it states itself.
3. Savings unmeasured: README has no token/cost benchmark. Third-party "cuts costs 60%" articles do not show methodology (src: themenonlab.blog, search snippet only).
4. Single-maintainer risk: RepoPilot listing gives "WAIT, single-maintainer risk" (src: repopilot.app/r/affaan-m/everything-claude-code, search snippet only).
5. Mac game lab relevance: none. It is an agent-harness pack, not Wine/DXMT/D3DMetal tooling.

## Smallest safe test if revisited
Install nothing global. Read `skills/` for 2-3 specific workflow files (e.g. the token-optimization guide) and copy only the ideas into our own prompts, measured by METRICS.md before/after. No hooks, no plugin.

## Sources
- https://github.com/affaan-m/ECC (README raw: https://raw.githubusercontent.com/affaan-m/ECC/main/README.md)
- gh api repos/affaan-m/ECC (license MIT, stars 300406, pushed 2026-11-09)
- https://repopilot.app/r/affaan-m/everything-claude-code (search snippet)
- https://themenonlab.blog/blog/everything-claude-code-harness-system (search snippet)
- https://medium.com/@tentenco/everything-claude-code-inside-the-82k-star-agent-harness-thats-dividing-the-developer-community-4fe54feccbc1 (search snippet)
