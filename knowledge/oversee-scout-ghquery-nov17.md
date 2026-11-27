# Scout GitHub search silent 4 days (oversee 2026-11-17 21:30)

- While lab/PAUSE is on, tools/local-scout.py runs speed_repos() only. It took topics from swarm.SPEED_TOPICS + lab/swarm-self/speed-topics-extra.txt (4,221 lines, 1,879 with `site:`, 1,827 with quotes): web-search sentences, not GitHub queries.
- GitHub repository search ANDs every term and only matches name/description/topics by default, so those queries returned 0 items (or 422/403). Last scout finding: SPEEDUP-FINDINGS.md 2026-11-13 17:35; inbox/SCOUT.md 0 bytes since 2026-11-15 04:59. The process was alive the whole time, so no check noticed.
- Live comparison: raw topics 0/6 with items; 3 keywords 4/6; 3 keywords + `in:name,description,readme,topics` best in a second sample (4/4 not rate-limited vs 3/4 and 2/4). GitHub search allows 30 requests/min with a token (`gh api rate_limit`); bursts above that give 403.
- Fix: gh_query() + heartbeat lab/.scout-health.json {start, round, items, found}; runner.health_problems flags 0 repos for 12 h, no finding for 72 h, or a silent heartbeat for 6 h.
- Source: GitHub search syntax docs, https://docs.github.com/en/search-github/searching-on-github/searching-for-repositories (in: qualifier, default fields).
