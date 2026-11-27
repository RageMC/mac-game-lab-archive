#!/usr/bin/env python3
"""Found must become tested (user, 2026-11-08: "the research was finding things but never actually testing them").
Hourly side job (local-worker): takes the next unprocessed findings from inbox/SCOUT.md, inbox/SPEEDUP-VERIFIED.md,
inbox/SWARM-SELF.md, inbox/POPULAR-TOOLS.md and lab/<active>/GAME-RESEARCH.md, has free models sort each one into
TEST (with the smallest concrete test) or SKIP (why), logs every verdict in inbox/FINDINGS-TRIAGE.md, and turns TEST
items into runner tasks in batches of 6 (one Claude task tests several, keeping usage down). Up to 4 tasks a day.
Backlog size -> lab/swarm-self/findings-backlog.json (supervisor + health check read it).

usage: findings-to-tasks.py [--dry] [--batch N]
"""
import hashlib, json, re, sys, time
from pathlib import Path

Q = Path.home() / "claude-queue"
sys.path.insert(0, str(Q / "tools"))
SRC = ["inbox/POPULAR-TOOLS.md", "inbox/SCOUT.md", "inbox/SPEEDUP-VERIFIED.md", "inbox/SWARM-SELF.md"]
STATE = Q / "lab/swarm-self/findings-triage.json"
LOG = Q / "inbox/FINDINGS-TRIAGE.md"
PER_TASK, MAX_TASKS_DAY = 12, 4  # 12 findings stacked into ONE combined test per task (user 2026-11-08)


CAP = 200


def _tk(x):
    x = re.sub(r"https?://\S+", "", x.lower())
    return {w for w in re.findall(r"[a-z0-9_]{3,}", x)} - {"the", "and", "for", "with", "use", "using", "this", "that", "from"}


def _ids(x):
    return set(re.findall(r"\b[A-Z][A-Z0-9_]{3,}=\S+", x)) | set(re.findall(r"github\.com/[\w.-]+/[\w.-]+", x))


def _dup_of(l, pend):
    t, i = _tk(l), _ids(l)
    for x in pend:
        t2, i2 = _tk(x["finding"]), _ids(x["finding"])
        if (i and i == i2) or (t and t2 and len(t & t2) / len(t | t2) > 0.5):
            return True
    return False


def _score(x):
    s, sc = x["finding"] + " " + x["test"], 0
    sc += 3 if re.search(r"\b[A-Z][A-Z0-9_]{3,}=\S+", s) else 0
    sc += 2 if "github.com" in s else 0
    # DD2 is done (user, 2026-11-13): no extra weight for its findings any more
    sc += 2 if re.search(r"mullion|dxmt|d3dmetal|metal|fps|gpu|shader|pipeline", s, re.I) else 0
    sc += 1 if re.search(r"patch|commit|pr ?#?\d+|release|v\d", s, re.I) else 0
    sc -= 2 if re.search(r"consider|might|could|explore|general|best practice|monitor|document|restart mac|free up", s, re.I) else 0
    return sc


def items():
    srcs = list(SRC)
    try:
        import swarm
        fg = swarm.focus_game()
        if fg:
            srcs.insert(0, f"lab/{fg[0]}/GAME-RESEARCH.md")
    except Exception:
        pass
    for s in srcs:
        p = Q / s
        if not p.exists():
            continue
        for line in p.read_text(errors="ignore").splitlines():
            l = line.strip()
            if l.startswith(("- ", "* ", "| ")) and len(l) > 60 and "http" in l and not re.search(r"APPLIED|REJECTED", l):
                yield s, l[:700]


NON_ENV = re.compile(r"(?i)\b(install|patch|compile|build|replace|brew|pip|download|git clone|registry|dll|update)\b")


def _rts():
    import importlib.util
    spec = importlib.util.spec_from_file_location("research_to_sweep", Q / "tools/research-to-sweep.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def env_only_variant(finding, test, st):
    """env dict if the finding's whole test is setting runner env vars for the focus game (grounded, known keys), else {}."""
    if NON_ENV.search(test) or not re.search(r"[A-Z][A-Z0-9_]{2,}=", finding):
        return {}
    try:
        import swarm
        if not swarm.focus_game():
            return {}
        return _rts().env_from_line(finding + " " + test, finding, st.setdefault("key_in_runner", {}))
    except Exception:
        return {}


def queue_pending_sweeps(st):
    """Turn collected env-var findings into ONE matrix (base, stack-all, half A, half B) for the focus game: when 2+ are waiting,
    or the oldest has waited 6 h. Variants already in the game's APPROACHES.md are dropped."""
    pend = st.get("pending_sweep", [])
    if not pend or (len(pend) < 2 and time.time() - pend[0].get("t", 0) < 6 * 3600):
        return
    import swarm
    fg = swarm.focus_game()
    if not fg:
        return
    d = Q / "lab" / fg[0]
    ap = (d / "APPROACHES.md").read_text(errors="ignore") if (d / "APPROACHES.md").exists() else ""
    vs, seen = [], set()
    for x in pend:
        sig = " ".join(f"{k}={v}" for k, v in sorted(x["env"].items()))
        if sig in seen or all(f"{k}={v}" in ap for k, v in x["env"].items()):
            continue
        seen.add(sig)
        vs.append({"name": re.sub(r"[^a-z0-9]+", "-", sig.lower())[:40], "env": x["env"]})
    st["pending_sweep"] = []
    if vs:
        f, _ = _rts().queue_sweep(d, vs[:12], "auto from findings-to-tasks.py (env-var-only findings)")
        print("sweep queued:", f)


def main(dry=False, batch=20):
    import llm
    st = json.loads(STATE.read_text()) if STATE.exists() else {"done": [], "pending_test": [], "tasks": {}}
    done = set(st["done"])
    todo = [(s, l) for s, l in items() if hashlib.sha1(l.encode()).hexdigest()[:16] not in done]
    (Q / "lab/swarm-self/findings-backlog.json").write_text(json.dumps(
        {"t": time.time(), "untriaged": len(todo), "awaiting_task": len(st["pending_test"])}))
    chunk = todo[:batch]
    if chunk:
        prompt = ("A Mac lab runs Windows games via Wine/CrossOver/NotProton (D3DMetal, DXMT, Mullion), driven by a "
                  "Claude Code runner with tight usage limits, free keyless cloud LLMs and a local Ollama model. For each "
                  "numbered finding answer one line: '<n> TEST: <smallest concrete test, max 25 words>' if trying it "
                  "could make games faster/better or the system faster/cheaper, else '<n> SKIP: <reason>'. SKIP anything "
                  "needing an account, payment, API key, piracy, DRM/anti-cheat bypass, or about unrelated hardware "
                  "(Tenstorrent, NVIDIA CUDA, Linux-only kernels). TEST only if it names something specific to try (a setting/env var, patch, commit/PR, version, repo or tool) with a measurable result; generic advice (restart, free disk space, \"consider\", \"monitor\", \"document\") is SKIP. Concrete but unsure -> TEST. FACTS (do not contradict): "
                  "this is an M1 Max with 64 GB, macOS 27; Mullion, DXMT, D3DMetal, MoltenVK, FEX and Rosetta all run "
                  "here; Dragon's Dogma 2 runs via Mullion at ~27 fps (target 47-49).\n\n"
                  + "\n".join(f"{i+1}. {l}" for i, (_, l) in enumerate(chunk)))
        out = llm.ask(prompt, route="spread")
        out = out[0] if isinstance(out, (tuple, list)) else out
        verdict = {}
        for m in re.finditer(r"^\s*(\d+)[.)]?\s*(TEST|SKIP)\s*:\s*(.+)$", out or "", re.M):
            verdict[int(m.group(1))] = (m.group(2), m.group(3).strip()[:200])
        with open(LOG if not dry else "/dev/null", "a") as f:
            for i, (s, l) in enumerate(chunk):
                v = verdict.get(i + 1)
                if not v:
                    continue  # unanswered: stays in the backlog for the next run
                done.add(hashlib.sha1(l.encode()).hexdigest()[:16])
                f.write(f"- {time.strftime('%Y-%m-%d %H:%M')} {v[0]}: {v[1]} | {s} | {l[:300]}\n")
                if v[0] == "TEST":
                    env = env_only_variant(l, v[1], st)
                    if env:  # env-var-only game finding: straight into a sweep matrix, no Claude task (lanes, 2026-11-09)
                        st.setdefault("pending_sweep", []).append({"src": s, "finding": l[:300], "env": env, "t": time.time()})
                    elif not _dup_of(l, st["pending_test"]):  # 2026-11-09: repeats never queue twice
                        st["pending_test"].append({"src": s, "finding": l, "test": v[1]})
    if not dry:
        queue_pending_sweeps(st)
    # self-cleaning backlog (user 2026-11-09: "the system should already do that"): every run drops repeats and keeps
    # only the CAP most concrete, game-relevant items; the rest are parked in inbox/FINDINGS-ARCHIVE.md, not deleted
    uniq = []
    for x in st["pending_test"]:
        if not _dup_of(x["finding"], uniq):
            uniq.append(x)
    uniq.sort(key=_score, reverse=True)
    if len(uniq) > CAP and not dry:
        with open(Q / "inbox/FINDINGS-ARCHIVE.md", "a") as a:
            for x in uniq[CAP:]:
                a.write(f"- [{x['src']}] {x['finding'][:400]} | test: {x['test']}\n")
    st["pending_test"] = uniq[:CAP]
    day = time.strftime("%Y%m%d")
    made = st["tasks"].get(day, 0)
    _gre = r"wine|game|metal|dxmt|mullion|crossover|d3d|fps|proton|moltenvk"
    # 2026-11-15 oversee: lab/PAUSE made 4 game test tasks a day that only piled up in tasks-held/ (or ran on opus
    # against a finished game). While paused, game items wait here; only system items become tasks.
    paused = (Q / "lab/PAUSE").exists()
    while not dry and made < MAX_TASKS_DAY:
        pool = [x for x in st["pending_test"] if not (paused and re.search(_gre, x["finding"].lower()))]
        if len(pool) < PER_TASK:
            break
        b = pool[:PER_TASK]
        st["pending_test"] = [x for x in st["pending_test"] if not any(x is y for y in b)]
        made += 1
        game = any(re.search(_gre, x["finding"].lower()) for x in b)
        name = f"{time.strftime('%Y%m%d-%H%M')}-{'lab-' if game else ''}test-findings-{made}.md"
        (Q / "tasks" / name).write_text(
            "cwd: ~/claude-queue\nTest these research findings for real, COMBINED (user 2026-11-08: not one at a time; stack "
            "multiple fixes and upgrades into one test). Method: (1) drop items that conflict with each other or are "
            "unsafe; (2) apply ALL remaining items together and run ONE test (games: one game-lab.py run or one sweep "
            "variant, same scene/settings as the baseline, local AI off; system items: one metrics/selftest comparison); "
            "(3) better and nothing broke -> keep the whole stack, mark every item 'APPLIED (stack <date>): <evidence>'; "
            "(4) worse, crash or breakage -> split the stack in half and retest each half (bisect) until the culprit(s) "
            "are found; mark culprits 'REJECTED: <evidence>' and keep the rest; (5) optional later: drop items that made "
            "no difference. Env-var-only game items go into one sweep matrix: base, all-stacked, half A, half B "
            "(lab/<id>/sweeps/*.json + .queue). Mark source lines in their inbox files, one REPORT.md line for the stack. "
            "Free models for bulk reading. No accounts/keys/piracy/DRM bypass; never touch the user's own games or saves.\n\n" + "\n".join(f"{i+1}. [{x['src']}] {x['finding']}\n   suggested test: {x['test']}"
                                                 for i, x in enumerate(b)) + "\n")
        print("task:", name)
    st["tasks"] = {day: made}
    st["done"] = sorted(done)[-20000:]
    if not dry:
        STATE.write_text(json.dumps(st))
    print(f"triaged {len(chunk)}, untriaged left {max(0, len(todo) - len(chunk))}, awaiting task {len(st['pending_test'])}")


def rotate_log(limit=400_000, keep=250_000):
    """2026-11-10 oversee: the verdict log reached 817 KB and only grows. Oldest lines -> FINDINGS-TRIAGE-ARCHIVE.md."""
    try:
        txt = LOG.read_text(errors="ignore")
        if len(txt) <= limit:
            return 0
        cut = txt.find("\n", len(txt) - keep)
        with open(LOG.with_name("FINDINGS-TRIAGE-ARCHIVE.md"), "a") as f:
            f.write(txt[:cut + 1])
        LOG.write_text(txt[cut + 1:])
        return cut + 1
    except Exception:
        return 0


if __name__ == "__main__":
    rotate_log()
    b = int(sys.argv[sys.argv.index("--batch") + 1]) if "--batch" in sys.argv else 20
    main("--dry" in sys.argv, b)
