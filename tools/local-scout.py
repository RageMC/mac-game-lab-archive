#!/usr/bin/env python3
"""Local-model scout: runs all the time on the free local model (Ollama), no Claude usage.

Each cycle: take the next search query, search GitHub, skip repos already seen or in SOURCES.md, read each new repo's
README, and have the local model rate how useful it is for the goal (every Windows game perfect on this M1 Max via
NotProton/CrossOver, plus native ports, decomp/recomp, reverse engineering, translation layers). Useful finds go to
inbox/SCOUT.md, which the runner's discovery round reads first. Uses the free cloud models first, so it keeps running while a game (Wine) runs; local Ollama only when no game runs.
"""
import base64, json, re, subprocess, time, urllib.parse, urllib.request
from datetime import datetime
from pathlib import Path
import sys

Q = Path.home() / "claude-queue"
INBOX = Q / "inbox" / "SCOUT.md"
SEEN = Q / "inbox" / ".scout-seen.json"
QUERIES = Q / "inbox" / "scout-queries.txt"
MODEL = "agent-fast"
GOAL = ("Goal: make every Windows game run perfectly (max performance, zero bugs) on an M1 Max Mac using NotProton "
        "(Wine+FEX+DXMT/MoltenVK) and CrossOver (D3DMetal), or via native Apple Silicon ports (decompilation, static "
        "recompilation, engine re-implementations), plus tools that help diagnose or fix that (reverse engineering, "
        "Ghidra/MCP agents, translation layers, graphics drivers, game compatibility databases).")
DEFAULT_QUERIES = """notproton
crossover wine macos game
dxmt
d3dmetal
moltenvk game
gptk game porting toolkit
wine apple silicon arm64ec
fex-emu macos
kosmickrisp
whisky wine macos
static recompilation macos
recomp pc port macos
decompilation pc port
n64recomp
rexglue
xenonrecomp
ps2recomp
ghidra mcp
decompiler mcp agent
awesome decomp games
source port macos arm64
engine reimplementation open source game
metal translation layer directx
vulkan metal driver macos
game compatibility database macos
anti-cheat wine mac
apple game porting
proton macos"""


def ollama(prompt):
    # free cloud models first (tools/llm.py), local Ollama only when no game runs
    sys.path.insert(0, str(Path(__file__).parent))
    import llm
    if llm.local_paused():
        return llm.cloud(prompt, 200, route="spread", min_len=1, budget=45)[0]
    return llm.ask(prompt, 200, route="cpu")[0]


def _token():
    try:
        return subprocess.run(["/opt/homebrew/bin/gh", "auth", "token"], capture_output=True, text=True, timeout=20).stdout.strip()
    except Exception:
        return ""


def gh(url):
    h = {"Accept": "application/vnd.github+json", "User-Agent": "local-scout"}
    tok = _token()
    if tok:  # read-only API calls with the user's GitHub login: 5000/h instead of 60/h
        h["Authorization"] = f"Bearer {tok}"
    req = urllib.request.Request(url, headers=h)
    return json.load(urllib.request.urlopen(req, timeout=30))


def wine_running():
    return subprocess.run(["pgrep", "-f", r"^[^ ]*wineserver(-x86|-arm64)?( |$)|^[^ ]*notproton/runners/[^ ]*wineserver"], capture_output=True).returncode == 0


def game_issues(seen):
    lab = json.loads((Q / "lab/state.json").read_text())
    ks = [lab.get("active")] if lab.get("active") else []
    try:
        sys.path.insert(0, str(Q / "tools"))
        import swarm
        ks += swarm.queue_games(2)
    except Exception:
        pass
    ks = [k for k in ks if k]
    if not ks:
        return
    k = ks[seen["gi"] // 2 % len(ks)]
    name = lab["games"].get(k, {}).get("name") or k
    q = f'"{name}" is:issue wine OR crossover OR proton OR macos OR d3dmetal'
    items = gh("https://api.github.com/search/issues?" + urllib.parse.urlencode({"q": q, "sort": "updated", "per_page": 15}))["items"]
    seen.setdefault("issues", [])
    out = Q / "lab" / k / "SCOUT.md"
    for it in items:
        url = it["html_url"]
        if url in seen["issues"]:
            continue
        seen["issues"].append(url)
        body = re.sub(r"\s+", " ", it.get("body") or "")[:3000]
        try:
            verdict = ollama(f"Goal: get the Windows game {name} running well on an Apple Silicon Mac (Wine/CrossOver/"
                             f"D3DMetal/DXMT/MoltenVK).\nGitHub issue: {it['title']} ({url}, {it['state']}, "
                             f"{it['comments']} comments)\nBody: {body}\n\nDoes it contain a fix, workaround, setting, or "
                             "root cause useful for that goal? Answer exactly: SCORE: <0-3> | <one sentence: the concrete "
                             "fix/finding, or why not useful>")
        except Exception:
            continue
        m = re.search(r"SCORE:\s*([0-3])\s*\|\s*(.+)", verdict)
        if m and int(m.group(1)) >= 2:
            out.parent.mkdir(exist_ok=True)
            with open(out, "a") as f:
                f.write(f"- [{m.group(1)}] {url} ({it['state']}, {it['updated_at'][:10]}): {m.group(2).strip()[:300]}\n")
        time.sleep(3)
    seen["issues"] = seen["issues"][-20000:]


def free_weekend_check(seen, gap=3600):
    """Hourly: live Steam free weekends for Windows games (game-lab.py free_weekends: 100% discount on a paid game). A new
    one forces a free-pool refresh so the lab queues it ahead of normal candidates while it lasts (user, 2026-11-05).
    Steam only; keyless public store pages."""
    if time.time() - seen.get("fw_ts", 0) < gap:
        return
    seen["fw_ts"] = time.time()
    import importlib.util
    spec = importlib.util.spec_from_file_location("game_lab", str(Q / "tools/game-lab.py"))
    gl = importlib.util.module_from_spec(spec); spec.loader.exec_module(gl)
    now = gl.free_weekends()
    new = [a for a in now if a not in seen.get("fw", [])]
    seen["fw"] = now
    (Q / "lab/free-weekend.json").write_text(json.dumps({"ts": time.time(), "appids": now}))
    if new:
        with open(INBOX, "a") as f:
            f.write(f"- [{datetime.now():%F %H:%M}] live Steam free weekend, Windows: {', '.join(new)} "
                    "(https://store.steampowered.com/search/?specials=1; lab queues them first)\n")
        import os
        os.environ["FREE_POOL_FORCE"] = "1"
        gl.free_pool_refresh()


_GH_STOP = set("""a an and are as at by for from how in into is of on or the to using via vs with without what which why when
github forum forums reddit blog blogs paper papers academic tips guide guides tutorial best latest new open source opensource
discussion discussions thread issue issues site 2024 2025 2026 2027""".split())


def gh_query(topic, year=None):
    """Swarm topics are web-search sentences (site:, quotes, OR, years). GitHub repo search ANDs every word and
    rejects site: (422), so they found nothing for 4 days (2026-11-17 oversee). Keep 3 keywords + a recency filter."""
    t = re.sub(r"\bsite:\S+|\bOR\b|[\"'()]", " ", topic)
    if re.search(r"\b(stars|topic|pushed|language):", t):
        return t.strip()  # already a GitHub query
    words = [w for w in re.findall(r"[A-Za-z0-9][A-Za-z0-9.+#-]*", t) if w.lower() not in _GH_STOP and len(w) > 1]
    if not words:
        return ""
    year = year or datetime.now().year
    # plain search matches name/description only: 3 words found 0 repos in 3 of 3 live rounds; readme too finds most
    return " ".join(words[:3]) + f" in:name,description,readme,topics pushed:>{year - 1}-01-01"


def scout_beat(**kw):
    """Heartbeat for runner.health_problems(): last round, last time GitHub returned items, last time we wrote a finding."""
    f = Q / "lab" / ".scout-health.json"
    try:
        d = json.loads(f.read_text())
    except Exception:
        d = {}
    d.update(kw)
    d["t"] = time.time()
    f.write_text(json.dumps(d))


def record_ratings(rated):
    try:
        health = json.loads((Q / "lab/.scout-health.json").read_text())
    except (OSError, ValueError):
        health = {}
    failures = health.get("rating_empty_rounds", 0)
    scout_beat(rating_empty_rounds=0 if rated else failures + 1, rating_round=time.time())


def speed_repos(seen):
    sys.path.insert(0, str(Path(__file__).parent))
    import swarm
    extra = Q / "lab/swarm-self/speed-topics-extra.txt"
    topics = swarm.SPEED_TOPICS + ([l.strip() for l in extra.read_text().splitlines() if l.strip()] if extra.exists() else [])
    i = seen.get("si", 0)
    seen["si"] = i + 1
    q = topics[i % len(topics)]
    gq = gh_query(q)
    if not gq:
        return
    items = gh("https://api.github.com/search/repositories?" + urllib.parse.urlencode({"q": gq, "sort": "stars", "per_page": 8}))["items"]
    scout_beat(round=time.time(), **({"items": time.time()} if items else {}))
    done = set(seen.setdefault("speed", []))
    out = []
    attempted = rated = 0
    for r in items:
        if r["full_name"] in done:
            continue
        attempted += 1
        try:  # 2026-11-19: one failed model call aborted the whole round (and the repo was already marked done)
            v = ollama("A Mac lab runs Windows games via Wine, driven by a Claude Code runner with tight usage limits plus free "
                   "keyless cloud LLMs and a local Ollama agent. Would this repo make that system faster or save Claude usage? "
                   "Answer 'YES: <one line how>' or 'NO'. Repo: " + r["full_name"] + " - " + (r.get("description") or "")[:300]) or ""
        except Exception as e:
            print("speed_repos:", r["full_name"], e, file=sys.stderr)
            continue
        verdict = re.fullmatch(r"\s*(?:NO\.?|YES:[ \t]*(\S[^\n]*))\s*", v, re.I)
        if not verdict:
            continue
        rated += 1
        done.add(r["full_name"])
        if verdict[1]:
            out.append(f"- {r['html_url']} ({r['stargazers_count']} stars) | {verdict[1][:200]} | unverified (scout)")
    if attempted:
        record_ratings(rated)
    seen["speed"] = sorted(done)[-3000:]
    SEEN.write_text(json.dumps(seen))
    if out:
        scout_beat(found=time.time())
        with open(Q / "inbox/SPEEDUP-FINDINGS.md", "a") as f:
            f.write(f"\n\n## {time.strftime('%Y-%m-%d %H:%M')} scout GitHub: {gq} (topic: {q[:120]})\n" + "\n".join(out) + "\n")
        try:  # 2026-11-11 oversee: only the scout writes here while the lab runs, so trim here too (was 496 KB, never rotated)
            sys.path.insert(0, str(Path(__file__).parent))
            from swarm import rotate_findings
            rotate_findings(Q / "inbox/SPEEDUP-FINDINGS.md")
        except Exception:
            pass


POPULAR_Q = [  # user, 2026-11-08 ("why do I have to keep finding this myself"): the big, popular tools in our fields
    "claude code stars:>300 pushed:>{d}", "topic:claude-code stars:>300 pushed:>{d}", "mcp server tokens context stars:>300 pushed:>{d}",
    "llm agent context window reduce tokens stars:>500 pushed:>{d}", "free llm api stars:>500 pushed:>{d}",
    "ollama mlx apple silicon stars:>500 pushed:>{d}", "wine macos apple silicon games stars:>50 pushed:>{d}",
    "crossover d3dmetal stars:>30 pushed:>{d}", "dxmt OR mullion OR moltenvk stars:>30 pushed:>{d}",
    "game porting toolkit stars:>50 pushed:>{d}", "mod manager linux macos wine stars:>200 pushed:>{d}",
    "awesome claude code stars:>500", "steam proton macos stars:>50 pushed:>{d}",
    # topic tags (2026-11-08 test: keyword search missed context-mode and MetalSharp; their tags find both)
    '"context window" coding agent stars:>1000', "claude code plugin stars:>2000", "topic:claude-code-plugins stars:>500",
    "topic:claude-code-hooks stars:>300", "topic:mcp-server stars:>3000 pushed:>{d}", "topic:claude-code stars:>2000",
    "topic:wine topic:macos stars:>30", "topic:apple-silicon topic:wine stars:>20", "topic:game-porting-toolkit stars:>20",
    "topic:dxmt stars:>10", "topic:crossover topic:macos stars:>20", "topic:vortex topic:mod-manager stars:>50",
    "topic:ollama topic:apple-silicon stars:>300", "topic:local-llm topic:mlx stars:>500"]


def _known(name):
    """Already seen by the system (knowledge, tasks, done, rejected list)?"""
    short = name.split("/")[-1].lower()
    for d in ("knowledge", "tasks", "done", "tasks-held"):
        r = subprocess.run(["grep", "-rilF", name, str(Q / d)], capture_output=True, text=True)
        if r.stdout.strip():
            return True
    r = subprocess.run(["grep", "-ilF", short, str(Q / "knowledge/rejected-tools.md")], capture_output=True, text=True)
    return bool(r.stdout.strip())


def popular_tools(seen, gap=6 * 3600, max_tasks_day=3):
    """Every 6 h: high-star, recently active repos in the system's fields. Relevant + not known -> an evaluation task for
    the runner right away (found must turn into tested, not sit in an inbox). Up to 3 new eval tasks per day."""
    if time.time() - seen.get("pop_t", 0) < gap:
        return
    seen["pop_t"] = time.time()
    since = time.strftime("%Y-%m-%d", time.localtime(time.time() - 60 * 86400))
    done = set(seen.setdefault("pop", []))
    day = time.strftime("%Y%m%d")
    made = seen.setdefault("pop_tasks", {}).get(day, 0)
    for q in POPULAR_Q:
        try:
            items = gh("https://api.github.com/search/repositories?" + urllib.parse.urlencode(
                {"q": q.format(d=since), "sort": "stars", "per_page": 30}))["items"]
        except Exception:
            continue
        for r in items:
            n = r["full_name"]
            if n in done:
                continue
            done.add(n)
            if _known(n):
                continue
            v = ollama(GOAL + "\nThe system: Claude Code runner with tight usage limits + free keyless LLMs + local Ollama, "
                       "a game lab (Wine/CrossOver/NotProton/D3DMetal/DXMT/Mullion), mod support (Nexus/Vortex) planned.\n"
                       f"Repo {n} ({r['stargazers_count']} stars, pushed {r['pushed_at'][:10]}): {(r.get('description') or '')[:400]}\n"
                       "Would adopting it clearly help this system (faster games, less Claude usage, better research/tools)? "
                       "Answer 'YES: <one line how>' or 'NO'. Say NO for paid/account-only services.") or ""
            if not v.strip().upper().startswith("YES"):
                continue
            line = f"- {r['html_url']} ({r['stargazers_count']}★, {r['pushed_at'][:10]}) | {v.strip()[4:].strip()[:200]}"
            with open(Q / "inbox/POPULAR-TOOLS.md", "a") as f:
                f.write(line + "\n")
            if made < max_tasks_day:
                made += 1
                kind = ""  # 2026-11-11: "lab-" prefix sent tool evals (e.g. a "mods" list) to game lane G; runner.lane_of keeps evals in S
                (Q / "tasks" / f"{time.strftime('%Y%m%d-%H%M')}-{kind}eval-{re.sub(r'[^a-z0-9]+', '-', n.lower())[:40]}.md").write_text(
                    f"cwd: ~/claude-queue\nFound by the scout's popular-tools sweep (user 2026-11-08: the system must find these "
                    f"itself). Repo: {r['html_url']} ({r['stargazers_count']} stars, pushed {r['pushed_at'][:10]}): "
                    f"{(r.get('description') or '')[:400]}\nScout's reason: {v.strip()[4:].strip()[:300]}\n"
                    "Evaluate it for real: read the README/docs (free models for bulk), decide if it fits (no accounts, no paid "
                    "service, no piracy), and if it does, try it in the smallest safe way and measure (lab/CHANGES.md keep/revert). "
                    "Record the verdict with evidence in knowledge/ (or knowledge/rejected-tools.md) and one line in REPORT.md.\n")
    seen["pop"] = sorted(done)[-5000:]
    seen["pop_tasks"] = {day: made}
    SEEN.write_text(json.dumps(seen))


def main():
    INBOX.parent.mkdir(exist_ok=True)
    if not QUERIES.exists():
        QUERIES.write_text(DEFAULT_QUERIES + "\n")
    try:
        seen = json.loads(SEEN.read_text())
    except Exception:
        seen = {"repos": [], "qi": 0}
    try:  # baseline for the runner's "no repos / no finding" checks (kept across restarts)
        if "start" not in json.loads((Q / "lab/.scout-health.json").read_text()):
            raise ValueError
    except Exception:
        scout_beat(start=time.time())
    while True:
        try:
            popular_tools(seen)
        except Exception as e:
            print("popular_tools:", e, file=sys.stderr)
        # cloud models (llm.ask) keep the scout working while a game runs; only the lab pause stops it
        if (Q / "lab/PAUSE").exists():
            # user, 2026-11-07: games paused; the scout hunts GitHub for ways to speed the system up (cloud models rate)
            try:
                speed_repos(seen)
            except Exception as e:
                print("speed_repos:", e, file=sys.stderr)
            time.sleep(240)
            continue
        # every other round: GitHub issues about the lab's current or next games (user, 2026-11-05: all hands on the
        # games being fixed); findings go to lab/<id>/SCOUT.md for the next attempt
        try:
            free_weekend_check(seen)
        except Exception:
            pass
        seen["gi"] = seen.get("gi", 0) + 1
        if seen["gi"] % 2 == 0:
            try:
                game_issues(seen)
            except Exception:
                pass
            SEEN.write_text(json.dumps(seen))
            time.sleep(60)
            continue
        # The runner (or Claude) can append queries; STRATEGY.md search terms are picked up too.
        qs = [l.strip() for l in QUERIES.read_text().splitlines() if l.strip() and not l.startswith("#")]
        q = qs[seen["qi"] % len(qs)]
        seen["qi"] += 1
        sources = (Q / "SOURCES.md").read_text(errors="ignore").lower() if (Q / "SOURCES.md").exists() else ""
        try:
            items = gh("https://api.github.com/search/repositories?" + urllib.parse.urlencode(
                {"q": f"{q} pushed:>{datetime.now().year - 1}-01-01", "sort": "updated", "per_page": 15}))["items"]
        except Exception as e:
            time.sleep(120)
            continue
        scout_beat(round=time.time(), **({"items": time.time()} if items else {}))
        for r in items:
            name = r["full_name"]
            if name in seen["repos"] or name.lower() in sources:
                continue
            seen["repos"].append(name)
            SEEN.write_text(json.dumps(seen))  # survive restarts without re-rating
            try:
                readme = base64.b64decode(gh(f"https://api.github.com/repos/{name}/readme")["content"]).decode(errors="ignore")
            except Exception:
                readme = ""
            readme = re.sub(r"\s+", " ", readme)[:3500]
            try:
                verdict = ollama(f"{GOAL}\n\nRepo: {name} ({r['stargazers_count']} stars, updated {r['pushed_at'][:10]})\n"
                                 f"Description: {r.get('description')}\nREADME excerpt: {readme}\n\n"
                                 "Rate usefulness for the goal: 0 = unrelated, 1 = marginal, 2 = useful, 3 = very useful. "
                                 "Answer exactly as: SCORE: <n> | <one sentence: what it is and how it helps>")
            except Exception:
                continue
            m = re.search(r"SCORE:\s*([0-3])\s*\|\s*(.+)", verdict)
            if m and int(m.group(1)) >= 2:
                scout_beat(found=time.time())
                with open(INBOX, "a") as f:
                    f.write(f"- [{m.group(1)}] https://github.com/{name} ({r['stargazers_count']}★, {r['pushed_at'][:10]}, "
                            f"query '{q}') — {m.group(2).strip()[:300]}\n")
            time.sleep(3)
        seen["repos"] = seen["repos"][-20000:]
        SEEN.write_text(json.dumps(seen))
        time.sleep(60)  # GitHub search: stay well under 10 unauthenticated requests per minute


if __name__ == "__main__":
    main()
