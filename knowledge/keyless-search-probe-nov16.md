# Keyless Web-Search Endpoint Probe (2026-11-16)

Probed from this Mac for `tools/swarm.py` `search_results()` with query:
`"DXMT Apple silicon stutter shader cache"` (no sign-ups, no API keys, no paid tiers).

## 1. Firecrawl keyless search — `POST https://api.firecrawl.dev/v2/search`

- **References:** `https://www.firecrawl.dev/blog/best-free-web-search-apis`, `https://aiengineerguide.com/til/firecrawl-free-search-api/`
- **Request:**
  `curl -i -sS --max-time 20 -X POST "https://api.firecrawl.dev/v2/search" -H "Content-Type: application/json" -d '{"query":"DXMT Apple silicon stutter shader cache","limit":10}'`
- **HTTP status:** `200` (`HTTP/2 200`, `content-type: application/json; charset=utf-8`, `x-response-time: 3166.467ms`). No rate-limit headers exposed; blog documents an unspecified "daily per-IP limit".
- **JSON shape:**
  `{"success": bool, "data": {"web": [{"url": str, "title": str, "description": str, "position": int, "category"?: str}]}, "creditsUsed": int, "id": str}` (`creditsUsed: 2` for `limit: 10`).
- **Result count & relevance:** `10` results returned in `data.web`:
  - `2` directly relevant (`r/macgaming` DXMT shader-compile stutter thread on M1 Pro; `github.com/3Shain/dxmt/discussions/49` on persistent shader caching).
  - `1` marginal (`developer.apple.com/forums/tags/metal-performance-shaders`).
  - `7` off-platform/generic shader stutter pages (YouTube, NVIDIA forums, bottleneckcalculator, Steam, Zwift, TechSpot, CDPR forums).
- **Verdict:** **Not added** (`< 5` relevant results on this probe, plus unspecified per-IP daily cap and ~3.2s latency).

## 2. You.com keyless MCP profile — `POST https://api.you.com/mcp?profile=free`

- **Quota:** Documented `100 queries/day` keyless (`?profile=free`).
- **Request:**
  `curl -i -sS --max-time 20 -X POST "https://api.you.com/mcp?profile=free" -H "Content-Type: application/json" -H "Accept: application/json, text/event-stream" -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"you-search","arguments":{"query":"DXMT Apple silicon stutter shader cache","count":10,"extraction":"none"}}}'`
- **HTTP status:** `200` (`HTTP/2 200`, `content-type: text/event-stream`, `metadata.latency: 0.662s`).
- **Transport quirks observed:**
  - Sending `Accept: application/json` alone returns **HTTP 406**; must include `text/event-stream`.
  - Cloudflare returns **HTTP 403** to Python's default `Python-urllib/*` `User-Agent`; sending browser `_UA` (or `curl`) gets **HTTP 200**.
  - Stateless `tools/call` works directly without prior `initialize` or session ID.
  - `tools/list` exposes `you-search` and `you-discover`; `you-search` natively maps inline `site:` filters (verified with `"M1 Max MoltenVK performance tuning guide site:github.com"`, returning 5 `github.com` URLs including `KhronosGroup/MoltenVK/issues/1749`).
- **JSON shape:** SSE lines (`event: message`, `data: <json>`):
  1. `{"jsonrpc": "2.0", "method": "notifications/message", "params": {"level": "info", "data": "..."}}`
  2. `{"result": {"_meta": {"you/usage": {"sku": "search", "results_returned": int, "extraction_mode": str}}, "content": [{"type": "text", "text": "<json>"}], "structuredContent": {"results": {"web": [{"url": str, "title": str, "description": str, "snippets": [str], "page_age"?: str, "thumbnail_url": str, "favicon_url": str}]}, "metadata": {"search_uuid": str, "query": str, "latency": float}}}, "jsonrpc": "2.0", "id": int}`
- **Result count & relevance:** `10` results returned in `results.web`:
  - `9` directly relevant (`tholtman1-del/overwatch-mac-stutter-fix`, `Nixexv/Shader-Warmer`, `neo773/d9mt`, `r/macgaming` DXMT September status, `blog.lynkos.dev` Wine/GPTk/DXMT guide, `r/macgaming` CrossOver shader stutter, `gauthierpiarrette/highball/issues/593` AGX variant cache overflow, `FacensPedro/iDeck/pull/282` DXMT shader cache/`MTLBinaryArchive`, `r/macgaming` CrossOver 23.5 shader compilation).
  - `1` generic (`smoothfps.com/guides/shader-stutter`).
- **Verdict:** **Added** to `tools/swarm.py` `search_results()` (backup `tools/swarm.py.bak-you-search`).
