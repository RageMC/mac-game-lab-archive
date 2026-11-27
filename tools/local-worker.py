#!/usr/bin/env python3
"""Always-on free worker (local model via Ollama; no Claude usage). Runs whenever the GPU is free, i.e. at all times
except while a lab game runs (so fps measurements stay clean) or lab/PAUSE exists. Picks the most useful job each loop:
1. a stale LOCAL-DIGEST.md (active game first, then queued/retry/blocked games), via tools/local-digest.py;
2. one-line summaries of knowledge notes not yet in knowledge/LOCAL-INDEX.md (so Claude finds things without reading);
Writes a heartbeat to lab/.local-worker.json; the runner's health check flags it if it stops while idle."""
import json, os, re, signal, subprocess, sys, time, urllib.request
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import llm  # free cloud pool first, local Ollama fallback

Q = Path.home() / "claude-queue"
HB = Q / "lab/.local-worker.json"
ORDER = ("retry", "testing", "downloading", "launches", "blocked-user", "parked", "blocked")


def beat(job):
    HB.write_text(json.dumps({"t": time.time(), "job": job}))


def wine_running():
    # executable paths only (ps comm): pgrep -f also matched processes whose prompt text mentions "wineserver"
    comms = subprocess.run(["ps", "-axo", "comm="], capture_output=True, text=True).stdout.splitlines()
    return any(re.search(r"(^|/)wineserver(-x86|-arm64)?$|notproton/runners/[^ ]*wineserver", c.strip()) for c in comms)


def ollama(prompt, n=300):
    return llm.ask(prompt, n, route="spread")[0]


def stale_game():
    try:
        lab = json.loads((Q / "lab/state.json").read_text())
    except Exception:
        return None
    act = lab.get("active")
    ids = ([act] if act else []) + [k for s in ORDER for k, g in lab["games"].items()
                                     if k != act and str(g.get("status", "")).startswith(s)]
    for k in ids:
        d = Q / "lab" / k
        files = [f for f in d.glob("*") if f.suffix in (".json", ".log", ".md") and f.name != "LOCAL-DIGEST.md"] if d.is_dir() else []
        if not files:
            continue
        dg = d / "LOCAL-DIGEST.md"
        newest = max(f.stat().st_mtime for f in files)
        if not dg.exists() or dg.stat().st_mtime < newest or time.time() - dg.stat().st_mtime > 12 * 3600:
            return k
    return None


def index_one_note():
    idx = Q / "knowledge/LOCAL-INDEX.md"
    done = idx.read_text(errors="ignore") if idx.exists() else "# One-line index of knowledge/ (local model; unverified)\n"
    for f in sorted((Q / "knowledge").glob("*.md"), key=lambda p: -p.stat().st_mtime):
        if f.name in ("INDEX.md", "LOCAL-INDEX.md") or f"({f.name})" in done:
            continue
        line = ollama("Summarize this note in ONE line (max 30 words): which games/tools it covers and its key finding. "
                      "No preamble.\n\n" + f.read_text(errors="ignore")[:6000], 80).splitlines()[0][:300]
        idx.write_text(done.rstrip() + f"\n- ({f.name}) {line}\n")
        return f.name
    return None


VL_MODEL = "qwen3-vl:8b"
CAPTION_PROMPT = ("This is a screenshot of a PC game window (1920x1080). In at most 4 short lines: 1) what screen it is "
                  "(loading, start-up dialog, main menu, lobby, picker, in a match, black/empty, error); 2) every visible "
                  "button or menu item, exact text; 3) any error or warning text, exact. No guesses beyond what is visible. Think briefly.")


def caption_one_shot(lab=None, max_age=86400):
    """Captions one uncaptioned lab screenshot of the active game with the local vision model into lab/<appid>/SHOTS.md,
    so lab runs read text instead of spending Claude tokens on images (2026-11-03: worker idle while 40+ shots/run waited).
    Only with no game running (the game needs the memory). Returns the shot name or None."""
    if (Q / "PAUSE-LOCAL").exists():
        return None  # user paused the local model
    lab = lab or (Q / "lab")
    try:
        appid = json.loads((lab / "state.json").read_text()).get("active")
    except Exception:
        return None
    if not appid or wine_running():
        return None
    d = lab / str(appid)
    out = d / "SHOTS.md"
    done = out.read_text() if out.exists() else ""
    shots = sorted((f for f in d.glob("shot-*.png") if time.time() - f.stat().st_mtime < max_age and f.name not in done),
                   key=lambda f: f.stat().st_mtime, reverse=True)
    if not shots:
        return None
    f = shots[0]
    small = Path(f"/tmp/lw-cap-{os.getpid()}.jpg")
    subprocess.run(["sips", "-Z", "1280", "-s", "format", "jpeg", str(f), "--out", str(small)], capture_output=True, timeout=60)
    import base64
    body = json.dumps({"model": VL_MODEL, "prompt": CAPTION_PROMPT, "stream": False,
                       "images": [base64.b64encode(small.read_bytes()).decode()], "options": {"num_predict": 1500},
                       "keep_alive": "2m"}).encode()
    req = urllib.request.Request("http://127.0.0.1:11434/api/generate", body, {"Content-Type": "application/json"})
    text = json.loads(urllib.request.urlopen(req, timeout=300).read()).get("response", "").strip()
    small.unlink(missing_ok=True)
    text = re.sub(r"\s*\n\s*", " | ", text)[:600] or "(no caption)"
    if not out.exists():
        out.write_text("# Screenshot captions (local qwen3-vl, unverified; open the png for coordinates)\n")
    with out.open("a") as fh:
        fh.write(f"- {f.name}: {text}\n")
    return f.name


def refresh_free_models():
    """Once a day: upgrade freellmpool (its catalog of free models changes often; stale entries were the 404s seen
    2026-11-03) and restart the proxy if the version changed."""
    stamp = Q / "lab/.freellm-upgrade"
    if stamp.exists() and time.time() - stamp.stat().st_mtime < 86400:
        return
    stamp.touch()
    ver = lambda: subprocess.run([str(Path.home() / ".local/bin/freellmpool"), "--version"], capture_output=True, text=True).stdout.strip()
    before = ver()
    subprocess.run(["/opt/homebrew/bin/uv", "tool", "upgrade", "freellmpool"], capture_output=True, timeout=300)
    if ver() != before:
        subprocess.run(["launchctl", "kickstart", "-k", f"gui/{os.getuid()}/local.claude-freellm"], capture_output=True)
        beat(f"freellmpool {before} -> {ver()}, proxy restarted")


def maybe_publish():
    """Daily public snapshot to GitHub (user, 2026-11-05), only when the leak scan is clean. True if it ran."""
    pub = Q / "lab/.publish.json"
    try:
        last = json.loads(pub.read_text()).get("t", 0)
    except Exception:
        last = 0
    if time.time() - last <= 86400 or not (Path.home() / "game-lab-public/.git").exists():
        return False
    beat("publish: export + leak scan + push")
    r = subprocess.run([sys.executable, str(Q / "tools/export-public.py"), "--push"],
                       capture_output=True, text=True, timeout=1200)
    pub.write_text(json.dumps({"t": time.time(), "rc": r.returncode, "out": (r.stdout + r.stderr).strip()[-600:]}))
    return True


def side_jobs():
    """Zero-Claude side jobs, started in the background so the hunt never waits (user, 2026-11-07): fact-check new
    findings (verify-findings.py) and refresh the metrics scoreboard (metrics.py) hourly."""
    for name, every, args in (("verify-findings.py", 900, []), ("metrics.py", 3600, []), ("model-score.py", 1800, []),
                              ("wiki.py", 900, ["ingest"]), ("wiki.py", 86400, ["lint", "--llm"]),
                              ("notproton-overlay.py", 1800, ["--apply"]), ("cursorfix.py", 600, ["--apply"]),
                              ("research-to-sweep.py", 1800, []), ("game-lab.py", 21600, ["free-pool"]),
                              ("findings-to-tasks.py", 1800, ["--batch", "40"]),
                              ("sweep-close.py", 900, []), ("watch-run.py", 21600, []),
                              ("semclean.py", 1800, ["auto"]), ("swarm.py", 3600, ["agent-models"])):  # 2026-11-11: leaked Steam semaphores blocked every launch  # found -> tested (user 2026-11-08)  # user 2026-11-08: game research -> experiments
        stamp = Q / f"lab/swarm-self/.last-{name}{'-' + args[0] if args else ''}"
        if subprocess.run(["pgrep", "-f", f"tools/{name}" + (f" {args[0]}" if args else "")], capture_output=True).returncode == 0:
            continue
        if stamp.exists() and time.time() - stamp.stat().st_mtime < every:
            continue
        stamp.parent.mkdir(parents=True, exist_ok=True)
        stamp.touch()
        subprocess.Popen([sys.executable, str(Q / f"tools/{name}")] + args, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                         start_new_session=True)


def _etime_s(e):
    """Seconds from ps etime ([[dd-]hh:]mm:ss); macOS ps has no etimes."""
    d, _, t = e.rpartition("-")
    p = [int(x) for x in t.split(":")]
    while len(p) < 3:
        p.insert(0, 0)
    return (int(d) if d else 0) * 86400 + p[0] * 3600 + p[1] * 60 + p[2]


def kill_orphans():
    """Agents started by a previous worker keep running after a restart (own process groups): stop them."""
    r = subprocess.run(["ps", "-A", "-o", "pid=,ppid=,command="], capture_output=True, text=True).stdout
    for l in r.splitlines():
        parts = l.split(None, 2)
        if len(parts) == 3 and parts[1] == "1" and "agentiloop --new -C" in parts[2] and "claude-queue/lab" in parts[2]:
            subprocess.run(["kill", parts[0]])
    # 2026-11-12: a lab nxm test (synthetic link key=labtest*) left Vortex running in the Everything bottle for 7 h and
    # its window sat on the Lab Screen. Lab test instances only (never a Vortex the user opened), > 60 min old, and only
    # when no lab game (NotProton wineserver) runs.
    if any(re.search(r"notproton/runners/.*wineserver", c) for c in subprocess.run(["ps", "-axo", "comm="], capture_output=True, text=True).stdout.splitlines()):
        return
    r = subprocess.run(["ps", "-A", "-o", "pid=,etime=,command="], capture_output=True, text=True).stdout
    for l in r.splitlines():
        parts = l.split(None, 2)
        if len(parts) == 3 and "Vortex.exe" in parts[2] and "key=labtest" in parts[2] and _etime_s(parts[1]) > 3600:
            subprocess.run(["kill", parts[0]])
            with open(Q / "lab/local-worker.log", "a") as f:
                f.write(f"{time.strftime('%F %T')} stopped lab test Vortex pid {parts[0]} (age {_etime_s(parts[1]) // 60} min)\n")


_sweep = {}
_swarm = {}
_CAP = {}


def never_run_priority_matrices(min_age=3600):
    """Matrices with "priority" < 5 (a deep dive's next hypothesis) that were written but never started (no <m>.ran from
    sweep.py, no .queue). 2026-11-10 oversee: DD2's H2 atomics matrix sat 9 h unqueued while auto env sweeps ran."""
    out = []
    for m in (Q / "lab").glob("*/sweeps/*.json"):
        try:
            pr = int(json.loads(m.read_text()).get("priority", 5))
        except Exception:
            continue
        if pr < 5 and not Path(str(m) + ".ran").exists() and not Path(str(m) + ".queue").exists() \
                and time.time() - m.stat().st_mtime > min_age:
            out.append(m)
    return out


def auto_queue_priority_matrices():
    for m in never_run_priority_matrices():
        stamp = Path(str(m) + ".autoq")   # at most one auto-queue per matrix per 2 h (a guard refusal must not loop)
        if stamp.exists() and time.time() - stamp.stat().st_mtime < 7200:
            continue
        stamp.write_text(time.strftime("%Y-%m-%d %H:%M\n"))
        Path(str(m) + ".queue").touch()
        beat(f"auto-queued never-run priority matrix {m.name}")
        try:
            with open(m.parent.parent / "APPROACHES.md", "a") as f:
                f.write(f"\n- {time.strftime('%Y-%m-%d %H:%M')} local-worker auto-queued priority matrix sweeps/{m.name} "
                        "(written but never queued or run).\n")
        except OSError:
            pass


def start_screen_pending(appid, lab=None):
    """True while the game's newest lab run still had in-game start-screen presses deferred (no game window / user
    present): a sweep would only measure that screen and abort on its text (KCD2 1771300 2026-11-12: EULA screen, 17
    auto-sweeps queued). Sweeps wait until a run gets past it."""
    d = (lab or (Q / "lab")) / str(appid)
    res = sorted(d.glob("result-*.json"))
    if not res:
        return False
    try:
        r = json.loads(res[-1].read_text())
    except Exception:
        return False
    return bool(r.get("ingame_deferred"))


_gl = {}


def start_screen_retry():
    """Zero-Claude retry of a game stuck on its own start screen (KCD2 EULA, 2026-11-12): its in-game presses
    (lab/<id>/ingame-keys, ingame-clicks) are scripted, but they were deferred because the user was at the Mac, and the
    Claude lab retry then sat behind the weekly pace line for hours. When the Mac has been idle >= 10 min, run
    `game-lab.py run <id> 300` here (max one per 40 min, 8 per day). Same gates as a sweep (caller checks them)."""
    try:
        act = json.loads((Q / "lab/state.json").read_text()).get("active")
    except Exception:
        return False
    d = Q / "lab" / str(act or "")
    if not act or not start_screen_pending(act) or not ((d / "ingame-keys").exists() or (d / "ingame-clicks").exists()):
        return False
    st_f = Q / "lab/.start-screen-retry.json"
    try:
        st = json.loads(st_f.read_text())
    except Exception:
        st = {}
    day = time.strftime("%Y-%m-%d")
    if st.get("day") != day:
        st = {"day": day, "n": 0, "t": 0}
    if st["n"] >= 8 or time.time() - st.get("t", 0) < 2400:
        return False
    try:
        if "m" not in _gl:
            import importlib.util
            spec = importlib.util.spec_from_file_location("game_lab_idle", Q / "tools/game-lab.py")
            _gl["m"] = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(_gl["m"])
        if _gl["m"].idle_seconds() < 600:
            return False
    except Exception:
        return False
    st.update(n=st["n"] + 1, t=time.time(), appid=act)
    st_f.write_text(json.dumps(st))
    beat(f"start-screen retry {act} ({st['n']}/8 today)")
    log = (d / "start-screen-retry.log").open("a")
    log.write(f"\n== {time.strftime('%Y-%m-%d %H:%M:%S')} local-worker start-screen retry\n")
    log.flush()
    _sweep["p"] = subprocess.Popen([sys.executable, str(Q / "tools/game-lab.py"), "run", str(act), "300"],
                                   stdout=log, stderr=subprocess.STDOUT)
    _sweep["name"] = f"{act} start-screen retry"
    return True


def run_queued_sweep():
    """Unattended sweeps (user, 2026-11-07): lab/<id>/sweeps/<m>.json.queue starts tools/sweep.py when away mode is on, no
    PAUSE file exists, no game runs and no Claude lab task holds the slot. Zero Claude tokens; Claude only designs matrices."""
    sp = _sweep.get("p")
    if sp is not None and sp.poll() is None:
        # 2026-11-08: the sweep used to block this loop for up to 6 h (heartbeat silent, side jobs stalled). It runs in the
        # background now; the loop keeps beating and running side jobs, but no local-model jobs until it ends.
        beat(f"sweep running: {_sweep.get('name')}")
        # 2026-11-11: back-to-back sweeps returned here forever, so the game swarm and self-research (both cloud-safe while a
        # game runs: llm.py/swarm.agent_bin switch to la-cloud) never ran for 10-12 h. Run one cloud-safe job per pass.
        try:
            import swarm
            sp2 = _swarm.get("p")
            act = json.loads((Q / "lab/state.json").read_text()).get("active")
            if sp2 is not None and sp2.poll() is None:
                if time.time() - _swarm["t"] > 2400:
                    sp2.kill()
            elif act and swarm.stale(act):
                beat(f"swarm {act} (during sweep)")
                _swarm["p"] = subprocess.Popen([sys.executable, str(Q / "tools/swarm.py"), act],
                                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                _swarm["t"], _swarm["name"] = time.time(), act
            else:
                i = swarm._next_self()
                if i is not None:
                    beat(f"self-research {i} (during sweep)")
                    swarm.do_job(("self", "system", i))
        except Exception as e:
            beat(f"swarm during sweep error: {e}")
        time.sleep(30)
        return True
    if (Q / "PAUSE").exists() or (Q / "lab/PAUSE").exists() or not (Q / "lab/AWAY").exists() or wine_running():
        return False
    if any("lab" in f.name for f in (Q / "running").glob("*.md")):
        return False
    try:  # runner lane G (any game-launching task, not only "-lab-" names) holds lab/.lane-g-busy while it runs
        _g = json.loads((Q / "lab/.lane-g-busy").read_text())
        os.kill(int(_g["pid"]), 0)
        return False
    except Exception:
        pass
    busy = Q / "lab/.steam-in-use-elsewhere"   # user in-game on another computer: launching would kick them (sweep.py)
    if busy.exists() and time.time() - busy.stat().st_mtime < 45 * 60:
        return False
    def _prio(qf):  # matrix "priority" (lower first, default 5): the deep dive's top approach must not wait behind env A/Bs
        try:
            return (int(json.loads(qf.with_suffix("").read_text()).get("priority", 5)), qf.name)
        except Exception:
            return (5, qf.name)
    if start_screen_retry():
        return True
    auto_queue_priority_matrices()
    # 2026-11-11: captions need the local vision model (off while a game runs); back-to-back sweeps left 81 shots uncaptioned.
    # Let the loop drain a backlog before the next sweep starts (caption_one_shot runs 5 of 6 passes).
    try:
        _act = json.loads((Q / "lab/state.json").read_text()).get("active")
        _d = Q / "lab" / str(_act)
        _done = (_d / "SHOTS.md").read_text() if (_d / "SHOTS.md").exists() else ""
        if _act and sum(1 for f in _d.glob("shot-*.png") if time.time() - f.stat().st_mtime < 86400
                        and f.name not in _done) > 5 and any(Q.glob("lab/*/sweeps/*.json.queue")):
            beat("captions first: shot backlog before the next sweep")
            return False
    except Exception:
        pass
    for qf in sorted((Q / "lab").glob("*/sweeps/*.json.queue"), key=_prio):
        appid, matrix = qf.parent.parent.name, qf.with_suffix("")
        if start_screen_pending(appid):
            continue
        qf.unlink(missing_ok=True)   # one shot: a crash must not loop the game
        beat(f"sweep {appid} {matrix.name}")
        _sweep["p"] = subprocess.Popen([sys.executable, str(Q / "tools/sweep.py"), appid, str(matrix)],
                                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        _sweep["name"] = f"{appid} {matrix.name}"
        return True
    return False


_cloud_hunt = {"t": None}

# 2026-11-10 oversee: the worker ran 10 h on code from before the 03:13 sweep-priority fix (Python never reloads), so env
# A/B sweeps kept running ahead of DD2's priority-1 New Game sweep. Re-exec when our own code changed and settled.
_T0 = time.time()
try:  # code-load time for the runner health check (ps lstart does not change on os.execv re-exec)
    (Q / "lab/.local-worker-loaded.json").write_text(json.dumps({"pid": os.getpid(), "t0": _T0}))
except Exception:
    pass
_SRC = [Path(__file__).resolve()] + [Q / "tools" / m for m in ("llm.py", "swarm.py", "swarm_roles.py", "project_swarm.py")]


def reload_if_code_changed():
    if any(d.get("p") is not None and d["p"].poll() is None for d in (_sweep, _swarm)):
        return  # a running sweep/swarm is tracked only in memory: never drop it
    try:
        newest = max(f.stat().st_mtime for f in _SRC if f.exists())
    except ValueError:
        return
    if newest <= _T0 or time.time() - newest < 120:
        return  # unchanged, or still being edited
    try:
        for f in _SRC:
            if f.exists():
                compile(f.read_text(), str(f), "exec")
    except Exception as e:
        beat(f"code changed but does not compile, keeping old code: {e}")
        return
    with open(Q / "logs/worker-restart.log", "a") as fh:
        fh.write(time.strftime("%c") + " worker re-exec: own code changed\n")
    beat("re-exec: code changed")
    os.execv(sys.executable, [sys.executable] + sys.argv)


def main():
    kill_orphans()
    while True:
        reload_if_code_changed()
        if (Q / "PAUSE-LOCAL").exists():  # user paused the local model: unload any stray load within one loop
            try:
                _gone = llm.unload_local()
                if _gone:
                    beat(f"PAUSE-LOCAL: unloaded {', '.join(_gone)}")
            except Exception:
                pass
        side_jobs()
        try:
            kill_orphans()
        except Exception:
            pass
        try:
            refresh_free_models()
        except Exception as e:
            beat(f"freellmpool upgrade failed: {e}")
        # cloud models (tools/llm.py) keep working while a game runs; only the lab pause stops this worker
        if not _cloud_hunt["t"] or not _cloud_hunt["t"].is_alive():  # user, 2026-11-08: free models never idle
            try:
                import swarm, threading
                _cloud_hunt["t"] = threading.Thread(target=swarm.cloud_speed_loop,
                                                    args=(lambda: (Q / "PAUSE").exists(),), daemon=True)
                _cloud_hunt["t"].start()
                beat("cloud speed hunt thread started")
            except Exception as e:
                beat(f"cloud hunt start failed: {e}")
        _m = Q / "lab/.local-ai-paused"  # a game run paused the local AI; resume it if that run died without cleanup
        if _m.exists():
            try:
                os.kill(int(_m.read_text().strip()), 0)
                beat("game run in progress: local AI off")  # silent here looked like a dead worker (health check, 2026-11-09)
                # 2026-11-11: self-research stalled for ~22 h because this branch skipped every job. Cloud-only jobs
                # (provider hunt, system self-research; agent_bin() uses la-cloud while Wine runs) are allowed now.
                try:
                    import swarm
                    i = swarm._next_hunt()
                    job = ("hunt", "providers", i) if i is not None else None
                    if job is None and swarm._next_self() is not None:
                        job = ("self", "system", swarm._next_self())
                    if job:
                        beat(f"game run: cloud {job[0]} job")
                        swarm.do_job(job)
                except Exception as e:
                    beat(f"game-run cloud job failed: {e}")
                time.sleep(30)
                continue  # game run in progress: local AI stays off, no local jobs at all
            except (ProcessLookupError, ValueError):
                _m.unlink(missing_ok=True)
                if not (Q / "PAUSE-LOCAL").exists():  # user-paused local model stays off
                  subprocess.run(["open", "-g", "-a", "Ollama"])
                  subprocess.run(["launchctl", "bootstrap", f"gui/{os.getuid()}",
                                os.path.expanduser("~/Library/LaunchAgents/local.claude-llama-cpu.plist")])
                beat("resumed local AI after a game run died")
            except PermissionError:
                beat("game run in progress: local AI off")
                time.sleep(30)
                continue
        if (Q / "lab/PAUSE").exists():
            # user, 2026-11-07: game work paused, system speed-up work goes on: only non-game swarm jobs (model hunt,
            # self-improvement research) run while lab/PAUSE exists; ~/claude-queue/PAUSE still stops everything
            beat("lab paused: self-improvement only")
            try:
                if maybe_publish():  # 2026-11-15 oversee: the daily push only ran in the unpaused branch (59 h gap)
                    continue
                import swarm
                if swarm.project_dir():  # user, 2026-11-13: free/local models work on the user's project all the time
                    pj = swarm.next_job()
                    if pj and pj[0] == "project":
                        beat(f"lab paused: project research {pj[1]}")
                        beat(swarm.do_job(pj))
                        continue
                i = swarm._next_hunt()
                job = ("hunt", "providers", i) if i is not None else None
                if job is None:
                    i = swarm._next_self()
                    job = ("self", "system", i) if i is not None else None
                if job:
                    beat(f"lab paused: {job[0]}")
                    swarm.do_job(job)
                elif swarm.speed_due():  # user, 2026-11-07: back to back, indefinitely, until saturated
                    beat("lab paused: speedhunt")
                    beat(swarm.speedhunt(n_cloud=0))  # cloud agents run in cloud_speed_loop
                    continue
                else:
                    i = swarm._next_self(gap=0)
                    if i is not None:
                        beat("lab paused: self (speed hunt saturated)")
                        swarm.do_job(("self", "system", i))
            except Exception as e:
                beat(f"self job failed: {e}")
            time.sleep(60)
            continue
        try:
            if run_queued_sweep():
                continue
        except Exception as e:
            beat(f"sweep error: {e}")
        _sp = _swarm.get("p")
        if _sp is not None and _sp.poll() is None:
            if time.time() - _swarm["t"] > 2400:
                _sp.kill()
                beat(f"swarm {_swarm['name']} killed after 40 min")
            else:
                beat(f"swarm {_swarm['name']} running")
                time.sleep(30)
            continue
        try:
            # 2026-11-11: swarm before captions: an 81-shot caption backlog (each `continue`s) starved the game swarm for 12 h.
            # The swarm runs in the background, so starting it first costs captions nothing but its own GPU share.
            # swarm: every free model on the lab's current game between Claude attempts (user, 2026-11-05)
            try:
                act = json.loads((Q / "lab/state.json").read_text()).get("active")
                import swarm
                if act and swarm.stale(act):
                    # 2026-11-10: a blocking 40 min swarm run kept DD2's priority-1 sweep waiting after lane G freed.
                    # Background now; the loop polls for queued sweeps every 30 s while it runs (see _swarm check above).
                    beat(f"swarm {act}")
                    _swarm["p"] = subprocess.Popen([sys.executable, str(Q / "tools/swarm.py"), act],
                                                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                    _swarm["t"], _swarm["name"] = time.time(), act
                    continue
            except Exception as e:
                beat(f"swarm error: {e}")
            # captions first: a 15 min digest job ahead of them left 25 shots uncaptioned for 3 h (2026-11-04) and lab runs paid for images
            # a hung ollama/sips call once left the heartbeat dead for 96 min: abort any single caption after 7 min
            signal.signal(signal.SIGALRM, lambda *a: (_ for _ in ()).throw(TimeoutError("caption took > 7 min")))
            signal.alarm(420)
            try:
                # 2026-11-11: every 6th pass skips captions so digests, self-research and pre-research get a turn
                # (an 81-shot backlog had starved them for 10+ h)
                _CAP["n"] = _CAP.get("n", 0) + 1
                c = caption_one_shot() if _CAP["n"] % 6 else None
            finally:
                signal.alarm(0)
            if c:
                beat(f"caption {c}")
                continue
            if maybe_publish():
                continue
            k = stale_game()
            if k:
                beat(f"digest {k}")
                subprocess.run([sys.executable, str(Q / "tools/local-digest.py"), k], capture_output=True, timeout=900)
                continue
            n = index_one_note()
            if n:
                beat(f"index {n}")
                continue
            # nothing else to do: keep every hand on lab problems (web research on the active game, then pre-research
            # of the next games in the queue); user, 2026-11-05
            try:
                import swarm
                j = swarm.next_job()
                if j:
                    beat(f"{j[0]} {j[1]}" + (f" topic {j[2]}" if len(j) > 2 else ""))
                    r = subprocess.run([sys.executable, "-c", "import sys; sys.path.insert(0, %r); import swarm; "
                                        "print(swarm.do_job(%r))" % (str(Q / "tools"), j)],
                                       capture_output=True, text=True, timeout=2400)
                    beat(f"done: {(r.stdout or r.stderr).strip()[-120:]}")
                    continue
            except Exception as e:
                beat(f"swarm error: {e}")
            beat("idle: everything digested, indexed and captioned")
        except Exception as e:
            beat(f"error: {e}")
        time.sleep(120)


if __name__ == "__main__":
    main()
