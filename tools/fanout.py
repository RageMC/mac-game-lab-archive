#!/usr/bin/env python3
"""Run one prompt on EVERY free model at once: all keyless cloud models behind the freellmpool proxy
(local.claude-freellm, 127.0.0.1:8765) plus the local Ollama model (skipped only while a lab game runs; it would take the
game's GPU). Each answer is written to <out>/<model>.md as soon as it arrives, and appended to <out>/ALL.md.

  fanout.py ask "prompt" [--out DIR] [--timeout 240]          # all models answer the same prompt
  fanout.py map "instruction" FILE... [--out DIR]             # split work: each file goes to a different model, in parallel
Prompts leave the Mac with the home path masked."""
import argparse, concurrent.futures as cf, hashlib, json, os, pathlib, re, subprocess, sys, threading, time, urllib.request

HOME = str(pathlib.Path.home())
PROXY = "http://127.0.0.1:8765/v1"
OVH = "https://oai.endpoints.kepler.ai.cloud.ovh.net/v1"
SLOW = {"ovh/Qwen3.5-397B-A17B"}  # hides ~6k tokens of reasoning before answering; needs a big budget


def wine_running():
    return subprocess.run(["pgrep", "-f", r"^[^ ]*wineserver(-x86|-arm64)?( |$)|^[^ ]*notproton/runners/[^ ]*wineserver"],
                          capture_output=True).returncode == 0


DEAD = pathlib.Path(HOME, ".config/freellm/dead.json")  # model -> time it returned 404/401 (gone upstream); retried after 24 h


def dead():
    try:
        return {m: t for m, t in json.loads(DEAD.read_text()).items() if time.time() - t < 86400}
    except Exception:
        return {}


def mark_dead(model, err):
    # 2026-11-21 oversee: 410 Gone (model retired) and 402 Payment Required (credits used up) were retried forever
    if any(c in err for c in ("404", "401", "410", "402", "does not exist", "not_found", "Gone", "Payment Required")):
        d = dead(); d[model] = time.time(); DEAD.write_text(json.dumps(d))


WEAK = ("lfm-2.5-2.6b", "Mistral-Nemo", "Mistral-7B", "Qwen3.5-9B", "codestral", "llm7/fast", "gpt-oss-20b", "openai-fast",
        "pollinations/gpt-oss", "pollinations/openai")
CACHE = pathlib.Path(HOME, ".config/freellm/cache")  # map results by sha256(prompt+chunk), reused for 7 days
LAT = pathlib.Path(HOME, ".config/freellm/latency.json")  # model -> last 10 successful reply times (s)


def lat_record(model, secs):
    try:
        d = json.loads(LAT.read_text())
    except Exception:
        d = {}
    d[model] = (d.get(model, []) + [secs])[-10:]
    tmp = LAT.with_suffix(".tmp"); tmp.write_text(json.dumps(d)); tmp.replace(LAT)


def lat_median(model):
    try:
        v = sorted(json.loads(LAT.read_text()).get(model, []))
    except Exception:
        v = []
    return v[len(v) // 2] if v else 30.0  # unknown models rank mid-pack, so they still get tried


EXTRA = pathlib.Path(HOME, ".config/freellm/extra-providers.json")  # keyless endpoints the swarm found and
# tools/provider-check.py verified (user, 2026-11-05: keep adding free no-key models): {"x/<name>/<model>": {"url": ...}}


def extra():
    try:
        return {k: v for k, v in json.loads(EXTRA.read_text()).items() if v.get("enabled")}
    except Exception:
        return {}


RH = pathlib.Path(HOME, ".config/freellmpool/route_health.json")


def circuit_open():
    """2026-11-21 oversee: the pool keeps per-provider ("groq/*") and per-model circuits. Asking a model whose circuit
    is open only returns an instant 502 (64 of 126 assist asks on 11-21), so skip those up front."""
    try:
        r, now = json.loads(RH.read_text())["routes"], time.time()
    except Exception:
        return lambda m: False
    shut = {k for k, v in r.items() if v.get("state") == "open" and v.get("open_until", 0) > now}
    return lambda m: m in shut or (m.split("/")[0] + "/*") in shut


ASK_PER_PROVIDER = int(os.environ.get("FANOUT_ASK_PER_PROVIDER", "3"))


def models():
    ids = [m["id"] for m in json.load(urllib.request.urlopen(PROXY + "/models", timeout=10))["data"] if "/" in m["id"]]
    ids += [k for k in extra() if k not in ids]
    gone = dead()
    live = ([] if wine_running() or os.path.exists(os.path.expanduser("~/claude-queue/PAUSE-LOCAL")) else ["local/agent-fast"]) + [i for i in ids if i not in gone]
    shut = circuit_open()
    live = [m for m in live if not shut(m)] or live
    # fastest measured first, but tiny models (<10B, quality noticeably worse) only after the strong ones
    return sorted(live, key=lambda m: (any(w in m for w in WEAK), lat_median(m)))


BRIEF_FILE = os.path.expanduser("~/claude-queue/USER-BRIEF.md")


def brief(prompt):
    """The user's priorities and rules, put in front of every free/local model prompt (user, 2026-11-05)."""
    try:
        if os.environ.get("NO_USER_BRIEF") or not os.path.exists(BRIEF_FILE):
            return prompt
        return open(BRIEF_FILE).read().strip() + "\n\n---\n\n" + prompt
    except Exception:
        return prompt


def call(model, prompt, n=1500, timeout=240):
    prompt = brief(prompt)
    prompt = prompt.replace(HOME, "~") if not model.startswith("local/") else prompt
    if model.startswith("local/"):
        if os.path.exists(os.path.expanduser("~/claude-queue/PAUSE-LOCAL")):
            raise RuntimeError("local model paused by the user (PAUSE-LOCAL)")
        body = json.dumps({"model": model.split("/", 1)[1], "prompt": prompt, "stream": False, "think": False,
                           "options": {"num_predict": n, "temperature": 0.2}}).encode()
        r = json.load(urllib.request.urlopen(urllib.request.Request("http://localhost:11434/api/generate", body), timeout=timeout))
        return r["response"].strip(), r.get("prompt_eval_count", 0) + r.get("eval_count", 0)
    # OVH is keyless too; called directly because its reasoning models outlast the proxy's upstream timeout (502)
    url, mid = (OVH, model.split("/", 1)[1]) if model.startswith("ovh/") else (PROXY, model)
    xh = {}
    if model.startswith("x/"):
        e = extra().get(model) or {}
        url, mid = e.get("url", PROXY), e.get("model", model)
        xh = e.get("headers") or {}
    big = model in SLOW or "Qwen3" in model
    body = json.dumps({"model": mid, "max_tokens": max(n, 6000) if big else n, "temperature": 0.2,
                       "messages": [{"role": "user", "content": prompt}]}).encode()
    r = json.load(urllib.request.urlopen(urllib.request.Request(url + "/chat/completions", body,
                                         {"Content-Type": "application/json", **(xh if model.startswith("x/") else {})}),
                                         timeout=timeout))
    if not r.get("choices"):
        raise RuntimeError(str(r.get("error", r))[:200])
    out = re.sub(r"(?s)^<think>.*?</think>\s*", "", (r["choices"][0]["message"].get("content") or "").strip())
    if len(out) < 20:
        raise RuntimeError(f"empty/short reply: {out!r}")
    return out, (r.get("usage") or {}).get("total_tokens", 0)


# Free-tier limits per service (measured/documented 2026-11-03): OVH anonymous = 2 requests/min per model per IP,
# Pollinations = 1 reply / 45 s per IP, LLM7 rejects concurrent requests from one client, Kilo ~200/h per IP.
# key -> (max concurrent, min seconds between starts); "ovh" and "kilo" are limited per model, others per service.
LIMITS = {"ovh": (1, 31), "kilo": (2, 4), "llm7": (1, 2), "pollinations": (1, 46), "local": (3, 0)}
_lk = threading.Lock()
_active, _next, _cool = {}, {}, {}


def _key(model):
    prov = model.split("/", 1)[0]
    return model if prov in ("ovh", "kilo") else prov


def acquire(model):
    k, prov = _key(model), model.split("/", 1)[0]
    conc, gap = LIMITS.get(prov, (2, 2))
    now = time.time()
    with _lk:
        if now < _cool.get(k, 0) or now < _next.get(k, 0) or _active.get(k, 0) >= conc:
            return False
        _active[k] = _active.get(k, 0) + 1
        _next[k] = now + gap
        return True


def release(model):
    with _lk:
        _active[_key(model)] -= 1


def cool_down(model, err):
    rate = any(x in err for x in ("429", "Too Many", "FREE_LIMIT", "concurrent", "Rate limit", "402"))
    with _lk:
        _cool[_key(model)] = time.time() + (65 if rate else 20)


# Deterministic grounding check (idea from MaXiMo000/sourced and ashyh123/grounding-verifier, 2026-11-03 research):
# map answers must quote the source; code, not a model, checks every quote and number against the source text, and
# BEST.md keeps only claim lines whose quotes are really there. Free models invented ~1 item per 3 chunks before this.
GROUND = ("\n\nRULES: back every fact with a short EXACT quote copied from the text, in double quotes, e.g. "
          "- fix X (\"exact words from the text\"). Lines without a verbatim quote are discarded automatically. "
          "If nothing applies reply exactly NONE.")
_QUOTE = re.compile(r'["\u201c\u201d`]([^"\u201c\u201d`]{6,400})["\u201c\u201d`]')


def _norm(t):
    return re.sub(r"\s+", " ", re.sub(r"[*_#>|]", " ", t.lower().replace("\u2019", "'").replace("\u2018", "'"))).strip()


def _found(q, src):
    q = _norm(q).strip(" .,;:")
    if len(q) < 6:
        return False
    if q in src:
        return True
    w = q.split()
    if len(w) < 6:
        return False
    sh = [" ".join(w[i:i + 4]) for i in range(len(w) - 3)]
    return sum(x in src for x in sh) / len(sh) >= 0.75  # tolerate small edits in long quotes


def ground(text, source):
    """Returns (kept_text, verified_claims, dropped_claims). A claim line survives only if all its quotes are found in
    the source and every number in it appears in the source too."""
    src = _norm(source)
    nums = set(re.findall(r"\d+(?:\.\d+)?", source))
    keep, ok, bad = [], 0, 0
    for line in text.splitlines():
        st = line.strip()
        if st.upper().rstrip(".") == "NONE":
            continue
        if not st or st.startswith("#") or (st.endswith(":") and len(st) < 80) or set(st) <= set("-*_ ") \
                or (not _QUOTE.search(st) and re.fullmatch(r"[-\d.)\s]*\*\*[^*]{3,120}\*\*:?", st)):
            keep.append(line); continue  # headings / bold titles are structure, not claims
        qs = _QUOTE.findall(st)
        if not qs:
            bad += 1; continue
        if not all(_found(q, src) for q in qs):
            bad += 1; continue
        outside = _QUOTE.sub("", st)
        if any(n not in nums for n in re.findall(r"\b\d+(?:\.\d+)?\b", outside) if len(n) > 1):
            bad += 1; continue
        ok += 1; keep.append(line)
    # drop structure lines left with no surviving claim under them
    out = []
    for i, line in enumerate(keep):
        nxt = next((l for l in keep[i + 1:] if l.strip()), None)
        is_claim = bool(_QUOTE.search(line))
        if is_claim or (nxt is not None and _QUOTE.search(nxt)):
            out.append(line)
    return "\n".join(out).strip(), ok, bad


def run(jobs, out, timeout, hedge=False, sources=None):
    """jobs: list of (model, label, prompt). Returns list of result dicts; writes files as answers arrive."""
    out.mkdir(parents=True, exist_ok=True)
    allf = out / "ALL.md"
    t0, res = time.time(), []

    def one(job):
        """Walks the model chain, respecting each service's free limits; a 'too many requests' cools that model or
        service down instead of failing the piece; keeps cycling until the deadline or until the piece is solved."""
        model, label, prompt = job[:3]
        chain = job[3] if len(job) > 3 else [model]
        s = time.time()
        key = CACHE / (hashlib.sha256(prompt.encode()).hexdigest()[:32] + ".json") if hedge else None
        if key and key.exists() and time.time() - key.stat().st_mtime < 7 * 86400:
            r = json.loads(key.read_text()); r["secs"] = 0.0; r["cached"] = True
            solved.add(label)
            (out / (re.sub(r"[^\w.-]+", "_", f"{label}__cache") + ".json")).write_text(json.dumps(r))
            return r
        deadline = s + max(3 * timeout, 600)
        r = {"model": model, "label": label, "ok": False, "secs": 0, "error": "no model available before deadline"}
        while time.time() < deadline and not r["ok"]:
            if hedge and label in solved:
                r = {"model": model, "label": label, "ok": False, "secs": round(time.time() - s, 1), "error": "solved by the other racer"}
                break
            tried = False
            gone = dead()
            if all(m in gone for m in chain):
                break
            for model in chain:
                if hedge and label in solved:
                    break
                if model in gone:
                    continue
                if not acquire(model):
                    continue
                tried = True
                try:
                    text, tok = call(model, prompt, timeout=timeout)
                    r = {"model": model, "label": label, "ok": True, "secs": round(time.time() - s, 1), "tokens": tok, "text": text}
                    lat_record(model, round(time.time() - s, 1))
                    break
                except Exception as e:
                    err = str(e)
                    mark_dead(model, err)
                    cool_down(model, err)
                    r = {"model": model, "label": label, "ok": False, "secs": round(time.time() - s, 1), "error": err[:200]}
                finally:
                    release(model)
            # 2026-11-21 oversee: a one-model chain (ask mode) retried a 410/402/502 model every 2 s for 10 min (~300
            # calls); only rate limits are worth waiting out on the same model.
            if not r["ok"] and len(chain) == 1 and tried and "429" not in r["error"] and "Too Many" not in r["error"]:
                break
            if not r["ok"]:
                time.sleep(2 if tried else 4)
        if r["ok"] and sources and label in sources:
            r["grounded"], r["g_ok"], r["g_bad"] = ground(r["text"], sources[label])
        if key and r["ok"] and r.get("g_ok", 1) > 0 and r["text"].strip().upper().rstrip(".") != "NONE":
            key.parent.mkdir(parents=True, exist_ok=True); key.write_text(json.dumps(r))
        if r["ok"] and not r["text"].strip().upper().rstrip(".") == "NONE":
            # a poorly grounded answer does not end the race: the other racer may quote the source properly
            if not sources or r.get("g_ok", 0) >= max(1, r.get("g_bad", 0)) or r.get("g_ok", 0) + r.get("g_bad", 0) == 0:
                solved.add(label)
        safe = re.sub(r"[^\w.-]+", "_", f"{label}__{r['model']}")
        (out / f"{safe}.json").write_text(json.dumps(r))
        if r["ok"]:
            with open(allf, "a") as f:
                f.write(f"\n\n## {label} — {r['model']} ({r['secs']}s)\n{r['text']}\n")
        return r

    ex = cf.ThreadPoolExecutor(max(1, len(jobs)))
    need = {j[1] for j in jobs} if hedge else None
    nones = {}
    solved = set()
    for f in cf.as_completed([ex.submit(one, j) for j in jobs]):
        r = f.result(); res.append(r)
        # a bare NONE only counts once both racers for that piece said so (a quick NONE from a small model hid real
        # findings in the 2026-11-03 research run)
        empty = r["ok"] and r["text"].strip().upper().rstrip(".") in ("NONE", "")
        if empty:
            nones[r["label"]] = nones.get(r["label"], 0) + 1
        if hedge and r["ok"] and (r["label"] in solved or nones.get(r["label"], 0) >= 2
                                  or sum(1 for x in res if x["label"] == r["label"]) >= 2):
            need.discard(r["label"])
            if not need:  # every piece has a good answer: don't wait for the slower hedges
                break
    ex.shutdown(wait=False, cancel_futures=True)
    (out / "DONE").write_text(json.dumps({"secs": round(time.time() - t0, 1), "ok": sum(r["ok"] for r in res),
                                          "total": len(res)}))
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["ask", "map"])
    ap.add_argument("prompt")
    ap.add_argument("files", nargs="*")
    ap.add_argument("--out", default=None)
    ap.add_argument("--timeout", type=int, default=240)
    ap.add_argument("--loose", action="store_true", help="map: skip the quote requirement and grounding check")
    a = ap.parse_args()
    out = pathlib.Path(a.out or f"{HOME}/.config/freellm/fanout/{time.strftime('%Y%m%d-%H%M%S')}")
    ms = models()
    if a.mode == "ask":
        # 2026-11-21 oversee: asking all ~126 models per message sent 16 Cohere + 13 OpenRouter + 21 Cloudflare asks
        # each time and burned their small keyed quotas (OpenRouter 50/day, Cohere trial monthly) within a few
        # messages, leaving those circuits open for real work. A panel needs the fastest few per provider, not all.
        per = {}
        for m in ms:
            per.setdefault(m.split("/")[0], []).append(m)
        ms = [m for m in ms if per[m.split("/")[0]].index(m) < ASK_PER_PROVIDER]
        jobs = [(m, "all", a.prompt) for m in ms]
    else:
        # every file starts on a different model and falls through the other live models until one answers
        # hedged: each piece goes to TWO different models at once (fastest measured first, spread so no model gets
        # everything); the first good answer wins; each racer falls through further live models if it fails.
        # The slow strong models (Qwen3.5-397B, gpt-oss-120b) sit at the end of the chains, so they are used when needed
        # but never hold up a run. Local Ollama takes part unless a game runs.
        jobs, sources = [], {}
        fast = [m for m in ms if lat_median(m) <= 30] or ms
        for i, f in enumerate(a.files):
            body = pathlib.Path(f).read_text(errors="replace")[:24000]
            sources[pathlib.Path(f).name] = body
            for k in (0, 1):
                o = (2 * i + k) % len(fast)
                chain = fast[o:] + fast[:o] + [m for m in ms if m not in fast]
                jobs.append((chain[0], pathlib.Path(f).name, f"{a.prompt}{'' if a.loose else GROUND}\n\n--- {pathlib.Path(f).name} ---\n{body}", chain))
    res = run(jobs, out, a.timeout, hedge=a.mode == "map", sources=None if a.mode == "ask" or a.loose else sources)
    ok = [r for r in res if r["ok"]]
    if a.mode == "map":  # one answer per piece (the first good one): read BEST.md, not ALL.md (which has the hedges too)
        best = {}
        for r in sorted(ok, key=lambda r: (r["text"].strip().upper().rstrip(".") == "NONE", -r.get("g_ok", 0), r.get("g_bad", 0), r["secs"])):
            best.setdefault(r["label"], r)
        tot_ok = sum(r.get("g_ok", 0) for r in best.values()); tot_bad = sum(r.get("g_bad", 0) for r in best.values())
        head = "" if a.loose else (f"<!-- grounding: kept {tot_ok} claims whose quotes and numbers were found verbatim in the "
                                   f"source; dropped {tot_bad} (unquoted, misquoted or with numbers not in the source). "
                                   f"Raw answers: ALL.md -->\n\n")
        parts = []
        for k, r in best.items():
            g = "" if a.loose else ", %d kept / %d dropped" % (r.get("g_ok", 0), r.get("g_bad", 0))
            body = r["text"] if a.loose else r.get("grounded", r["text"])
            parts.append("## %s (%s, %ss%s)\n%s\n\n" % (k, r["model"], r["secs"], g, body))
        (out / "BEST.md").write_text(head + "".join(parts))  # plain formatting: hooks run this under /usr/bin/python3 3.9
    print(json.dumps({"out": str(out), "jobs": len(res), "ok": len(ok), "free_tokens": sum(r["tokens"] for r in ok),
                      "slowest_ok": max([r["secs"] for r in ok], default=0)}))


if __name__ == "__main__":
    main()
    sys.stdout.flush()
    os._exit(0)  # hedges still in flight must not keep the caller waiting
