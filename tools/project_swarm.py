#!/usr/bin/env python3
"""project_swarm: every usable free cloud model works on the user's project at the same time, nonstop.

user, 2026-11-13: "all free models need to be working at maximum capacity and all free models that can be used at
the same time need to all be in use". Only Claude usage is paced; free models never idle.

Design (zero Claude tokens):
- one worker thread per chat model the freellm proxy lists (re-read hourly, so new keys/models join on their own);
- a shared job queue of (topic, page) units: topics = the numbered "Not done yet" items in <project>/docs/STATUS.md,
  pages = keyless search results for several angles of each topic (cached), page text fetched once and cached;
- each job: the model reads one page for one topic and returns findings, each with an exact quote; only findings
  whose quote is found verbatim in the page are kept (grounding, like fanout.py), appended to
  <project>/docs/research/SWARM.md with the source URL and model;
- per-model backoff on 429/5xx (doubling to 30 min) and a 6 h benching after repeated hard errors, so rate limits are
  respected without anyone idling who can still work; at most PER_PROVIDER concurrent calls per keyless provider.
Runs inside local-worker's cloud thread while ~/claude-queue/PROJECT is set and lab/PAUSE exists.
"""
import hashlib, html, json, os, pathlib, random, re, sys, threading, time, urllib.request

Q = pathlib.Path.home() / "claude-queue"
sys.path.insert(0, str(Q / "tools"))
import swarm  # noqa: E402

W = Q / "lab/_project/pool"
PROXY = "http://127.0.0.1:8765/v1"
GH = "/opt/homebrew/bin/gh"  # absolute: the LaunchAgent PATH has no Homebrew
ANGLES = ["", "github", "source code", "issue workaround", "iOS JIT", "Metal", "performance", "2026",
          "reddit", "documentation", "pull request", "benchmark"]
SKIP = re.compile(r"embed|tts|whisper|asr|image|flux|guard|safety|rerank|moderation|vision-only|ocr|lora|1\.7b|-3b|-2b|-1b|8b-", re.I)
KEYLESS = ("pollinations", "llm7", "ovh", "kilo", "opencode")
PER_PROVIDER = {p: 3 for p in KEYLESS}
_lock = threading.Lock()
_refilling = threading.Lock()
_gh = threading.Semaphore(4)  # GitHub secondary rate limit: few concurrent requests
_sem = {}
_UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Safari/605.1.15"



def circuit_wait(model):
    """Seconds until the freellmpool circuit for this model (or its whole provider) reopens, plus jitter; 0 if unknown."""
    import random
    try:
        r = json.load(open(os.path.expanduser("~/.config/freellmpool/route_health.json")))["routes"]
        now = time.time()
        until = max((r.get(k) or {}).get("open_until", 0) for k in (model, model.split("/")[0] + "/*"))
        return int(min(max(until - now, 0), 6 * 3600)) + random.randint(5, 40) if until > now else 0
    except Exception:
        return 0

def jload(p, d):
    try:
        return json.loads(p.read_text())
    except Exception:
        return d


def jsave(p, d):
    p.parent.mkdir(parents=True, exist_ok=True)
    t = p.with_suffix(".tmp")
    t.write_text(json.dumps(d))
    t.replace(p)


def models():
    f = W / "models.json"
    d = jload(f, {})
    if time.time() - d.get("t", 0) < 3600 and d.get("ids"):
        return d["ids"]
    try:
        ids = [m["id"] for m in json.load(urllib.request.urlopen(PROXY + "/models", timeout=15))["data"]]
    except Exception:
        return d.get("ids", [])
    ids = [i for i in ids if "/" in i and not SKIP.search(i)]
    jsave(f, {"t": time.time(), "ids": ids})
    return ids


def page_text(u):
    """Readable text of a page (GitHub repos: README via the API), cached 7 days."""
    h = hashlib.sha1(u.encode()).hexdigest()[:16]
    f = W / "pages" / f"{h}.txt"
    if f.exists() and time.time() - f.stat().st_mtime < 7 * 86400:
        return f.read_text(errors="ignore")
    mi = re.match(r"https://github\.com/([^/]+/[^/]+)/(?:issues|pull)/(\d+)", u)
    if mi:
        import subprocess
        try:
          with _gh:
            a = subprocess.run([GH, "api", f"repos/{mi.group(1)}/issues/{mi.group(2)}", "--jq", ".title+\"\\n\"+(.body//\"\")"],
                               capture_output=True, text=True, timeout=30).stdout
            time.sleep(0.5)
            c = subprocess.run([GH, "api", f"repos/{mi.group(1)}/issues/{mi.group(2)}/comments?per_page=60", "--jq",
                                ".[]|\"--- \"+.user.login+\": \"+.body"], capture_output=True, text=True, timeout=30).stdout
            t = (a + "\n" + c).strip()[:24000]
        except Exception:
            t = ""
        if t:  # never cache a failed fetch
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(t)
        return t
    m = re.match(r"https://github\.com/([^/]+/[^/#?]+)/?$", u)
    src = f"https://raw.githubusercontent.com/{m.group(1)}/HEAD/README.md" if m else u
    try:
        rq = urllib.request.Request(src, headers={"User-Agent": _UA})
        b = urllib.request.urlopen(rq, timeout=20).read(1_500_000).decode("utf-8", "replace")
    except Exception:
        b = ""
    if "<html" in b[:2000].lower() or "<body" in b.lower()[:5000]:
        b = re.sub(r"(?is)<(script|style|nav|header|footer|svg)[^>]*>.*?</\1>", " ", b)
        b = html.unescape(re.sub(r"<[^>]+>", " ", b))
    t = re.sub(r"[ \t]+", " ", re.sub(r"\n\s*\n+", "\n", b)).strip()[:24000]
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(t)
    return t


def search(q, n=10):
    """GitHub search through the user's logged-in gh (keyless engines block this Mac), then the keyless fallback."""
    import subprocess, urllib.parse
    out = []
    for kind, fmt in (("repositories", ".items[]|[.full_name+\": \"+(.description//\"\"), .html_url]|@tsv"),
                      ("issues", ".items[]|[.title, .html_url]|@tsv")):
        try:
            r = subprocess.run([GH, "api", "-X", "GET", f"search/{kind}", "-f", f"q={q}", "-f", "per_page=6", "--jq", fmt],
                               capture_output=True, text=True, timeout=30)
            for l in r.stdout.splitlines():
                t, _, u = l.partition("\t")
                if u:
                    out.append((t[:110], u))
        except Exception:
            pass
    if len(out) < 3:
        out += swarm.search_results(q, n=n)
    return out[:n]


REPOS = ["Leviidev/Henge", "willfaust/madeira", "thebcd69/bcd-games", "mxhm11cr/LinuxRunner", "FEX-Emu/FEX",
         "3Shain/DXMT", "StikDebug/StikDebug", "StikDebug/StikJIT", "utmapp/UTM", "ish-app/ish", "KhronosGroup/MoltenVK",
         "HansKristian-Work/vkd3d-proton", "doitsujin/dxvk", "ptitSeb/box64", "Gcenx/macOS_Wine_builds",
         "Whisky-App/Whisky", "Sikarugir-App/Sikarugir", "brunodev85/winlator", "tianocore/edk2", "virglrenderer/virglrenderer"]


def repos():
    out = list(REPOS)
    try:
        pd = swarm.project_dir()
        txt = (pathlib.Path(pd) / "CREDITS.md").read_text(errors="ignore") if pd else ""
        for r in re.findall(r"github\.com/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)", txt):
            r = re.sub(r"(\.git)?[.)]*$", "", r)
            if r.lower() not in {x.lower() for x in out}:
                out.append(r)
    except Exception:
        pass
    return out


def issue_jobs(topics, st):
    """Pages from the upstream and related repos' issues/PRs (newest first, all states), each matched to the topic
    it shares the most words with. A page of 50 per repo per refill; st['ipage'] remembers where each repo is."""
    import subprocess
    words = [set(w.lower() for w in re.findall(r"[A-Za-z][A-Za-z0-9.+-]{3,}", t)) for t in topics]
    out = []
    for r in repos():
        pg = st.setdefault("ipage", {}).get(r, 1)
        if pg < 0 and time.time() + pg < 3 * 86400:
            continue  # paged to the end recently
        if pg < 0 or pg > 40:
            pg = 1  # restart from the newest issues (done-set skips what was already read)
        try:
            res = subprocess.run([GH, "api", "-X", "GET", f"repos/{r}/issues", "-f", "state=all", "-f", "per_page=50",
                                  "-f", f"page={pg}", "--jq", ".[]|[.title, .html_url, (.comments|tostring), ((.body//\"\")|gsub(\"[\\t\\r]\";\" \")|gsub(\"\\n\";\" \\\\n \"))]|@tsv"],
                                 capture_output=True, text=True, timeout=60).stdout
        except Exception:
            continue
        st["ipage"][r] = pg + 1 if res.strip() else -int(time.time())  # finished: restart after 3 days for new issues
        for l in res.splitlines():
            t, u, nc, body = (l.split("\t") + ["", "", "0", ""])[:4]
            cf = W / "pages" / f"{hashlib.sha1(u.encode()).hexdigest()[:16]}.txt"
            if body and not cf.exists() and nc == "0":  # no comments: the list already has the whole page
                cf.parent.mkdir(parents=True, exist_ok=True)
                cf.write_text((t + "\n" + body.replace(" \\n ", "\n"))[:24000])
            tw = set(w.lower() for w in re.findall(r"[A-Za-z][A-Za-z0-9.+-]{3,}", t))
            best = max(range(len(topics)), key=lambda i: len(tw & words[i])) if topics else 0
            out.append((best, topics[best], u, t))
    return out


def refill():
    """Add (topic, url) jobs for every topic x angle not searched in the last day."""
    pd = swarm.project_dir()
    if not pd:
        return []
    topics = swarm.project_topics(pd)
    st = jload(W / "queue.json", {"jobs": [], "done": {}, "searched": {}})
    have = {(j["t"], j["u"]) for j in st["jobs"]}
    have0 = set(have)
    qs = []
    for ai, a in enumerate(ANGLES):  # angle-major: every topic gets its first searches before any gets a 2nd
        for ti, t in enumerate(topics):
            q = (" ".join(t.split()[:10]) + " " + a).strip()
            if time.time() - st["searched"].get(q, 0) >= (6 * 3600 if len(st["jobs"]) < 50 else 86400):
                qs.append((ti, t, q))
    qs = qs[:12] if len(st["jobs"]) > 100 else qs[:4]  # a batch at a time, so workers start within a minute; the next refill continues
    if not qs and not st["jobs"]:  # 2026-11-17 oversee: 72 fixed queries ran out in <6 h and ~80 workers idled for hours
        qs = fresh_queries(topics, st)
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(2) as ex:  # GitHub search API: 30 requests/minute
        res = list(ex.map(lambda x: search(x[2], n=10), qs))
    for (ti, t, q), rs in zip(qs, res):
        st["searched"][q] = time.time()
        for title, u in rs:
            if f"{ti}|{u}" in st["done"] or (t, u) in have:
                continue
            st["jobs"].append({"t": t, "u": u, "title": title})
            have.add((t, u))
    if True:  # search alone can't feed ~80 workers: add a page of issues/PRs from every repo
        for ti, t, u, title in issue_jobs(topics, st):
            if f"{ti}|{u}" in st["done"] or (t, u) in have:
                continue
            st["jobs"].append({"t": t, "u": u, "title": title})
            have.add((t, u))
    new = st["jobs"][len(have0):] if False else [j for j in st["jobs"] if (j["t"], j["u"]) not in have0]
    random.shuffle(new)
    with _lock:  # merge: other threads popped jobs and wrote 'done' while we searched
        cur = jload(W / "queue.json", {"jobs": [], "done": {}, "searched": {}})
        cur["searched"].update(st["searched"])
        cur["ipage"] = {**cur.get("ipage", {}), **st.get("ipage", {})}
        hv = {(j["t"], j["u"]) for j in cur["jobs"]}
        cur["jobs"] = [j for j in new if (j["t"], j["u"]) not in hv] + cur["jobs"]
        jsave(W / "queue.json", cur)
        return cur["jobs"]


def fresh_queries(topics, st, k=8):
    """New short GitHub-search queries for one topic (rotating), written by a free model, never searched before.
    At most one model call per 2 min (16 GitHub searches), so an exhausted source cannot spin."""
    f = W / "fresh-q.json"
    c = jload(f, {"t": 0, "i": 0})
    if not topics or time.time() - c.get("t", 0) < 120:
        return []
    ti = c.get("i", 0) % len(topics)
    t = topics[ti]
    c.update(t=time.time(), i=ti + 1)
    jsave(f, c)
    seen = [q for q in st["searched"] if q.startswith(" ".join(t.split()[:4]))][-30:]
    try:
        out = swarm.llm.ask("Open engineering problem in an iOS/iPadOS app that runs Windows, macOS and Linux "
                            f"(emulation + translation, JIT, Metal):\n{t}\n\nAlready searched:\n" + "\n".join(seen) +
                            f"\n\nWrite {k * 2} NEW GitHub search queries (3-6 keywords each, one per line, no numbering, "
                            "no quotes) naming concrete projects, APIs, files, error messages or techniques that would find "
                            "code, issues or PRs solving it. Different angles from the ones already searched. Only the queries.", 400)
        out = out[0] if isinstance(out, (tuple, list)) else out
    except Exception as e:
        log(f"fresh_queries failed: {e}")
        return []
    qs = []
    for l in str(out or "").splitlines():
        q = re.sub(r"^[\s\d.)*-]+", "", l).strip(" \"'`")
        if 6 < len(q) < 90 and q not in st["searched"] and len(q.split()) <= 8:
            qs.append((ti, t, q))
    log(f"fresh_queries: topic {ti} -> {len(qs[:k])} new")
    return qs[:k]


def take():
    with _lock:
        st = jload(W / "queue.json", {"jobs": [], "done": {}, "searched": {}})
        if st["jobs"]:
            j = st["jobs"].pop()
            jsave(W / "queue.json", st)
            if len(st["jobs"]) < 150 and not _refilling.locked():
                threading.Thread(target=_bg_refill, daemon=True).start()
            return j
        if _refilling.locked():
            return None
    _bg_refill()
    return None


def log(msg):
    try:
        # 2026-11-15 oversee: errors.log reached 12.5 MB / 250k lines (84% "refill" lines); rotate at 4 MB
        _ef = W / "errors.log"
        if _ef.exists() and _ef.stat().st_size > 4_000_000:
            _ef.replace(W / "errors.log.1")
        if msg.startswith("refill:") and int(time.time()) % 600 > 30:
            return  # refill lines only about once per 10 min
        with open(W / "errors.log", "a") as f:
            f.write(f"{time.strftime('%F %T')} {msg}\n")
    except Exception:
        pass


def _bg_refill():
    if _refilling.acquire(blocking=False):
        try:
            t = time.time()
            n = len(refill())
            log(f"refill: queue {n} ({time.time() - t:.0f}s)")
        except Exception as e:
            import traceback
            log("refill failed: " + traceback.format_exc()[-400:].replace("\n", " | "))
        finally:
            _refilling.release()


def finish(j, ok):
    with _lock:
        st = jload(W / "queue.json", {"jobs": [], "done": {}, "searched": {}})
        pd = swarm.project_dir()
        ti = swarm.project_topics(pd).index(j["t"]) if pd and j["t"] in swarm.project_topics(pd) else -1
        st["done"][f"{ti}|{j['u']}"] = time.time()
        if not ok:
            st["jobs"].insert(0 if j.get("type") == "verify" else len(st["jobs"]) // 2, j)  # retry later
        jsave(W / "queue.json", st)


def norm(s):
    return re.sub(r"\s+", " ", s).strip().lower()


def chat(model, prompt, timeout=180, max_tokens=1500):
    body = {"model": model, "messages": [{"role": "user", "content": prompt}], "max_tokens": max_tokens}
    rq = urllib.request.Request(PROXY + "/chat/completions", json.dumps(body).encode(), {"Content-Type": "application/json"})
    d = json.load(urllib.request.urlopen(rq, timeout=timeout))
    if "choices" not in d:
        raise RuntimeError(str(d.get("error", d))[:200])
    return d["choices"][0]["message"].get("content") or ""


def _hard(e):
    # 2026-11-15 oversee: 402 (credits used up, e.g. Hugging Face monthly) was not "hard", so 15.6k retries piled up
    return any(c in str(e) for c in ("402", "404", "400", "401", "403", "410"))


def work(model, stop):
    hard = 0
    while not stop():
        try:
            _work(model, stop)
        except Exception as e:  # a worker never dies: log and carry on
            try:
                with open(W / "errors.log", "a") as f:
                    f.write(f"{time.strftime('%F %T')} {model}: {type(e).__name__}: {e}\n")
            except Exception:
                pass
            # verify() errors land here: bench a model that keeps failing hard (gone / no credits) for 6 h
            hard = hard + 1 if _hard(e) else 0
            if hard >= 3:
                log(f"{model}: benched 6 h after 3 hard errors ({str(e)[:60]})")
                for _ in range(6 * 360):
                    if stop():
                        return
                    time.sleep(10)
                hard = 0
            time.sleep(30)


def _work(model, stop):
    prov = model.split("/")[0]
    sem = _sem.setdefault(prov, threading.Semaphore(PER_PROVIDER.get(prov, 4)))
    back, hard = 30, 0
    stats = W / "stats.json"
    while not stop():
        j = take()
        if not j:
            time.sleep(20)
            continue
        if j.get("type") == "verify":
            if j["by"].split("/")[0] == prov:  # a different provider must review it
                finish(j, False); time.sleep(5); continue
            verify(model, sem, j)
            continue
        txt = page_text(j["u"])
        if not txt:  # fetch failed (rate limit): put it back once, then give up on it
            j["fails"] = j.get("fails", 0) + 1
            finish(j, j["fails"] >= 2)
            time.sleep(20)
            continue
        if len(txt) < 300:
            finish(j, True)
            continue
        prompt = ("You help build an open-source iPhone/iPad app that runs Windows (Wine+FEX+DXMT/D3D12 on Metal), macOS "
                  "(own arm64 JIT emulator, Henge) and Linux userspace, jailed, JIT via StikDebug. Open problem: "
                  f"{j['t']}\n\nPage {j['u']}:\n{txt[:14000]}\n\nList up to 5 concrete findings from THIS page that help "
                  "with the open problem (techniques, code locations, flags, versions, pitfalls). Format each as:\n"
                  "- <finding> | QUOTE: \"<exact words copied from the page, 6-30 words>\"\nIf nothing helps, reply only: none")
        try:
            with sem:
                out = chat(model, prompt)
            back, hard = 30, 0
        except Exception as e:
            finish(j, False)
            s = str(e)
            hard += _hard(s)
            if hard >= 3:
                time.sleep(6 * 3600)  # benched: model gone or not allowed; re-checked after 6 h
                hard = 0
            else:
                w = circuit_wait(model) if ("502" in s or "circuit" in s or "exhausted" in s) else 0
                if w:  # proxy says this route/provider is cooling down: sleep exactly until it reopens, no doubling
                    time.sleep(w)
                else:
                    time.sleep(back)
                    back = min(back * 2, 1800)
            continue
        page = norm(txt)
        keep = []
        for line in out.splitlines():
            m = re.search(r'QUOTE:\s*["“](.+?)["”]', line)
            # 2026-11-19 oversee: 106 kept lines were the prompt's own "<finding>" placeholder with a real quote
            what = line.split("QUOTE:")[0].strip(" -*|\t")
            if m and len(m.group(1)) > 15 and norm(m.group(1)) in page and len(what) >= 12 and not what.startswith("<"):
                keep.append(line.strip())
        finish(j, True)
        for k in keep[:5]:  # peer review (awesome-agent-swarm: "the author does not get the last word")
            with _lock:
                st = jload(W / "queue.json", {"jobs": [], "done": {}, "searched": {}})
                st["jobs"].append({"type": "verify", "t": j["t"], "u": j["u"], "f": k, "by": model})
                jsave(W / "queue.json", st)
        if keep:
            pd = swarm.project_dir()
            if pd:
                with _lock:
                    (pd / "docs/research").mkdir(parents=True, exist_ok=True)
                    with open(pd / "docs/research/SWARM.md", "a") as f:
                        f.write(f"\n\n### {time.strftime('%Y-%m-%d %H:%M')} {j['u']}\nTopic: {j['t'][:120]}\nModel: {model} "
                                f"(quotes verified against the page)\n" + "\n".join(keep[:5]) + "\n")
                    # 2026-11-15 oversee: SWARM.md reached 10.6 MB (never rotated); oldest sections -> SWARM-ARCHIVE.md
                    sw = pd / "docs/research/SWARM.md"
                    if sw.stat().st_size > 1_500_000:
                        swarm.rotate_findings(sw, limit=1_500_000, keep=800_000, mark="\n\n### 20")
        with _lock:
            s = jload(stats, {})
            r = s.setdefault(model, {"jobs": 0, "kept": 0, "t": 0})
            r["jobs"] += 1; r["kept"] += len(keep); r["t"] = time.time()
            jsave(stats, s)


def verify(model, sem, j):
    txt = page_text(j["u"])
    m = re.search(r'QUOTE:\s*["“](.+?)["”]', j["f"])
    if not txt or not m:
        finish(j, True); return
    i = norm(txt).find(norm(m.group(1)))
    ctx = norm(txt)[max(0, i - 2500): i + 2500]
    with sem:
        out = chat(model, f"Open problem: {j['t']}\nPage {j['u']} (excerpt):\n{ctx}\n\nClaimed finding: {j['f']}\n\n"
                          "Is the finding accurate to the page AND useful for the open problem? Reply YES or NO, then one "
                          "short reason.", timeout=120)
    finish(j, True)
    ok = out.strip().upper().startswith("YES")
    pd = swarm.project_dir()
    if ok and pd:
        with _lock:
            with open(pd / "docs/research/SWARM-CONFIRMED.md", "a") as f:
                f.write(f"- [{j['t'][:60]}] {j['f']} — {j['u']} (found by {j['by']}, confirmed by {model})\n")
    with _lock:
        s_ = jload(W / "stats.json", {})
        r = s_.setdefault(model, {"jobs": 0, "kept": 0, "t": 0})
        r["jobs"] += 1; r["verified"] = r.get("verified", 0) + ok; r["t"] = time.time()
        jsave(W / "stats.json", s_)


DIGEST_MODELS = ["nvidia/nvidia/nemotron-3-ultra-550b-a55b", "gemini/gemini-3-flash-preview",
                 "cloudflare/@cf/openai/gpt-oss-120b", "ovh/Qwen3.6-27B",
                 # 2026-11-15 oversee: all 4 above sat circuit-open (swarm rate limits) for hours; more strong fallbacks
                 "openrouter/nvidia/nemotron-3-ultra-550b-a55b:free", "zhipu/glm-4.7-flash",
                 "nvidia/mistralai/mistral-large-4-1t-a52b",
                 # 2026-11-17 18:40 oversee: all 7 above sat in the proxy's persistent circuit-open state (the swarm's
                 # own load) and DIGEST.md stopped for 3 h (165 x 502). These two handled a real 45 KB digest by hand
                 # (67 s / 71 s) while the others were open.
                 "kilo/nvidia/nemotron-3-ultra-550b-a55b:free", "ovh/gpt-oss-120b"]
ROUTE_HEALTH = pathlib.Path.home() / ".config/freellmpool/route_health.json"


def route_open(m):
    """True if the proxy would skip this route right now (persistent circuit open on the model or its provider)."""
    try:
        d = json.loads(ROUTE_HEALTH.read_text())
        rows, now = d.get("routes", d), time.time()
        for k in (m, m.split("/")[0] + "/*"):
            r = rows.get(k)
            if isinstance(r, dict) and r.get("state") != "closed" and \
                    max(r.get("open_until", 0), r.get("half_open_until", 0)) > now:
                return True
    except Exception:
        pass
    return False


CONFIRMED_LIMIT, CONFIRMED_KEEP = 2_000_000, 1_000_000


def digest_loop(stop):
    """Every 2 h a strong free model condenses new confirmed findings into docs/research/DIGEST.md (per open
    problem, deduped, sources kept), so Claude reads one short page instead of the raw notes."""
    while not stop():
        try:
            pd = swarm.project_dir()
            src = pd / "docs/research/SWARM-CONFIRMED.md" if pd else None
            stf = W / "digest.json"
            st = jload(stf, {"off": 0, "t": 0})
            # 2026-11-17 oversee: SWARM-CONFIRMED.md (tracked in the project repo) reached 7.3 MB (+~1.5 MB/day, never
            # rotated). Oldest lines -> SWARM-CONFIRMED-ARCHIVE.md; digest offset shifts by what moved.
            if src and src.exists() and src.stat().st_size > CONFIRMED_LIMIT:
                with _lock:
                    _moved = swarm.rotate_findings(src, limit=CONFIRMED_LIMIT, keep=CONFIRMED_KEEP, mark="\n- [")
                if _moved:
                    st["off"] = max(0, st["off"] - _moved)
                    jsave(stf, st)
                    with open(W / "errors.log", "a") as f:
                        f.write(f"{time.strftime('%F %T')} confirmed: rotated {_moved} chars to archive\n")
            # 2026-11-15 oversee: confirmed findings grew ~1.6 MB/day while 60 KB per 2 h was digested (2.3 MB behind);
            # with a backlog the digest runs every 20 min until it catches up
            _back = src.stat().st_size - st["off"] if src and src.exists() else 0
            if _back > 1_500_000:
                # 2026-11-15 oversee: cap + park. 2.4 MB behind, 57% of it under a junk topic (STATUS intro line);
                # catching up costs hours of free-model calls for stale notes. Skip to the newest 400 KB; the parked
                # part stays verbatim in SWARM-CONFIRMED.md (greppable).
                _new_off = src.stat().st_size - 400_000
                with open(W / "errors.log", "a") as f:
                    f.write(f"{time.strftime('%F %T')} digest: parked {_new_off - st['off']} bytes (backlog cap)\n")
                st["off"] = _new_off
                jsave(stf, st)
                _back = 400_000
            _gap = 300 if _back > 1_000_000 else 1200 if _back > 200_000 else 7200
            if src and src.exists() and time.time() - st["t"] > _gap and src.stat().st_size - st["off"] > 2000:
                # 2026-11-15 self-repair: 60 KB/20 min fell behind (4.1 MB file, 2.9 MB backlog); bigger chunk + repeat
                # lines dropped when behind. Offset advances by what was READ, not what was kept.
                _raw = src.read_text(errors="ignore")[st["off"]:][:int(st.get("chunk", 60000))]
                _seen, _ln = set(), []
                for _l in _raw.splitlines(True):
                    _k = _l.strip()
                    if _k and (_k in _seen or _k.startswith("- [The user wants no IPA")):
                        continue  # repeats + the old junk intro-sentence topic (swarm.project_topics fix 11-15)
                    _seen.add(_k); _ln.append(_l)
                new = "".join(_ln)  # 2026-11-15: always dedupe + drop junk-topic lines
                _read = len(_raw)
                dg = pd / "docs/research/DIGEST.md"
                old = dg.read_text(errors="ignore")[-30000:] if dg.exists() else ""
                prompt = ("Merge these NEW confirmed research findings into the EXISTING digest for an iOS emulation app "
                          "project. Output the full updated digest in markdown: one section per open problem, bullet "
                          "points, merge duplicates, keep every source URL, drop nothing that is unique, no invented "
                          f"facts.\n\nEXISTING DIGEST:\n{old}\n\nNEW FINDINGS:\n{new}")
                _ok = False
                # closed routes first; each attempt below waits (max 90 s) for a closed circuit window
                for m in sorted(DIGEST_MODELS, key=route_open):
                    try:
                        # 2026-11-15 self-repair: digest stalled 80 min (no log); hard 300 s wall clock per model + log
                        _res = []
                        def _go(m=m):
                            # share the provider's worker semaphore: the swarm workers saturate the proxy and the
                            # digest call got instant 502s for 90 min; 2 tries 30 s apart
                            _sm = _sem.setdefault(m.split("/")[0], threading.Semaphore(PER_PROVIDER.get(m.split("/")[0], 4)))
                            for _try in range(2):
                                try:
                                    _w = time.time()
                                    while route_open(m) and time.time() - _w < 90:
                                        time.sleep(3)
                                    with _sm:
                                        _res[:] = [chat(m, prompt, timeout=240, max_tokens=5000)]
                                    return
                                except Exception as _e:
                                    _res[:] = [_e]
                                    time.sleep(30)
                        _th = threading.Thread(target=_go, daemon=True)
                        _th.start(); _th.join(720)
                        if not _res:
                            raise TimeoutError("no answer in 720 s")
                        if isinstance(_res[0], Exception):
                            raise _res[0]
                        out = _res[0]
                        if len(out) > 500:
                            dg.write_text(f"<!-- free-model digest by {m}, {time.strftime('%F %T')} -->\n" + out)
                            jsave(stf, {"off": st["off"] + _read, "t": time.time(), "chunk": min(150000, int(st.get("chunk", 60000) * 1.5))})
                            _ok = True
                            break
                    except Exception as e:
                        with open(W / "errors.log", "a") as f:
                            f.write(f"{time.strftime('%F %T')} digest {m}: {type(e).__name__}: {e}\n")
                        continue
                if not _ok:
                    # 2026-11-15 self-repair: every model 502/timed out on a 150 KB prompt; halve the chunk (min 15 KB)
                    # and retry soon instead of waiting the full gap
                    jsave(stf, {"off": st["off"], "t": time.time() - _gap + 300,
                                "chunk": max(15000, int(st.get("chunk", 60000) / 2))})
        except Exception as e:
            with open(W / "errors.log", "a") as f:
                f.write(f"{time.strftime('%F %T')} digest_loop: {type(e).__name__}: {e}\n")
        for _ in range(30):
            if stop():
                return
            time.sleep(10)


def run(stop):
    """Keep one worker per usable model alive until stop() (or the project is no longer active)."""
    ths = {}
    stop2 = lambda: stop() or not swarm.project_dir()
    threading.Thread(target=digest_loop, args=(stop2,), daemon=True).start()
    while not stop2():
        for m in models():
            if m not in ths or not ths[m].is_alive():
                ths[m] = threading.Thread(target=work, args=(m, stop2), daemon=True, name=m)
                ths[m].start()
        jsave(W / "running.json", {"t": time.time(), "workers": sorted(k for k, v in ths.items() if v.is_alive())})
        for _ in range(60):
            if stop2():
                break
            time.sleep(10)


if __name__ == "__main__":
    if sys.argv[1:] == ["status"]:
        s = jload(W / "stats.json", {})
        q = jload(W / "queue.json", {"jobs": []})
        r = jload(W / "running.json", {})
        act = [m for m, v in s.items() if time.time() - v["t"] < 900]
        print(f"workers {len(r.get('workers', []))}, active last 15 min {len(act)}, queue {len(q['jobs'])}, "
              f"jobs {sum(v['jobs'] for v in s.values())}, quote-checked findings {sum(v['kept'] for v in s.values())}, "
              f"peer-confirmed {sum(v.get('verified', 0) for v in s.values())}")
    else:
        run(lambda: (Q / "PAUSE").exists())
