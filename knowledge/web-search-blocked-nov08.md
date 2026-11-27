# Web search from this Mac is blocked (2026-11-08)

Tested 2026-11-08 05:20 with curl and urllib (desktop Chrome user agent):
- html.duckduckgo.com and lite.duckduckgo.com: connection timeout (000). Every swarm/hunt agent prompt started with a DDG web_fetch, so local agents wrote nothing for hours (lab/swarm-self/agent-health.json: last_ok 0).
- mojeek.com: 403 "Sorry your network appears to be sending automated queries".
- search.brave.com: 200 for curl once, then 429 Too Many Requests.
- startpage.com: Anubis bot challenge page.
- bing.com: 200 but returns junk results to bots (query "dxmt metal wine github" gave "1+1" pages); links are /ck/a redirects (real URL base64 in u=a1...).
- Work keyless: api.github.com search/repositories and search/issues (unauthenticated, 10 req/min), api.marginalia.nu/public/search/<q> (keyless public key), hn.algolia.com/api/v1/search.
Fix: tools/swarm.py search_results()/search_block() fetch these in parallel (~12 s) and give agents real result URLs; DDG/Bing results are kept only when they match query words. Status in lab/swarm-self/search-ok.json, runner health check flags n=0 or >6 h old.
Related: NotProton launch-option env filter, see knowledge/wiki/notproton-launch-option-env-forwarding.md.
