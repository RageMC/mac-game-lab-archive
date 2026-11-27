#!/usr/bin/env python3
"""Free-model swarm for the lab's current game (user, 2026-11-05: "so many subagents and hands working on the same
problem"). Runs between Claude attempts, costs no Claude tokens, and writes lab/<id>/SWARM.md for the next attempt:
  1. logs     - every free cloud model takes a slice of the newest logs (fanout map, quotes verified by code)
  2. ideas    - every free model proposes next experiments (fanout ask), one quality model merges and ranks them
  3. research - the local agent (la, web_fetch) searches the web for how others got this game running on Apple Silicon
                (skipped while a game runs: it would take the GPU)
Usage: swarm.py [appid]   (default: the lab's active game). Prompts leave the Mac with the home path masked."""
import json, os, pathlib, re, subprocess, sys, time

Q = pathlib.Path.home() / "claude-queue"
T = Q / "tools"
sys.path.insert(0, str(T))
import llm  # noqa: E402
import swarm_roles  # noqa: E402

PY = sys.executable


def wine_running():
    # 2026-11-15 oversee: the C:\ pattern below matched the user's idle CrossOver "Everything" bottle services (up 3
    # days), so every local GPU agent ran on la-cloud and wrote nothing. macload.game_running() is the shared rule
    # (lab Wine = game; another bottle only while the user is at the Mac with it frontmost; RULES.md 2026-11-13).
    try:
        import macload
        return macload.game_running()
    except Exception:
        pass
    # match real Wine processes only: the old pattern also matched any shell whose command line merely mentioned
    # 'wineserver' (a leftover lab shell kept every local job on la-cloud, 2026-11-07)
    return subprocess.run(["pgrep", "-f", r"(^|/)(wineserver(-arm64|-x86)?|wine(64)?-preloader)( |$)|^[A-Za-z]:\\[^ ]*\.exe( |$)"],
                          capture_output=True).returncode == 0


def bounded(cmd, timeout, env=None):
    """Run cmd, kill its whole process group at timeout, keep going with whatever it wrote (fanout ask once hung
    past 10 min waiting on one slow model while 12 answers were already in)."""
    # 2026-11-20 oversee: stderr went to DEVNULL, so 23 h of empty self-research rounds left no error to read (la-cloud
    # died on one rate-limited model). Keep the agents' stderr tails in one capped log.
    elog = Q / "lab/swarm-self/agent-stderr.log"
    try:
        if elog.exists() and elog.stat().st_size > 2_000_000:
            elog.write_bytes(elog.read_bytes()[-500_000:])
        ef = open(elog, "ab")
        ef.write(f"\n=== {time.strftime('%F %T')} {os.path.basename(str(cmd[0]))} {str(cmd[-1])[:80]!r}\n".encode())
        ef.flush()
    except Exception:
        ef = subprocess.DEVNULL
    p = subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=ef, stdin=subprocess.DEVNULL, start_new_session=True,
                         env=({**os.environ, **env} if env else None))
    try:
        p.wait(timeout=timeout)
    except subprocess.TimeoutExpired:
        import signal
        os.killpg(p.pid, signal.SIGKILL)
    if ef is not subprocess.DEVNULL:
        ef.close()


def newest(d, pat, n=1):
    return sorted(d.glob(pat), key=lambda p: p.stat().st_mtime)[-n:]


def tail_copy(src, dst, max_bytes=40000):
    b = src.read_bytes()[-max_bytes:]
    dst.write_bytes(b)
    return dst


def run(appid=None):
    lab = json.loads((Q / "lab/state.json").read_text())
    appid = appid or lab.get("active")
    if not appid:
        return "no active game"
    g = lab["games"].get(appid, {})
    name = g.get("name", appid)
    d = Q / "lab" / appid
    w = d / "swarm"
    w.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    # 1. logs: slices of the newest run's logs, one per model
    srcs = newest(d, "notproton-run-*.log") + newest(d, "notproton-wine-*.log") + newest(d, "launch-tail-*.log") \
        + newest(d, "result-*.json")
    pieces = []
    for s in srcs:
        b = s.read_bytes()[-120000:]
        for i in range(0, len(b), 30000):
            p = w / f"{s.stem}.part{i // 30000}.txt"
            p.write_bytes(b[i:i + 30000])
            pieces.append(str(p))
    logs = ""
    if pieces:
        bounded([PY, str(T / "fanout.py"), "map",
                        f"These are logs from running the Windows game {name} on macOS (Wine/CrossOver). List every line "
                        "that shows why it fails, crashes, stalls, shows an error dialog, or runs slowly, and what it "
                        "means. Quote each line exactly.", *pieces[:16], "--out", str(w / "logs")],
                       900)
        best = w / "logs/BEST.md"
        logs = best.read_text(errors="ignore")[:12000] if best.exists() else ""
    # 2. ideas: every model proposes, one merges
    appr = (d / "APPROACHES.md").read_text(errors="ignore")[-6000:] if (d / "APPROACHES.md").exists() else ""
    dig = (d / "LOCAL-DIGEST.md").read_text(errors="ignore")[:4000] if (d / "LOCAL-DIGEST.md").exists() else ""
    ctx = (f"Game: {name} (Steam {appid}). Status: {g.get('status')}. Backend: {g.get('backend')}. Tool: {g.get('tool')}.\n"
           f"Block/obstacle: {g.get('blocked_reason') or ''}\n\nWhat was tried and planned:\n{appr}\n\n"
           f"Digest of the latest logs:\n{dig}\n\nVerified log findings:\n{logs[:5000]}")
    ideas_dir = w / "ideas"
    bounded([PY, str(T / "fanout.py"), "ask",
                    ctx + "\n\nPropose up to 5 concrete next experiments to get this game running (or running better) "
                    "on an M1 Max Mac: exact env vars, registry keys, DLL overrides, backend/tool switches, config file "
                    "edits, or known community fixes. Skip anything already tried above. For each: the change, why, "
                    "and how to measure it. Say 'unsure' where unsure. No DRM/anti-cheat bypass.",
                    "--out", str(ideas_dir), "--timeout", "180"], 420)
    allf = ideas_dir / "ALL.md"
    merged = ""
    if allf.exists():
        try:
            merged, _ = llm.ask("Below are proposals from many models for the same problem. Merge them into one ranked "
                                "list (most likely to work first, ideas several models agree on rank higher), drop "
                                "duplicates, vague ideas and anything already tried, and keep each item concrete: "
                                "change / why / how to measure / how many models proposed it.\n\n" + ctx[:3000]
                                + "\n\nPROPOSALS:\n" + allf.read_text(errors="ignore")[:30000], 1800)
        except Exception as e:
            merged = f"(merge failed: {e}; raw proposals in swarm/ideas/ALL.md)"
    # 3. research: local agent with web_fetch (GPU: only while no game runs)
    research = ""
    if not wine_running():
        rf = w / "RESEARCH.md"
        q = f"{name} Apple Silicon CrossOver OR Whisky OR GPTK OR Wine"
        try:
            bounded([agent_bin(), "--new", "-C", str(w), "--allow-tool",
                            "read_file,write_file,list_dir,web_fetch", "--deny-tool", "bash",
                            f"Research how people got the Windows game '{name}' running on Apple Silicon Macs "
                            f"(CrossOver, Whisky, Game Porting Toolkit, Wine, D3DMetal). Use web_fetch on "
                            f"{search_block(q)} and on other searches you need, "
                            "then read the most relevant result pages (forums, Reddit, CodeWeavers compatibility pages, "
                            "GitHub issues). Also look for fixes for: " + (g.get('blocked_reason') or 'crashes')[:200]
                            + ". Write RESEARCH.md: each finding with its source URL, the exact settings used, which "
                            "Mac/OS/tool versions, and whether it worked. Only facts you read on a page.",
                            ], 900)
        except Exception:
            pass
        research = rf.read_text(errors="ignore")[:8000] if rf.exists() else ""
    if (d / "RESEARCH.md").exists():
        research += "\n\nEarlier research rounds: lab/" + appid + "/RESEARCH.md (" + str((d / "RESEARCH.md").stat().st_size) + " bytes)"
    out = d / "SWARM.md"
    out.write_text(f"# Free-model swarm for {name} ({time.strftime('%Y-%m-%d %H:%M')}, {time.time() - t0:.0f} s, "
                   "0 Claude tokens)\nUnverified except section 1 (quotes checked by code). Verify before acting; "
                   "raw answers in swarm/.\n\n## 1. Log findings (all free models, quotes verified)\n"
                   f"{logs or '(no logs yet)'}\n\n## 2. Ranked next experiments (all free models, merged)\n"
                   f"{merged or '(none)'}\n\n## 3. Web research (local agent)\n"
                   f"{research or '(skipped: a game was running, or nothing found)'}\n")
    return f"wrote {out} ({out.stat().st_size} bytes)"


def stale(appid):
    """True when the game has files newer than its SWARM.md, or SWARM.md is older than 6 h."""
    d = Q / "lab" / appid
    s = d / "SWARM.md"
    if not d.exists():
        return False
    if not s.exists():
        return True
    m = s.stat().st_mtime
    if time.time() - m > 6 * 3600:
        return True
    return any(p.stat().st_mtime > m + 60 for p in d.iterdir() if p.is_file() and p.name not in
               ("SWARM.md", "LOCAL-DIGEST.md", "preflight.json", "GAME-RESEARCH.md", "research-to-sweep.json",
                "research-topics.json", "SHOTS.md") and not p.name.endswith(".png"))
    # 2026-11-13 oversee: research agents append GAME-RESEARCH.md every few minutes and research-to-sweep.json is a
    # side job, so the swarm re-ran on GoWR back to back (07:23, 07:30, 07:4x) with no new run evidence.


# ---- nonstop mode (user, 2026-11-05: every hand busy before and after game runs) --------------------------------------
TOPICS = ["{name} Apple Silicon Mac CrossOver", "{name} Whisky OR \"Game Porting Toolkit\" Mac", "{name} D3DMetal",
          "{name} site:codeweavers.com", "{name} Proton Linux fix crash", "{name} reddit macbook M1 OR M2 OR M3",
          "{name} \"{err}\"", "{name} Wine launch options dll override", "{name} performance settings low end GPU"]


def _st(d):
    try:
        return json.loads((d / "swarm/state.json").read_text())
    except Exception:
        return {"done": {}}


def research(appid, topic_i, out_name="RESEARCH.md"):
    """One web-research round by the local agent on one topic; appends to lab/<id>/<out_name>. GPU: no game running."""
    lab = json.loads((Q / "lab/state.json").read_text())
    g = lab["games"].get(appid, {})
    name = g.get("name") or appid
    err = re.sub(r"[^\w ',.-]", " ", str(g.get("blocked_reason") or "crash on launch"))[:60]
    q = TOPICS[topic_i].format(name=name, err=err)
    var_ = swarm_roles.pick("game_research")
    d = Q / "lab" / appid
    w = d / "swarm"
    w.mkdir(parents=True, exist_ok=True)
    part = w / f"research-{topic_i}.md"
    part.unlink(missing_ok=True)
    import urllib.parse
    bounded([agent_bin(), "--new", "-C", str(w), "--allow-tool",
                    "read_file,write_file,list_dir,web_fetch", "--deny-tool", "bash",
                    f"Web research for running the Windows game '{name}' (Steam {appid}) on an Apple Silicon Mac. "
                    f"web_fetch {search_block(q)} then read the 3-6 most "
                    f"relevant result pages (also https://www.protondb.com/api/v1/reports/summaries/{appid}.json). Write "
                    f"{part.name}. " + swarm_roles.contract("game_research", var_) + " "
                    "Exact settings, env vars, launch options and versions matter most. Only facts you read on a page; "
                    "write 'nothing useful' if so."], 900)
    txt = part.read_text(errors="ignore").strip() if part.exists() else ""
    txt, sc_ = swarm_roles.normalize("game_research", txt) if txt else (txt, 0.0)
    swarm_roles.record("game_research", var_, sc_)
    if txt and "nothing useful" not in txt.lower()[:200]:
        with open(d / out_name, "a") as f:
            f.write(f"\n\n## {time.strftime('%Y-%m-%d %H:%M')} search: {q}\n{txt[:6000]}\n")
    st = _st(d)
    st["done"][str(topic_i)] = time.time()
    (w / "state.json").write_text(json.dumps(st))
    return f"research {appid} topic {topic_i}: {len(txt)} chars"


def _next_topic(appid, max_age=3 * 86400):
    st = _st(Q / "lab" / appid)
    for i in range(len(TOPICS)):
        if time.time() - st["done"].get(str(i), 0) > max_age:
            return i
    return None


def queue_games(n=3):
    """The next games the lab will test after the active one: pinned first, then retry games by lab priority."""
    lab = json.loads((Q / "lab/state.json").read_text())
    try:
        foc = (Q / "lab/FOCUS").read_text().split()
    except Exception:
        foc = []
    try:
        pri = json.loads((Q / "lab/priority.json").read_text())
    except Exception:
        pri = {}
    act = lab.get("active")
    ks = [k for k, g in lab["games"].items() if k != act and str(g.get("status", "")).startswith("retry")]
    ks.sort(key=lambda k: -100 if k in foc else pri.get(k, 50))
    # free pool (live free weekends first, then free-to-play/demos): research them before the lab installs them
    try:
        fp = json.loads((Q / "lab/free-pool.json").read_text())
        free = [k for k, _ in sorted(fp.get("items", {}).items(), key=lambda kv: kv[1].get("score", 50))
                if k not in lab["games"] and k != act]
        wk = [k for k in free if k in fp.get("weekend", [])]
        ks = wk + [k for k in ks if k not in wk] + [k for k in free if k not in wk]
    except Exception:
        pass
    return ks[:n]


# Self-improvement (user, 2026-11-05: "improve itself itself"): the swarm researches how to make this whole system
# better, not only the current game. Findings go to inbox/SWARM-SELF.md; the supervisor tests and applies them.
SELF_TOPICS = [
    "new free LLM API providers no signup no API key keyless OpenAI-compatible",
    "freellmpool new providers release notes",
    "best small local LLM for Apple Silicon M1 Max Ollama MLX tool calling speed",
    "multi-agent LLM swarm orchestration techniques verify answers majority vote",
    "LLM hallucination detection grounding quotes verification cheap",
    "Wine CrossOver D3DMetal DXMT new release Apple Silicon gaming",
    "automated game compatibility testing Wine Proton CI screenshots fps",
    "Steam Proton compatibility tool macOS NotProton Mullion MetalSharp news",
    "agentic coding loop self-improving agent techniques reflection",
    "ProtonDB API GitHub game fixes database scraping tools",
]


def self_research(i):
    w = Q / "lab/swarm-self"
    w.mkdir(parents=True, exist_ok=True)
    part = w / f"self-{i}.md"
    part.unlink(missing_ok=True)
    import urllib.parse
    q = SELF_TOPICS[i]
    var_ = swarm_roles.pick("self_research")
    sysdesc = ("A Mac (M1 Max, 64 GB) system that gets Windows games running via Wine/CrossOver/D3DMetal/DXMT, run by a "
               "Claude runner plus a swarm of keyless free cloud LLMs (behind the freellmpool proxy) and a local Ollama "
               "model (agent-fast). The swarm splits logs across models with quote verification, runs idea panels, and "
               "does web research with a local tool-using agent.")
    bounded([agent_bin(), "--new", "-C", str(w), "--allow-tool",
             "read_file,write_file,list_dir,web_fetch", "--deny-tool", "bash",
             f"System: {sysdesc}\nFind concrete ways to improve THIS system. web_fetch "
             f"{search_block(q)} (and GitHub/Reddit/HN pages it links), "
             f"read the 3-6 most relevant pages, and write {part.name}. " + swarm_roles.contract("self_research", var_) + " Only things you read on a page; no services "
             "that need an account, payment or API key. Write 'nothing useful' if so."], 900)
    txt = part.read_text(errors="ignore").strip() if part.exists() else ""
    txt, sc_ = swarm_roles.normalize("self_research", txt) if txt else (txt, 0.0)
    swarm_roles.record("self_research", var_, sc_)
    # 2026-11-13 oversee: a round wrote only "The content of the self-3.md document" (model echo, sc 0) into the inbox.
    # Keep only schema rows (item | why | URL | size) that cite a URL.
    txt = "\n".join(l for l in txt.splitlines() if "|" in l and "http" in l)
    # 2026-11-19 oversee: the 09:11 round wrote 16 rows, 8 of them verbatim repeats of each other; drop rows whose item
    # text is already in this round or anywhere in the inbox
    try:
        _old = (Q / "inbox/SWARM-SELF.md").read_text(errors="ignore")
    except Exception:
        _old = ""
    _key = lambda l: " ".join(re.sub(r"[^a-z0-9 ]", " ", l.split("|")[0].lower()).split())
    _seen = {_key(l) for l in _old.splitlines() if "|" in l}
    _rows = []
    for l in txt.splitlines():
        k = _key(l)
        if k and k not in _seen:
            _seen.add(k)
            _rows.append(l)
    txt = "\n".join(_rows)
    if txt and "nothing useful" not in txt.lower()[:200]:
        with open(Q / "inbox/SWARM-SELF.md", "a") as f:
            f.write(f"\n\n## {time.strftime('%Y-%m-%d %H:%M')} search: {q}\n{txt[:6000]}\n")
    st = {}
    try:
        st = json.loads((w / "state.json").read_text())
    except Exception:
        pass
    st[str(i)] = time.time()
    st["last"] = time.time()
    (w / "state.json").write_text(json.dumps(st))
    return f"self-research topic {i}: {len(txt)} chars"


SPEED_TOPICS = [  # user, 2026-11-07: spend the day finding ways to make the whole system faster at low Claude usage
    "Claude Code token saving tips subagents caching 2026", "Claude Code hooks workflow automation speed up github",
    "LLM agent swarm orchestration open source local models github 2026", "Karpathy LLM wiki implementation claude code skill",
    "agentic coding free models fallback router keyless", "llama.cpp MLX fastest local model Apple Silicon M1 Max 2026 benchmark",
    "Ollama MoE model best coding agent 64GB Mac 2026", "speculative decoding Apple Silicon MLX speedup",
    "automated game benchmark harness replay input fps capture macOS", "Wine game automated testing CI harness github",
    "AFlow automated agent workflow optimization github", "DSPy prompt optimization small models",
    "self-improving coding agent open source 2026", "SWE-agent mini-swe-agent local model patches",
    "multi agent verification hallucination check quotes grounding", "prompt caching reduce cost agents long context",
    "x.com claude code tips thread 2026", "reddit r/ClaudeAI save usage limits workflow",
    "reddit r/LocalLLaMA best model agentic tool use 2026", "hacker news agent orchestration lessons 2026",
    "Metal shader compile cache pipeline archive speed launch", "D3D12 translation layer Metal performance profiling tools",
    "macgaming reddit CrossOver performance tips 2026", "GitHub trending AI agents this week",
    "Claude Code prompt caching cache_control savings measure 2026", "MLX vs llama.cpp Qwen small model tokens per second Apple Silicon benchmark 2026",
    "FEX-Emu build flags LTO performance Wine ARM64 Apple Silicon 2026", "Claude Code concise output style token cost reduction measured 2026",
]


def speed_due():
    return True  # always on


def focus_game():
    """user, 2026-11-08: the system focuses on what it needs automatically. While the game lab is on with an active
    game, ALL research (local + every cloud agent) goes to that game's open problems; general speed-up research only
    runs when no game is in focus (lab paused / nothing active). Returns (appid, name) or None."""
    try:
        if (Q / "lab/PAUSE").exists() or (Q / "PAUSE").exists():
            return None
        st = json.loads((Q / "lab/state.json").read_text())
        a = st.get("active")
        if not a:
            return None
        nm = (st.get("games", {}).get(str(a), {}) or {}).get("name") or {"2054970": "Dragon's Dogma 2"}.get(str(a), str(a))
        return str(a), nm
    except Exception:
        return None


def game_topics(appid, name):
    """Search queries from the active game's open problems (APPROACHES.md: untried table rows + latest NEXT lines),
    regenerated by a free model whenever APPROACHES.md changes. Cached in lab/<id>/research-topics.json."""
    ap = Q / "lab" / appid / "APPROACHES.md"
    cf = Q / "lab" / appid / "research-topics.json"
    try:
        mt = ap.stat().st_mtime
        c = json.loads(cf.read_text())
        if c.get("mtime") == mt and c.get("topics"):
            return c["topics"]
    except Exception:
        mt = 0
    txt = ap.read_text(errors="ignore") if ap.exists() else ""
    rows = [l for l in txt.splitlines() if l.startswith("| ") and not l.startswith("| #") and "---" not in l][-15:]
    nexts = [l for l in txt.splitlines() if "NEXT" in l][-4:]
    topics = []
    try:
        import llm
        out = llm.ask(f"Game: {name} (Windows, DX12) on an M1 Max Mac via Wine/CrossOver with D3DMetal/Mullion/DXMT. "
                      "Open problems and planned experiments:\n" + "\n".join(rows + nexts)[-5000:] +
                      "\n\nWrite 12 web search queries (one per line, no numbering) that would find fixes, patches, "
                      "env vars, settings or reports for exactly these problems (GitHub issues/PRs, forums, Reddit, "
                      "AppleGamingWiki, CodeWeavers, ProtonDB, Metal/D3D12 docs). Only the queries.")
        out = out[0] if isinstance(out, (tuple, list)) else out
        topics = [l.strip(" -*\t\"'") for l in (out or "").splitlines() if 8 < len(l.strip()) < 160][:12]
    except Exception:
        pass
    if not topics:
        topics = [f"{name} mac crossover performance", f"{name} D3DMetal fps", f"{name} wine dx12 fix"]
    cf.write_text(json.dumps({"mtime": mt, "topics": topics}))
    return topics


_SPEED_LOCK = __import__("threading").RLock()
_CLOUD_OK = ["ovh/Qwen3.5-397B-A17B", "ovh/gpt-oss-120b", "ovh/Qwen3.6-27B", "ovh/Meta-Llama-3_3-70B-Instruct",
             "ovh/gpt-oss-20b"]  # tested 2026-11-08 01:50: real tool calls via la-cloud
# 2026-11-08: DuckDuckGo times out, Mojeek answers 403 "automated queries", Brave 429, Startpage serves a bot
# challenge and Bing returns junk ("1+1" pages) to this Mac, so every agent's first web_fetch failed and the hunt agents
# wrote nothing for hours. The swarm now runs the search itself on keyless APIs that answer (GitHub repos + issues,
# You.com MCP, Marginalia, HN Algolia; DDG/Bing only when their results match the query) and hands the agents real result URLs.
# 2026-11-16: added You.com keyless MCP (api.you.com/mcp?profile=free, 100/day; 9/10 relevant in probe, supports site:,
# needs Accept: application/json, text/event-stream and browser _UA for Cloudflare); Firecrawl keyless returned 2/10 relevant (<5), skipped.
_UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36"


_SEARCH_FILLER = {"guide", "guides", "tips", "tutorial", "howto", "how", "the", "and", "for", "with", "best", "way",
                  "ways", "site", "using", "about", "into", "from", "that", "this", "what", "which"}


def search_results(q, n=14, _retry=True):
    """[(title, url)] for q from keyless search APIs; never raises.
    2026-11-15: model-written queries ("M1 Max MoltenVK performance tuning guide site:github.com") got 0 results for
    hours: GitHub's API needs every word to match and knows no site: operator. API engines get the query without
    site:, and an empty result is retried once with the 4 most specific words."""
    import urllib.request, urllib.parse, html as _h, base64
    # 2026-11-21: quotes and "r/sub" tokens made Bing return only off-topic pages (Roblox, R project), which the
    # word check then dropped: 0 results for hours. Strip quotes, spell "r/sub" as "reddit sub".
    q = re.sub(r'["\']', "", q)
    q = re.sub(r"(?<![\w/])r/(\w+)", r"reddit \1", q).strip() or q
    q_api = re.sub(r"\bsite:\S+", "", q).strip() or q
    qq = urllib.parse.quote_plus(q_api)
    qq_web = urllib.parse.quote_plus(q)
    words = [x.lower() for x in re.findall(r"[A-Za-z0-9]{4,}", q_api) if x.lower() not in _SEARCH_FILLER] or ["x"]
    out, seen = [], set()

    def get(u, js=True, body=None, hdr=None):
        try:
            h = {"User-Agent": _UA, "Accept": "application/json" if js else "text/html", **(hdr or {})}
            rq = urllib.request.Request(u, data=body, headers=h)
            b = urllib.request.urlopen(rq, timeout=12).read(600000).decode("utf-8", "replace")
            return json.loads(b) if js else b
        except Exception:
            return None

    from concurrent.futures import ThreadPoolExecutor
    you_body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                           "params": {"name": "you-search", "arguments": {"query": q, "count": 8, "extraction": "none"}}}).encode()
    you_hdr = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream"}
    urls = {"repo": (f"https://api.github.com/search/repositories?q={qq}&sort=stars&per_page=5", True),
            "iss": (f"https://api.github.com/search/issues?q={qq}&per_page=5", True),
            "you": ("https://api.you.com/mcp?profile=free", False, you_body, you_hdr),
            "marg": (f"https://api.marginalia.nu/public/search/{urllib.parse.quote(q)}?count=5", True),
            "hn": (f"https://hn.algolia.com/api/v1/search?query={qq}&hitsPerPage=3", True),
            "bing": (f"https://www.bing.com/search?q={qq_web}", False),
            "ddg": (f"https://html.duckduckgo.com/html/?q={qq_web}", False)}
    with ThreadPoolExecutor(len(urls)) as ex:  # in parallel: blocked engines time out together, not one after another
        got = dict(zip(urls, ex.map(lambda v: get(*v), urls.values())))

    def add(t, u, check=False):
        t = re.sub(r"\s+", " ", _h.unescape(re.sub(r"<[^>]+>", "", t or ""))).strip()[:110]
        if not u or u in seen or (check and not any(w in (t + u).lower() for w in words)):
            return
        seen.add(u); out.append((t, u))
    for it in ((got["repo"] or {}).get("items") or []):
        add(f"{it.get('full_name')}: {it.get('description') or ''}", it.get("html_url"))
    for it in ((got["iss"] or {}).get("items") or []):
        add(it.get("title"), it.get("html_url"))
    for line in (got["you"] or "").splitlines():
        if not line.startswith("data: "):
            continue
        try:
            res = json.loads(line[6:]).get("result") or {}
            sc = res.get("structuredContent") or json.loads((res.get("content") or [{}])[0].get("text") or "{}")
            for it in ((sc.get("results") or {}).get("web") or []):
                add(it.get("title"), it.get("url"))
        except Exception:
            pass
    for it in ((got["marg"] or {}).get("results") or []):
        add(it.get("title"), it.get("url"))
    for it in ((got["hn"] or {}).get("hits") or []):
        add(it.get("title") or it.get("story_title"), it.get("url") or it.get("story_url") or f"https://news.ycombinator.com/item?id={it.get('objectID')}")
    b = got["bing"] or ""
    for blk in b.split('<li class="b_algo"')[1:6]:
        m = re.search(r'<h2[^>]*>\s*<a[^>]*href="([^"]+)"[^>]*>(.*?)</a>', blk, re.S)
        if m:
            href = _h.unescape(m.group(1))
            mu = re.search(r"[?&]u=a1([^&]+)", href)
            if mu:
                try:
                    href = base64.urlsafe_b64decode(mu.group(1) + "=" * (-len(mu.group(1)) % 4)).decode("utf-8", "replace")
                except Exception:
                    continue
            add(m.group(2), href, check=True)
    b = got["ddg"] or ""
    for m in list(re.finditer(r'class="result__a" href="([^"]+)"[^>]*>(.*?)</a>', b))[:5]:
        u = urllib.parse.unquote(re.sub(r"^.*?uddg=([^&]+).*$", r"\1", _h.unescape(m.group(1))))
        add(m.group(2), u, check=True)
    if not out and _retry:
        short = [w for w in re.findall(r"[A-Za-z0-9+.-]{2,}", q_api) if w.lower() not in _SEARCH_FILLER]
        if short and (len(short) > 4 or short != q.split()):
            return search_results(" ".join(short[:4]), n, _retry=False)
    return out[:n]


def search_block(q):
    """Text for an agent prompt: fetched results for q (agents can't reach web search engines from this Mac)."""
    try:
        res = search_results(q)
    except Exception:
        res = []
    f = Q / "lab/swarm-self/search-ok.json"
    try:
        f.write_text(json.dumps({"t": time.time(), "q": q, "n": len(res)}))
    except Exception:
        pass
    if not res:
        return (f"https://api.github.com/search/repositories?q={q.replace(' ', '+')}&sort=stars (web search engines "
                "block this machine; use GitHub API URLs and pages you know)")
    return ("these search results for '" + q + "' (already fetched for you; web search engines block this machine, so "
            "do not fetch search pages yourself): " + " ; ".join(f"[{i + 1}] {t} - {u}" for i, (t, u) in enumerate(res))
            + " --")


_cloud_rr = [0]


def cloud_agent_models():
    """Free pool models that really do tool calls (the pool's 'agent' route got stuck on one blocked model,
    2026-11-08). Re-tested hourly against models the proxy lists, so new free models join on their own.
    2026-11-20 oversee: the old probe started one la-cloud per listed model (159) at once; that burst rate-limited
    every keyed provider (26 provider failures 15:00-15:02, 15 at 12:0x) so only 2 nvidia models passed and the
    whole pool's circuits stayed open for the assist hook and fanout. Now: skip open circuits, one probe at a time
    per provider, at most PROBE_PER_PROV per provider per round (rotating), and models that passed within 6 h stay
    in the list unless they failed this round."""
    f = Q / "lab/swarm-self/cloud-agent-models.json"
    prev = {}
    try:
        d = json.loads(f.read_text())
        prev = d.get("seen") or {m: d["t"] for m in d.get("ok", [])}
        if time.time() - d["t"] < 3600 and d["ok"]:
            return d["ok"]
    except Exception:
        pass
    import urllib.request, threading
    try:
        ids = [m["id"] for m in json.load(urllib.request.urlopen("http://127.0.0.1:8765/v1/models", timeout=15))["data"]]
    except Exception:
        return _CLOUD_OK
    ids = [i for i in ids if "/" in i]
    try:
        rh = json.loads((Path.home() / ".config/freellmpool/route_health.json").read_text()).get("routes", {})
    except Exception:
        rh = {}
    def is_open(m):
        for k in (m, m.split("/", 1)[0] + "/*"):
            r = rh.get(k) or {}
            if r.get("state") == "open" and (r.get("open_until") or 0) > time.time():
                return True
        return False
    by_prov = {}
    rot = int(time.time() // 3600)
    for m in sorted(ids, key=lambda m: (m not in prev, hash((m, rot)))):
        if not is_open(m):
            by_prov.setdefault(m.split("/", 1)[0], []).append(m)
    ok, failed = [], set()
    def t(m):
        try:
            r = subprocess.run([os.path.expanduser("~/.local/bin/la-cloud"), "--new", "--json", "-C", str(Q / "lab/swarm-self"),
                                "--deny-tool", "bash", "Use list_dir on . and reply with only the number of entries."],
                               capture_output=True, text=True, timeout=120, env={**os.environ, "LA_MODEL": m})
            j = json.loads([l for l in r.stdout.splitlines() if l.startswith("{")][-1])
            if not j.get("is_error") and j["usage"]["requests"] >= 2 and j.get("result"):
                ok.append(m)
                return
        except Exception:
            pass
        failed.add(m)
    def prov(ms):
        for m in ms[:PROBE_PER_PROV]:
            t(m)
    ths = [threading.Thread(target=prov, args=(ms,)) for ms in by_prov.values()]
    [x.start() for x in ths]
    [x.join() for x in ths]
    now = time.time()
    seen = {m: ts for m, ts in prev.items() if now - ts < 6 * 3600 and m not in failed and m in ids}
    seen.update({m: now for m in ok})
    res = sorted(seen) or _CLOUD_OK
    f.write_text(json.dumps({"t": now, "ok": res, "seen": seen, "tested": len(ok) + len(failed), "passed": sorted(ok)}))
    return res


PROBE_PER_PROV = 4


def speedhunt(n_local=None, n_cloud=3, tag=""):
    try:
        return _speedhunt(n_local, n_cloud, tag)
    finally:
        try:  # RLock: only the owning thread can release; never leave it held after an error
            _SPEED_LOCK.release()
        except RuntimeError:
            pass


def fresh_speed_part(root, name, round_started_ns):
    """An agent may write into a subdirectory, but previous rounds' files are not output."""
    candidates = []
    for part in root.rglob(name):
        try:
            modified = part.stat().st_mtime_ns
        except OSError:
            continue
        if modified >= round_started_ns and part.is_file():
            candidates.append((modified, part))
    return max(candidates)[1] if candidates else None


def _speedhunt(n_local=None, n_cloud=3, tag=""):
    """One web-research round on SPEED_TOPICS (+ self-expanded queries) with the local agent; findings ->
    inbox/SPEEDUP-FINDINGS.md. Runs back to back while the game lab is paused."""
    w = Q / "lab/swarm-self"
    w.mkdir(parents=True, exist_ok=True)
    st_f = w / "speed-state.json"
    extra_f = w / "speed-topics-extra.txt"
    topics = SPEED_TOPICS + [l.strip() for l in (extra_f.read_text().splitlines() if extra_f.exists() else []) if l.strip()]
    fg = focus_game()
    if fg:  # a game is in focus: every agent researches its open problems
        topics = game_topics(*fg)
    # 3 local agents at once (user, 2026-11-07: use the Mac fully; Ollama serves OLLAMA_NUM_PARALLEL=3 on one loaded model)
    # + 3 free cloud agents (la-cloud, keyless pool) on other topics at the same time: no local GPU/RAM needed
    import macload  # adaptive (user, 2026-11-07): GPU agents from free RAM + GPU busy %, cloud agents fill the rest
    N_CLOUD = n_cloud
    N_LOCAL = macload.local_agents(3) if n_local is None else n_local
    N = N_LOCAL + N_CLOUD
    with _SPEED_LOCK:  # the cloud loop (tag "c") and the local round share the topic cursor
        try:
            st = json.loads(st_f.read_text())
        except Exception:
            st = {"i": 0, "rounds": 0}
        qs = [topics[(st["i"] + k) % len(topics)] for k in range(N)]
        st["i"] += N
        st["rounds"] += 1
        st_f.write_text(json.dumps(st))
    import urllib.parse, threading
    vars_ = {}
    round_started_ns = time.time_ns()
    def one(k, q):
        part = w / f"speed-part{tag}-{k}.md"
        part.unlink(missing_ok=True)
        vars_[k] = swarm_roles.pick("speedhunt")
        b = agent_bin() if k < N_LOCAL else os.path.expanduser("~/.local/bin/la-cloud")
        env_ = None
        if k >= N_LOCAL:  # spread cloud agents over every tool-capable free model
            ms = cloud_agent_models()
            env_ = {"LA_MODEL": ms[_cloud_rr[0] % len(ms)]}
            _cloud_rr[0] += 1
        for attempt in range(4):  # free models rate-limit (OVH per IP): back off and move to the next model, don't die
            t0_ = time.time()
            bounded([b, "--new", "-C", str(w), "--allow-tool", "read_file,write_file,list_dir,web_fetch", "--deny-tool", "bash",
             "System: a Mac (M1 Max, 64 GB) lab that gets Windows games running (Wine/CrossOver/D3DMetal/Mullion), run by a "
             "Claude Code runner with tight usage limits, a swarm of keyless free cloud LLMs and a local Ollama agent. Goal: "
             "make the WHOLE system faster while using less Claude usage (more work by free/local models, fewer tokens, "
             "unattended testing, better knowledge reuse). web_fetch "
             f"{search_block(q)} and also "
             f"https://api.github.com/search/repositories?q={urllib.parse.quote_plus(q)}&sort=stars , read the 3-6 most relevant "
             f"pages/repos (README), and write {part.name}. " + swarm_roles.contract("speedhunt", vars_[k]) + " Only what you read on a page; nothing needing an account, payment or API key; "
            if fresh_speed_part(w, part.name, round_started_ns) or k < N_LOCAL or time.time() - t0_ > 300:
                break
            time.sleep(45 * (attempt + 1))
            ms = cloud_agent_models()
            env_ = {"LA_MODEL": ms[_cloud_rr[0] % len(ms)]}
            _cloud_rr[0] += 1
    ths = [threading.Thread(target=one, args=(k, q)) for k, q in enumerate(qs)]
    [t.start() for t in ths]
    [t.join() for t in ths]
    txts, scs_ = [], {}
    for k, q in enumerate(qs):
        p_ = fresh_speed_part(w, f"speed-part{tag}-{k}.md", round_started_ns)
        raw_ = p_.read_text(errors="ignore").strip() if p_ else ""
        raw_, sc_ = swarm_roles.normalize("speedhunt", raw_) if raw_ else (raw_, 0.0)
        scs_[k] = sc_
        txts.append((q, raw_))
    txt = "\n".join(t for _, t in txts)
    q = " / ".join(qs)
    _agent_health(N_LOCAL, txts)
    # never stops (user, 2026-11-07: "the internet has so much information"): a round with no new source just means
    # the query was used up, so new queries are generated right away instead of every 6th round
    _SPEED_LOCK.acquire()
    try:
        st2 = json.loads(st_f.read_text())
    except Exception:
        st2 = {}
    st2["i"] = max(st2.get("i", 0), st["i"]); st2["rounds"] = max(st2.get("rounds", 0), st["rounds"]); st = st2
    urls = set(re.findall(r"https?://[^\s|)]+", txt))
    known = set(st.get("urls", []))
    fresh = urls - known
    st["urls"] = sorted(known | urls)[-20000:]
    for k, (_q, t_) in enumerate(txts):  # variant score = valid-row rate x share of URLs never seen before (content, not just format)
        u_ = set(re.findall(r"https?://[^\s|)]+", t_))
        swarm_roles.record("speedhunt", vars_.get(k, 0), scs_.get(k, 0.0) * (len(u_ - known) / float(len(u_)) if u_ else 0.0))
    dest = (Q / "lab" / fg[0] / "GAME-RESEARCH.md") if fg else (Q / "inbox/SPEEDUP-FINDINGS.md")
    # 2026-11-09 backlog cleanup: 331 of 822 queued findings were repeats. Drop a finding line whose words mostly match
    # one already written (Jaccard > 0.5) or that names the same env var/repo, before it ever reaches triage.
    def _tk(x):
        x = re.sub(r"https?://\S+", "", x.lower())
        return {w for w in re.findall(r"[a-z0-9_]{3,}", x)} - {"the", "and", "for", "with", "use", "using", "this", "that", "from"}
    def _ids(x):
        return set(re.findall(r"\b[A-Z][A-Z0-9_]{3,}=\S+", x)) | set(re.findall(r"github\.com/[\w.-]+/[\w.-]+", x))
    try:
        old_lines = [l for l in dest.read_text(errors="ignore").splitlines() if l.lstrip().startswith(("- ", "* ", "| "))][-3000:]
    except Exception:
        old_lines = []
    seen_ = [(_tk(l), _ids(l)) for l in old_lines]
    def _dup(l):
        t, i = _tk(l), _ids(l)
        return any((i and i == i2) or (t and len(t & t2) / len(t | t2) > 0.5) for t2, i2 in seen_)
    deduped = []
    for q_, t_ in txts:
        keep = []
        for l in (t_ or "").splitlines():
            if l.lstrip().startswith(("- ", "* ", "| ")) and len(l) > 40:
                if _dup(l):
                    continue
                seen_.append((_tk(l), _ids(l)))
            keep.append(l)
        deduped.append((q_, "\n".join(keep)))
    txts = deduped
    with open(dest, "a") as f:
        for q_, t_ in txts:
            if t_ and "nothing useful" not in t_.lower()[:200]:
                f.write(f"\n\n## {time.strftime('%Y-%m-%d %H:%M')} search: {q_}\n{t_[:6000]}\n")
    rotate_findings(dest)
    if not fresh or st["rounds"] % 3 == 0:  # self-expanding: cloud models propose new queries from what was found
        try:
            import llm
            tail = (Q / "inbox/SPEEDUP-FINDINGS.md").read_text(errors="ignore")[-6000:]
            new = llm.ask("From these findings, propose 6 NEW web search queries on DIFFERENT angles than before (other sites, forums, languages, papers, adjacent fields) (one per line, no numbering) that would find "
                          "more ways to speed up this system at low Claude usage. Only the queries.\n\n" + tail) or ""
            new = new[0] if isinstance(new, (tuple, list)) else new  # llm.ask returns (text, model)
            seen = set(topics)
            with open(extra_f, "a") as f:
                for l in new.splitlines()[:6]:
                    l = l.strip(" -*\t\"'")
                    if 8 < len(l) < 140 and l not in seen:
                        f.write(l + "\n")
        except Exception:
            pass
    st_f.write_text(json.dumps(st))
    _SPEED_LOCK.release()
    return f"speedhunt{tag} '{q}': {len(txt)} chars"


def _agent_health(n_local, txts):
    """user, 2026-11-08 ('why did i have to ask for this to be fixed'): check that each KIND of agent actually
    writes output, not just that it started. Local and cloud are tracked apart; 3 empty rounds in a row of one
    kind -> re-test the cloud models at once (drop the cache) and tell the user in REPORT.md once."""
    f = Q / "lab/swarm-self/agent-health.json"
    try:
        h = json.loads(f.read_text())
    except Exception:
        h = {}
    paused = (Q / "PAUSE-LOCAL").exists()  # 2026-11-20: user paused the local model; its slots run la-cloud, not a failure
    for kind, parts in (("local", txts[:n_local]), ("cloud", txts[n_local:])):
        if not parts or (paused and kind == "local"):
            continue
        # a valid hunt answer is one ENDPOINT line (~80-150 chars): the old >200 cutoff counted real output as empty (2026-11-20)
        ok = sum(1 for _, t in parts if len(t.strip()) >= 20)
        k = h.setdefault(kind, {"empty_rounds": 0, "alerted": False})
        k["last_ok"] = ok; k["last_n"] = len(parts); k["t"] = time.time()
        if ok:
            k["empty_rounds"] = 0; k["alerted"] = False
            continue
        k["empty_rounds"] += 1
        if kind == "cloud":
            (Q / "lab/swarm-self/cloud-agent-models.json").unlink(missing_ok=True)  # force a fresh model test
        if k["empty_rounds"] >= 3 and not k["alerted"]:
            k["alerted"] = True
            with open(Q / "REPORT.md", "a") as r:
                r.write(f"\n- {time.strftime('%Y-%m-%d %H:%M')} PROBLEM: {kind} research agents wrote nothing for "
                        f"3 rounds in a row (auto re-test running; runner self-fix should look).\n")
            try:  # one open task at a time (the cloud thread and the main loop both write this file)
                if not any(Q.glob("tasks/*-self-fix-agents.md")) and not any(Q.glob("running/*-self-fix-agents.md")):
                  (Q / "tasks" / time.strftime("%Y%m%d-%H%M-self-fix-agents.md")).write_text(
                    f"The {kind} speed-hunt agents wrote no output for 3 rounds (lab/swarm-self/agent-health.json). "
                    "Find out why (run one by hand, read its error), fix it, verify output appears. Short.")
            except Exception:
                pass
    f.write_text(json.dumps(h))


ARCHIVE_CAP = 40_000_000


def _cap_archive(arch):
    """2026-11-20 oversee: Triptych's SWARM-ARCHIVE.md reached 30 MB (+ CONFIRMED-ARCHIVE 14 MB), never capped. Over
    ARCHIVE_CAP it is gzipped to ~/claude-queue/archive/swarm/ (outside any project repo, still greppable with zgrep)
    and restarted empty."""
    try:
        if arch.stat().st_size <= ARCHIVE_CAP:
            return
        import gzip, shutil
        out = Q / "archive/swarm"
        out.mkdir(parents=True, exist_ok=True)
        gz = out / f"{arch.parent.parent.parent.name}-{arch.stem}-{time.strftime('%Y%m%d-%H%M%S')}.md.gz"
        with open(arch, "rb") as fi, gzip.open(gz, "wb") as fo:
            shutil.copyfileobj(fi, fo)
        if gz.stat().st_size > 0:
            arch.write_text("")
    except Exception:
        pass


def rotate_findings(dest, limit=400_000, keep=250_000, mark="\n## "):
    """2026-11-10 oversee: DD2's GAME-RESEARCH.md reached 717 KB (+~240 KB/day, never trimmed; queues must drain). Above
    `limit` chars the oldest whole sections move to <name>-ARCHIVE.md (kept, still searchable by kb) and the newest ~`keep`
    stay. research-to-sweep keeps a char offset into this file: shift it by what moved."""
    try:
        txt = dest.read_text(errors="ignore")
        if len(txt) <= limit:
            return 0
        cut = txt.find(mark, len(txt) - keep)
        if cut <= 0:
            return 0
        head = txt[:cut + 1]
        arch = dest.with_name(dest.stem + "-ARCHIVE.md")
        with open(arch, "a") as f:
            f.write(head)
        _cap_archive(arch)
        dest.write_text(txt[cut + 1:])
        stf = dest.parent / "research-to-sweep.json"
        if dest.name == "SPEEDUP-FINDINGS.md":  # 2026-11-11 oversee: verify-findings.py reads it by char offset too
            stf = Q / "lab/swarm-self/verify-state.json"
        if stf.exists():
            s = json.loads(stf.read_text())
            s["pos"] = max(0, int(s.get("pos", 0)) - len(head))
            stf.write_text(json.dumps(s, indent=1))
        return len(head)
    except Exception:
        return 0


def cloud_speed_loop(stop, n=6):
    """user, 2026-11-08: all free models keep helping: the cloud half of the hunt runs nonstop in its own thread,
    whatever the local model is doing (self/hunt jobs, or a game later). Uses no local GPU/RAM."""
    while not stop():
        if project_dir():  # user, 2026-11-13: every free cloud model on the user's project at once, nonstop
            try:
                import project_swarm
                project_swarm.run(stop)
            except Exception:
                time.sleep(60)
            continue
        try:  # one agent per working model: more than that only trips the providers' per-IP rate limits
            speedhunt(n_local=0, n_cloud=min(n, len(cloud_agent_models())), tag="c")
        except Exception:
            time.sleep(60)


HUNT_TOPICS = ["free LLM API no API key no signup openai compatible endpoint 2026",
               "keyless free LLM endpoint list github awesome free llm api",
               "anonymous free chat completions API no authentication",
               "free-llm-api-resources github no key required providers",
               "public free LLM proxy openai compatible no login reddit"]


def provider_hunt(i):
    """Find keyless OpenAI-compatible endpoints and hand them to tools/provider-check.py, which tests them and adds the
    working ones to the swarm (user, 2026-11-05: as many free no-key models as possible)."""
    w = Q / "lab/swarm-self"
    w.mkdir(parents=True, exist_ok=True)
    part = w / f"hunt-{i}.md"
    part.unlink(missing_ok=True)
    import urllib.parse
    q = HUNT_TOPICS[i]
    bounded([agent_bin(), "--new", "-C", str(w), "--allow-tool",
             "read_file,write_file,list_dir,web_fetch", "--deny-tool", "bash",
             f"Find free LLM chat APIs that need NO API key, NO account and NO payment (anonymous access). web_fetch "
             f"{search_block(q)} and read the most relevant pages "
             "(GitHub lists, docs pages). For each endpoint that docs say works without a key, write one line in "
             f"{part.name}: 'ENDPOINT: <https base URL ending before /chat/completions> | MODEL: <exact model id> | "
             "SOURCE: <page URL>'. One line per model. Only what a page states. Skip anything needing a key or login."],
            900)
    txt = part.read_text(errors="ignore") if part.exists() else ""
    c = [l for l in txt.splitlines() if l.startswith("ENDPOINT:")]
    if c:
        with open(w / "candidates.txt", "a") as f:
            f.write("\n".join(c) + "\n")
    r = subprocess.run([PY, str(T / "provider-check.py")], capture_output=True, text=True, timeout=1800)
    st = {}
    try:
        st = json.loads((w / "hunt-state.json").read_text())
    except Exception:
        pass
    st[str(i)] = st["last"] = time.time()
    (w / "hunt-state.json").write_text(json.dumps(st))
    return f"provider hunt {i}: {len(c)} candidates; {r.stdout.strip()[-200:]}"


def _next_hunt(gap=2 * 3600):
    try:
        st = json.loads((Q / "lab/swarm-self/hunt-state.json").read_text())
    except Exception:
        st = {}
    if time.time() - st.get("last", 0) < gap:
        return None
    return min(range(len(HUNT_TOPICS)), key=lambda i: st.get(str(i), 0))


def _next_self(gap=4 * 3600, max_age=3 * 86400):
    try:
        st = json.loads((Q / "lab/swarm-self/state.json").read_text())
    except Exception:
        st = {}
    if time.time() - st.get("last", 0) < gap:
        return None
    # oldest topic once the 4 h gap has passed (supervisor 2026-11-07: the old "only topics older than 3 days" rule
    # left the 4-hourly self-research silent for 40 h once all 10 topics had run; max_age kept for callers)
    return min(range(len(SELF_TOPICS)), key=lambda i: st.get(str(i), 0))


def agent_bin():
    """Local la uses the GPU; while a game runs use la-cloud (keyless cloud pool, same flags). 2026-11-07: with DD2
    running most of the day every research/hunt/self job was skipped and the worker sat idle (no self round for 29 h)."""
    return os.path.expanduser("~/.local/bin/la-cloud" if wine_running() or (Q / "PAUSE-LOCAL").exists() else "~/.local/bin/la")


def project_dir():
    """user, 2026-11-13: game lab paused for the iOS emulation project; free/local models keep working on it.
    ~/claude-queue/PROJECT holds the project folder path. Active only while the lab is paused."""
    try:
        if not ((Q / "lab/PAUSE").exists() or (Q / "PAUSE").exists()):
            return None
        p = pathlib.Path((Q / "PROJECT").read_text().strip()).expanduser()
        return p if (p / "docs/STATUS.md").exists() else None
    except Exception:
        return None


# 2026-11-19 oversee: a project section needs >= 3 distinct project terms; a scuba "best BCDs 2026" buying guide was
# filed for the topic "BCD's extra layer" because the only gate was "has a URL"
PROJECT_KW = re.compile(r"\b(wine|fex|ios|ipados|ipad|iphone|metal|jit|dxmt|d3d\w*|emulat\w*|qemu|arm64|aarch64|moltenvk|"
                        r"vulkan|hypervisor|stikdebug|xcode|swift\w*|linux|kernel|xnu|mach-o|dylib|syscall|uefi|edk2|acpi|"
                        r"virtio|virgl\w*|mesa|madeira|henge|wayland|x11|xfce|gnome|kde|tpm|nvme|xhci|sideload\w*)\b", re.I)


PROJECT_NOISE = re.compile(r"HENNGE|hdeone\.com", re.I)


def project_relevant(txt, need=3):
    return len({m.lower() for m in PROJECT_KW.findall(txt or "")}) >= need


def project_topics(pd):
    """Search queries from the numbered 'Not done yet' items in the project's docs/STATUS.md: each item's bold title,
    plus its open sub-bullets (2026-11-19 oversee: the first 16 words of an item mixed the title with "- Done
    2026-11-16, Simulator :", so open sub-items like FEX x86 programs or TPM 2.0 were never searched)."""
    txt = (pd / "docs/STATUS.md").read_text(errors="ignore")
    m = re.search(r"## Not done yet.*?\n(.*?)(\n## |\Z)", txt, re.S)
    items = re.split(r"\n\d+\. ", "\n" + (m.group(1) if m else ""))
    out = []
    # 2026-11-15 oversee: items[0] is the text BEFORE "1." (the section's intro sentence); it became a topic and
    # drew 57% of all confirmed findings (9192 of 16089 lines) with no open item behind it
    skip = re.compile(r"^(done|was|fixed|known gaps|debug|run recipe|progress|reference|never|estimate|install from)\b", re.I)
    clean = lambda t, n: " ".join(re.sub(r"[*`()\[\]]", " ", t).split()[:n])
    for it in items[1:]:
        tm = re.match(r"\*\*(.+?)\*\*", it.strip())
        head = tm.group(1) if tm else " ".join(it.split())
        if len(head) < 8 and not tm:
            continue
        rest = it.split("\n", 1)[0][len(tm.group(0)):] if tm else ""
        out.append(clean(head + " " + rest, 14) + " iOS iPadOS 2026")
        subs = 0
        for line in it.splitlines()[1:]:
            sm = re.match(r"^ {2,4}- (.+)", line)  # top-level sub-bullets only
            if not sm or skip.match(sm.group(1).strip("* ")) or len(sm.group(1)) < 25:
                continue
            out.append(clean(head, 5) + ": " + clean(sm.group(1), 12) + " iOS")
            subs += 1
            if subs >= 3:
                break
    return out


def _project_subquestion(q, round_):
    """Split a project topic into 3 sub-questions once (free model, cached); rounds rotate through them."""
    f = Q / "lab" / "_project" / "swarm" / "subq.json"
    try:
        cache = json.loads(f.read_text())
    except Exception:
        cache = {}
    subs = cache.get(q)
    if subs is None:
        subs = []
        try:
            out = llm.ask("Split this open engineering problem into 3 narrower, independently searchable web-search queries "
                          f"(one per line, no numbering, under 14 words each):\n{q}", 300)
            out = out[0] if isinstance(out, (tuple, list)) else out
            subs = [l.strip(" -*") for l in str(out).splitlines() if 12 < len(l.strip()) < 140][:3]
        except Exception:
            pass
        cache[q] = subs
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(json.dumps(cache))
    cands = [q] + subs
    return cands[round_ % len(cands)]


def project_research(i):
    pd = project_dir()
    topics = project_topics(pd) if pd else []
    if not topics:
        return "project: no topics"
    q = topics[i % len(topics)]
    q = _project_subquestion(q, i // len(topics))  # hierarchical planning (DeepResearchAgent idea): rotate sub-questions
    # 2026-11-20 oversee: "Henge" searches pulled in HENNGE (a corporate device-certificate vendor) pages; pin the repo owner
    if re.search(r"\bhenge\b", q, re.I) and "leviidev" not in q.lower():
        q += " Leviidev GitHub"
    w = Q / "lab" / "_project" / "swarm"
    w.mkdir(parents=True, exist_ok=True)
    part = w / f"project-{i % len(topics)}.md"
    part.unlink(missing_ok=True)
    bounded([agent_bin(), "--new", "-C", str(w), "--allow-tool", "read_file,write_file,list_dir,web_fetch", "--deny-tool", "bash",
             "Web research for an open-source iOS/iPadOS app that runs Windows (Wine+FEX+DXMT), macOS (own arm64 JIT "
             "emulator) and Linux userspace on iPhone/iPad, jailed (no jailbreak), JIT via StikDebug. Open problem: "
             f"{q}. web_fetch {search_block(q)} then read the 3-6 most relevant pages/repos and write {part.name}: "
             "concrete techniques, code locations, flags, versions, each with its source URL. Only facts you read on a "
             "page; nothing needing an account, payment or key; write 'nothing useful' if so."], 900)
    txt = part.read_text(errors="ignore").strip() if part.exists() else ""
    # verification gate (Sno Station/LightAgent idea): a finding without a source URL is dropped, not filed
    if txt and not re.search(r"https?://\S+", txt):
        txt = ""
    if txt and PROJECT_NOISE.search(txt):  # name-collision pages (see Henge note above)
        txt = "\n\n".join(par for par in txt.split("\n\n") if not PROJECT_NOISE.search(par))
    if txt and not project_relevant(txt):
        log(f"project research: dropped off-topic result for {q[:60]}") if "log" in globals() else None
        txt = ""
    txt = "\n".join(l for l in txt.splitlines() if not re.match(r"\s*[-*]\s*<finding>", l))
    if txt and "nothing useful" not in txt.lower()[:200]:
        out = pd / "docs/research"
        out.mkdir(parents=True, exist_ok=True)
        with open(out / "SWARM.md", "a") as f:
            f.write(f"\n\n## {time.strftime('%Y-%m-%d %H:%M')} (free/local swarm) search: {q}\n{txt[:6000]}\n")
    st_ = w / "state.json"
    try:
        st = json.loads(st_.read_text())
    except Exception:
        st = {}
    st["i"] = i + 1
    st_.write_text(json.dumps(st))
    return f"project research topic {i % len(topics)}: {len(txt)} chars"


def next_job():
    """The most useful free-model job right now, or None. Cloud jobs run even while a game runs (no local GPU);
    local-agent research only when no game runs."""
    lab = json.loads((Q / "lab/state.json").read_text())
    act = lab.get("active")
    pd = project_dir()
    if pd:  # lab paused for the user's project: no game research (USER-CONTEXT), the project gets the swarm
        act = None
        try:
            pi = json.loads((Q / "lab/_project/swarm/state.json").read_text()).get("i", 0)
        except Exception:
            pi = 0
        if pi % 3 != 2:  # 2 of 3 jobs: project research; every 3rd: the usual hunt/self/speed rotation
            return ("project", pi)
        try:
            (Q / "lab/_project/swarm").mkdir(parents=True, exist_ok=True)
            (Q / "lab/_project/swarm/state.json").write_text(json.dumps({"i": pi + 1}))
        except Exception:
            pass
    if act and stale(act):
        return ("swarm", act)
    i = _next_hunt()  # every 2 h: hunt for more keyless free models to add to the swarm
    if i is not None:
        return ("hunt", "providers", i)
    i = _next_self()  # every 4 h one self-improvement round, ahead of game research
    if i is not None:
        return ("self", "system", i)
    if act and not pd:
        i = _next_topic(act)
        if i is not None:
            return ("research", act, i)
    for k in ([] if pd else queue_games()):
        i = _next_topic(k, 7 * 86400)
        if i is not None:
            return ("pre-research", k, i)
    if speed_due():  # speed-up hunt runs whenever nothing game-related is due, until saturated
        return ("speed",)
    i = _next_self(gap=0)  # nothing else left: keep improving the system itself
    if i is not None:
        return ("self", "system", i)
    return None


def do_job(job):
    if job[0] == "project":
        return project_research(job[1])
    if job[0] == "speed":
        return speedhunt()
    if job[0] == "swarm":
        return run(job[1])
    if job[0] == "research":
        return research(job[1], job[2])
    if job[0] == "hunt":
        return provider_hunt(job[2])
    if job[0] == "self":
        return self_research(job[2])
    if job[0] == "pre-research":
        return research(job[1], job[2], "PRE-RESEARCH.md")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "agent-models":
        # 2026-11-20 oversee: only cloud_speed_loop's hunt branch refreshed this; in project mode it never ran, the
        # cache aged past la-cloud's 6 h limit and every la-cloud call fell back to the dead pool 'agent' route for 5 days
        print(cloud_agent_models())
    elif len(sys.argv) > 1 and sys.argv[1] == "next":
        j = next_job()
        print(do_job(j) if j else "idle")
    elif len(sys.argv) > 1 and not sys.argv[1].isdigit():
        # 2026-11-21 oversee: `swarm.py --help` ran a 439 s swarm for appid "--help" and left lab/--help/
        print("usage: swarm.py [<steam appid> | next | agent-models]"); sys.exit(2)
    else:
        print(run(sys.argv[1] if len(sys.argv) > 1 else None))
