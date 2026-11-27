#!/usr/bin/env python3
"""Always-on Claude worker. Takes tasks from ~/claude-queue/tasks, paces itself
against the 5-hour and weekly usage limits, and picks the model tier that fits.

  tasks/*.md     pending tasks (optional first line "cwd: /path"), oldest first
  running/ done/ task state
  RULES.md       appended to every run's system prompt
  REPORT.md      one entry per run
  PAUSE          create this file to pause the runner
  state.json     tier, last usage, idle info
"""
import fcntl, fnmatch, importlib.util, json, os, queue, random, re, shutil, signal, subprocess, sys, threading, time, urllib.error, urllib.request, zlib
from datetime import datetime, timedelta, timezone
from pathlib import Path

Q = Path.home() / "claude-queue"
CLAUDE = str(Path.home() / ".local/bin/claude")
WEEKLY_RESERVE = float(os.environ.get("RUNNER_WEEKLY_RESERVE", 98))  # stop using the weekly limit past this %
FIVE_HOUR_STOP = 92.0
TIERS = [("opus", "high"), ("sonnet", "medium"), ("haiku", "low")]
RUN_TIMEOUT = 90 * 60
SILENCE_TIMEOUT = 30 * 60  # no stdout line (not even a tool heartbeat) for this long -> the run is hung


CHILD_PGIDS = set()  # one claude process group per running lane


def _stop_child_and_exit(signum, frame):
    """SIGTERM/SIGINT to the runner (launchd unload, restart) also stops every running claude group, so no orphan spends."""
    try:
        log(f"runner stopped by signal {signum}")  # 2026-11-16 oversee: a user pause (bootout) looked like a crash ("no clean stop logged")
    except Exception:
        pass
    for g in list(CHILD_PGIDS):
        try:
            os.killpg(g, 15)
        except Exception:
            pass
    sys.exit(128 + signum)


DEFER_RE = re.compile(r"(?i)\b(waiting (on|for) the background|i'?ll report (back )?when|will report (back )?when it|"
                      r"once (it|the [a-z ]+) (completes|finishes)[, ]+i'?ll|when it completes,? i'?ll)")


def deferred_final(text):
    """True when a headless run ended its turn waiting on a background job (pure, tested by --selftest).
    2026-11-08: speedup-sweeps ended with "Waiting on the background benchmark; I'll report when it completes", the
    watchdog killed it (no exit after the result event) and it was filed as done with no result."""
    return bool(DEFER_RE.search((text or "")[-600:]))


def run_hang_reason(now, start, last_out, result_at=0):
    """Why the watchdog must kill a run regardless of output, or "" (pure, tested by --selftest)."""
    if result_at and now - result_at > 180:  # claude -p can keep stdout open after its result event (CC issue 25629)
        return "no exit after the result event"
    if now - start > RUN_TIMEOUT + 300:
        return f"over the {RUN_TIMEOUT // 60} min run limit"
    if now - last_out > SILENCE_TIMEOUT:
        return f"no output for {int((now - last_out) // 60)} min"
    return ""
LA_LOG = Q / "logs/la-violations.log"  # runs that read >5 KB files without one `la` call (health_problems reads it)
BIG_READS = 5  # more big reads than this with zero `la` calls = a violation
IDLE_SLEEP = 1 * 3600  # when discovery finds nothing new
DISCOVERY_GAP = 90 * 60  # min time between discovery rounds while the week burns faster than sustainable
DISCOVERY_DRY_GAP = 40 * 60  # 2026-11-17 oversee: 5 rounds in 14 min (10:03-10:17) after rounds that queued no task


def discovery_wait(state, now, week_reset):
    """Seconds to wait before the next discovery round when the last one queued no task (0 = go).
    Exempt in the last 3 h before the weekly reset (unused budget is lost then)."""
    if not state.get("disc_dry") or week_reset - now < 3 * 3600:
        return 0
    return max(0, DISCOVERY_DRY_GAP - (now - state.get("last_discovery", 0)))

for d in ("tasks", "running", "done", "logs"):
    (Q / d).mkdir(parents=True, exist_ok=True)


WRITE_LK = threading.RLock()  # lane threads and the scheduler share runner.log, state.json and REPORT.md


def log(msg):
    line = f"{datetime.now():%F %T} {msg}"
    with WRITE_LK:
        print(line, flush=True)
        # 2026-11-15 oversee: --selftest wrote fake lane lines ("eval-d in /tmp") into the real runner.log
        _st = "--selftest" in sys.argv or os.environ.get("RUNNER_SELFTEST_CHILD")
        if _st:  # 2026-11-20 oversee: suite tests set Q to a temp dir without logs/ (run-one.sh now exports the guard)
            (Q / "logs").mkdir(parents=True, exist_ok=True)
        with open(Q / ("logs/selftest.log" if _st else "runner.log"), "a") as f:
            f.write(line + "\n")


def load_state():
    try:
        return json.loads((Q / "state.json").read_text())
    except Exception:
        return {"tier": 1, "empty_discoveries": 0}


def save_state(s):
    with WRITE_LK:  # atomic: a reader (health checks, other tools) never sees a half-written file
        tmp = Q / f"state.json.tmp{os.getpid()}"
        tmp.write_text(json.dumps(s, indent=1))
        os.replace(tmp, Q / "state.json")


# ---------- usage ----------
def _creds():
    out = subprocess.run(["security", "find-generic-password", "-s", "Claude Code-credentials", "-w"],
                         capture_output=True, text=True).stdout.strip()
    if not out:
        return None
    try:
        return json.loads(out)["claudeAiOauth"]
    except Exception:
        return None


def _token():
    c = _creds()
    return c.get("accessToken") if c else None


def _token_expiry():
    c = _creds()
    return c.get("expiresAt") if c else None


def _epoch(v):
    if v is None:
        return None
    if isinstance(v, (int, float)):
        return float(v) / (1000 if v > 1e12 else 1)
    try:
        return datetime.fromisoformat(str(v).replace("Z", "+00:00")).timestamp()
    except Exception:
        return None


def _pct(v):
    # The usage endpoint reports percentages (0-100); only the CLI's rate_limit_event uses 0-1 fractions. Never rescale:
    # the old "<= 1.0 means a fraction" guess read 1% as 100% right after each 5 h reset, so the watchdog killed runs and
    # the runner slept whole windows (Oct 30-31, ~15 h lost) while the pace hook stalled every session 9 min per action.
    return None if v is None else float(v)


def usage_implausible(u, now=None):
    """A window cannot be at its stop line minutes after it reset: such a reading is a parse/API error, not real usage."""
    now = now or time.time()
    for key, stop, length, grace in (("five", FIVE_STOP, 5 * 3600, 1800), ("week", WEEK_STOP, 7 * 86400, 3 * 3600)):
        used, reset = u[key]
        if reset and used >= stop and reset - now > length - grace:
            return f"{key} {used:.0f}% only {(length - (reset - now)) / 60:.0f} min after its reset"
    return ""


def usage_crosscheck():
    """Second source: the CLI's own rate_limit_event (0-1 fraction) in the newest run log must agree with the cached
    endpoint reading for the same 5 h window. Returns a problem description or ''."""
    try:
        c = json.loads(USAGE_CACHE.read_text())
        five, freset = c["u"]["five"]
        logs = sorted((Q / "logs").glob("*.jsonl"), key=lambda p: p.stat().st_mtime)[-3:]
    except Exception:
        return ""
    for p in reversed(logs):
        if abs(p.stat().st_mtime - c.get("t", 0)) > 900:
            continue
        with open(p, "rb") as f:
            f.seek(max(0, p.stat().st_size - 300_000))
            ev = re.findall(r'"five_hour":\{"utilization":([\d.]+),"resetsAt":(\d+)', f.read().decode(errors="ignore"))
        if ev:
            cli, reset = float(ev[-1][0]) * 100, float(ev[-1][1])
            if abs(reset - (freset or 0)) < 300 and abs(cli - five) > 15:
                return f"usage misread: the endpoint reading says 5h {five:.0f}% but the CLI reports {cli:.0f}% for the same window"
            return ""
    return ""


USAGE_CACHE = Q / "lab" / ".usage-shared.json"
USAGE_MIN_GAP = 60.0  # seconds between usage endpoint calls (the 429 storm of Oct 28-Nov 1 came from unpaced polling)


def get_usage(max_age=60):
    """Usage shared by the runner and every pace hook: one fetch per minute at most, and after a 429 the last good
    reading (up to 30 min old) is used while backing off 5 min, instead of stalling."""
    now = time.time()
    with open(str(USAGE_CACHE) + ".lock", "a") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)  # parallel hooks raced past the backoff claim and all hit the 429
        return _get_usage_locked(max_age, time.time())


def _get_usage_locked(max_age, now):
    try:
        c = json.loads(USAGE_CACHE.read_text())
    except Exception:
        c = {}
    fresh = c.get("u") and now - c.get("t", 0) < max_age
    # Hard floor: never two endpoint calls within USAGE_MIN_GAP, even from callers that ask for max_age=0.
    too_soon = now - c.get("last_try", 0) < USAGE_MIN_GAP
    if fresh or too_soon or now < c.get("backoff_until", 0):
        return c.get("u") if c.get("u") and now - c.get("t", 0) < 1800 else None
    c["last_try"] = now
    c["backoff_until"] = now + 20  # claim the fetch so parallel hooks don't all hit the endpoint
    USAGE_CACHE.write_text(json.dumps(c))
    u = _fetch_usage()
    if u:
        # Keep last_try (the 60 s floor) and the failure streak: a success between two 429s must not reset the backoff
        # escalation (2026-11-17: fail/success alternation kept every window at 5 min). The streak expires 30 min after its last failure.
        streak = c.get("fails", 0) if now - c.get("fail_t", 0) < 1800 else 0
        c = {"t": now, "u": u, "last_try": now, "fails": streak, "fail_t": c.get("fail_t", 0)}
    else:
        c["fails"] = c.get("fails", 0) + 1 if now - c.get("fail_t", 0) < 1800 else 1
        c["fail_t"] = now
        c["auth"] = bool(_FAIL.get("auth"))  # read by usage_refresh_due(): a 401 means the stored token has expired
        # Consecutive failures double the 5 min backoff up to 15 min (never above the 30 min stale-reading limit).
        wait = _FAIL.get("wait", 300) if _FAIL.get("auth") else max(_FAIL.get("wait", 300), min(900, 300 * 2 ** (c["fails"] - 1)))
        c["backoff_until"] = now + wait
        # One log line per backoff window, not per call: the window is the unit that repeats, not each retry.
        if "err" in _FAIL and now >= c.get("err_logged_until", 0):
            log(f"usage check failed: {_FAIL['err']}; backing off {wait:.0f}s")
            c["err_logged_until"] = c["backoff_until"]
    USAGE_CACHE.write_text(json.dumps(c))
    return u or (c.get("u") if c.get("u") and now - c.get("t", 0) < 1800 else None)


def usage_refresh_due(now=None):
    """After a 401 the cached (stale) reading hides the failure from the caller, so the main loop never ran its token
    refresh. Due while the last fetch was a 401, at most once per 5 min."""
    now = now or time.time()
    try:
        c = json.loads(USAGE_CACHE.read_text())
    except Exception:
        return False
    return bool(c.get("auth")) and now - c.get("refresh_at", 0) >= 300


def usage_mark_refresh(now=None):
    """Record a refresh attempt (once per 5 min). The 401 backoff stays until usage_release_backoff()."""
    now = now or time.time()
    with open(str(USAGE_CACHE) + ".lock", "a") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        try:
            c = json.loads(USAGE_CACHE.read_text())
        except Exception:
            c = {}
        c.update(refresh_at=now)
        USAGE_CACHE.write_text(json.dumps(c))


def usage_release_backoff():
    """Let the next get_usage() fetch at once. Called only after the refresh finished, so the retry uses the new token."""
    with open(str(USAGE_CACHE) + ".lock", "a") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        try:
            c = json.loads(USAGE_CACHE.read_text())
        except Exception:
            c = {}
        c["backoff_until"] = 0
        USAGE_CACHE.write_text(json.dumps(c))


def usage_refresh_token():
    """The 401 path: one tiny haiku call (any Claude Code call rotates the stored token), then one retry of the usage read.
    The retry waits out the 60 s fetch floor first. Logs the exit code, whether the stored expiry changed and the retry
    result (never the token). A stale login is logged and added to NEEDS-USER: only the user can sign in again."""
    exp_before = _token_expiry()
    usage_mark_refresh()
    try:
        p = subprocess.run([CLAUDE, "-p", "reply ok", "--model", "haiku", "--max-turns", "1"],
                           capture_output=True, text=True, timeout=120)
        rc, out = p.returncode, (p.stdout or "") + (p.stderr or "")
    except Exception as e:
        rc, out = -1, str(e)
    time.sleep(USAGE_MIN_GAP)  # the last fetch was a 401 at most a few seconds ago: 60 s after it, the floor is clear
    usage_release_backoff()
    u = get_usage()
    stale = bool(AUTH_FAIL_RE.search(out[:600]))
    log(f"usage 401 refresh: claude exit {rc}, stored expiry {'changed' if _token_expiry() != exp_before else 'unchanged'}, "
        f"retry {'ok' if u else 'failed'}" + ("; stale login: sign in with /login (NEEDS-USER)" if stale else ""))
    if stale:
        with open(Q / "NEEDS-USER.md", "a") as f:
            f.write(f"\n- {time.strftime('%Y-%m-%d %H:%M')} usage check: login expired (refresh says 'not logged in'). "
                    "Sign in to Claude Code yourself (/login); the runner cannot do it.\n")
    return u


_FAIL = {}  # last failed fetch: "wait" (seconds to back off) and "err" (text), read by _get_usage_locked


def _fetch_usage():
    """Returns {'five': (pct, reset_epoch), 'week': (pct, reset_epoch)} or None."""
    _FAIL.clear()
    tok = _token()
    if not tok:
        return None
    req = urllib.request.Request("https://api.anthropic.com/api/oauth/usage", headers={
        "Authorization": f"Bearer {tok}", "anthropic-beta": "oauth-2025-04-20",
        "Content-Type": "application/json", "User-Agent": "claude-cli"})
    try:
        data = json.load(urllib.request.urlopen(req, timeout=20))
    except urllib.error.HTTPError as e:
        # 429: honour retry-after (seconds) as a floor on the 5 min backoff, plus a little jitter so parallel
        # runners don't retry together. A spend-limit 429 is not transient: back off an hour.
        wait = 300.0
        try:
            wait = max(wait, min(3600.0, float(e.headers.get("retry-after"))))
        except (TypeError, ValueError):
            pass
        try:
            body = e.read(2000).decode("utf-8", "replace").lower()
        except Exception:
            body = ""
        if "spend" in body:
            wait = 3600.0
        # 401: the keychain token is being rotated by Claude Code; a fresh read usually works within a minute,
        # so retry soon instead of escalating the 5-15 min backoff (2026-11-01..03: 401 gaps of 5-10 min).
        auth = e.code == 401
        if auth:
            wait = 90.0
        _FAIL.update(wait=wait + random.uniform(0, 30), err=str(e), auth=auth)
        return None
    except Exception as e:
        _FAIL.update(err=str(e))
        return None
    res = {}
    # Flat format: {"five_hour": {"utilization": .., "resets_at": ..}, "seven_day": {...}}
    for key, name in (("five_hour", "five"), ("seven_day", "week")):
        w = data.get(key)
        if isinstance(w, dict) and w.get("utilization") is not None:
            res[name] = (_pct(w["utilization"]), _epoch(w.get("resets_at")))
    # 2026-11-15: Fable has its own weekly pool (e.g. "seven_day_fable"); the user wants it used as fast as possible
    for key, w in data.items():
        if "fable" in str(key).lower() and isinstance(w, dict) and w.get("utilization") is not None:
            res["fable"] = (_pct(w["utilization"]), _epoch(w.get("resets_at")))
    # Newer format: a "limits" list of windows
    for w in data.get("limits") or []:
        if not isinstance(w, dict):
            continue
        kind = str(w.get("window") or w.get("type") or w.get("name") or "")
        util = w.get("utilization", w.get("used_percentage", w.get("percent_used", w.get("percent"))))
        if util is None:
            continue
        if "fable" in json.dumps(w.get("scope") or kind).lower():  # weekly_scoped share for Fable (up to 50% of week)
            res.setdefault("fable", (_pct(util), _epoch(w.get("resets_at") or w.get("reset_at"))))
            continue
        name = "five" if re.search(r"five|5h|session", kind) else "week" if re.search(r"seven|7d|week", kind) and "opus" not in kind and "sonnet" not in kind else None
        if name and name not in res:
            res[name] = (_pct(util), _epoch(w.get("resets_at") or w.get("reset_at")))
    if "five" not in res or "week" not in res:
        (Q / "logs/usage-raw.json").write_text(json.dumps(data, indent=1))
        log("usage format not recognised; saved logs/usage-raw.json")
        return None
    bad = usage_implausible(res)
    if bad:
        (Q / "logs/usage-raw.json").write_text(json.dumps(data, indent=1))
        log(f"usage implausible ({bad}); reading ignored, raw saved to logs/usage-raw.json")
        return None
    return res


# ---------- tasks ----------
def next_task():
    # lab rounds go first: the lab slot sat idle 63 min behind older oversee/self-fix tasks (2026-11-04 04:23 -> 05:19)
    tasks = sorted((t for t in (Q / "tasks").glob("*.md") if not task_not_yet_due(t.name) and not baseline_holds(t.name)
                    and not steam_busy_holds(t.name)),
                   key=lambda p: (task_rank(p.name, time.time() - p.stat().st_mtime), p.stat().st_mtime))
    return tasks[0] if tasks else None


def steam_busy_holds(name):
    """A game-test task waits while the user's Steam account is in-game on another computer (lab/.steam-in-use-elsewhere,
    written by game-lab.py/sweep.py from Steam's dialog; pressing Continue would kick the user). 2026-11-08: every DD2
    launch from ~16:00 stalled on that dialog; a Claude lab run would only pay to rediscover it."""
    if not re.search(r"-lab-\d+\.md$", name):
        return False
    m = Q / "lab/.steam-in-use-elsewhere"
    return m.exists() and time.time() - m.stat().st_mtime < 45 * 60


AUDIT_OVERDUE = 6 * 3600  # a queued supervisor audit older than this runs before game tests
STARVE_AGE = 24 * 3600  # any other task older than this ranks with the deep dives


def task_rank(name, age=0):
    """Order under a binding weekly pace: a game test first, then a per-game deep dive, then other lab work, then the rest.
    On 2026-11-05 the infra task lab-dx12-fex-lane-guard (06:15) ran before the Dragon's Dogma 2 test (06:16, it waited
    until 08:42), and an fh5 study ran before the Witcher 3 deep dive, because any "-lab-" name ranked the same."""
    # 2026-11-07: under the weekly pace gate the DD2 test was always re-queued at rank 0, so the 2026-11-05 20:55
    # supervisor audit waited 35 h and self-fix/self-review/memory tasks 27-30 h. Aging stops that starvation.
    if "-rush-" in name:  # user asked to hurry (2026-11-11): first in line, does not change the pace gate
        return -2
    if name.endswith("-oversee.md") and "-deep-" not in name and age > AUDIT_OVERDUE:
        return -1
    # 2026-11-13 oversee: "-lab-2322010-rerun.md" missed the old r"-lab-\d+\.md$" and ranked 2 with the test-findings
    # tasks, so GoW Ragnarok (the only active game, 0 launches in 14 h) waited behind 2 findings stacks for other games.
    if re.search(r"-lab-\d+(-[a-z0-9-]+)?\.md$", name):
        return 0
    if re.search(r"-deep-\d+-", name):
        return 1
    base = 2 if "-lab-" in name else 3
    return 1 if age > STARVE_AGE else base


BASELINE_MAX = 25 * 60  # game-lab.py run 300 s plus its own no-launch / DXMT / remediation retries


def baseline_alive(appid, now=None):
    """Seconds since the scripted baseline for appid started if it is still running (lab/<appid>/.baseline.json), else 0."""
    try:
        b = json.loads((Q / "lab" / str(appid) / ".baseline.json").read_text())
    except Exception:
        return 0
    age = (now or time.time()) - b.get("t", 0)
    if age > BASELINE_MAX or b.get("done"):
        return 0
    try:
        os.kill(int(b["pid"]), 0)
    except Exception:
        return 0
    return max(1, age)


def baseline_holds(name):
    m = re.search(r"-lab-(\d+)\.md$", name)
    return bool(m) and bool(baseline_alive(m.group(1)))


def lab_baseline(appid, why):
    """Free first test: run `game-lab.py run <appid> 300` from the runner itself (no Claude usage; it launches, records
    frames/crashes and applies its own scripted retries). The Claude test task waits for it and starts from its result.
    Dragon's Dogma 2's test waited 2.5 h behind the weekly pace gate on 2026-11-05 although the launch is fully scripted."""
    d = Q / "lab" / str(appid)
    d.mkdir(parents=True, exist_ok=True)
    if baseline_alive(appid):
        return False
    cr = subprocess.run([sys.executable, str(LAB_TOOL), "can-run"], capture_output=True, text=True)
    if cr.returncode != 0:
        return False
    out = open(d / "baseline.out", "w")
    pr = subprocess.Popen([sys.executable, str(LAB_TOOL), "run", str(appid), "300"], stdout=out, stderr=subprocess.STDOUT,
                          start_new_session=True, cwd=str(Q / "lab"))
    (d / ".baseline.json").write_text(json.dumps({"pid": pr.pid, "t": time.time(), "why": why}))
    log(f"lab: {appid} scripted baseline run started ({why}; free, Claude test task waits for it)")
    return True


def task_not_yet_due(name, now=None):
    """A task named <YYYYMMDD-HHMM>-... with a future stamp is a dated reminder: it waits until then. The "due 2026-11-11"
    DXMT PR re-check ran 4 times on 2026-11-04 (13:28-21:17), each time re-queuing itself a week out."""
    m = re.match(r"(\d{8}-\d{4})", name)
    try:
        future = bool(m) and datetime.strptime(m.group(1), "%Y%m%d-%H%M") > (now or datetime.now())
    except ValueError:
        return False
    if future and not WILD_RE.search(name):
        # 2026-11-17: discovery runs stamped new finds hours ahead (04:00..15:00) to dodge name clashes, so 11 real tasks
        # waited while discovery ran 13 times in 90 min and queued more. A future stamp only means "wait" when the task
        # says so (system schedules match WILD_RE; rechecks/reminders name a due time).
        try:
            head = (Q / "tasks" / name).read_text(errors="ignore")[:800]
        except OSError:
            return future
        return bool(REMINDER_RE.search(name + " " + head))
    return future


REMINDER_RE = re.compile(r"(?i)\b(due|re-?check|remind(er)?|not[- ]before|wait until|revisit|scheduled|on or after)\b")


DISCOVERY = """There are no queued tasks. You are the user's research worker. Your job is to DISCOVER NEW THINGS on the
0. FIRST read ~/claude-queue/inbox/SCOUT.md: repos the free local-model scout found and rated (it runs nonstop). Investigate
   the [3] and [2] entries not yet in SOURCES.md, then move processed lines to inbox/SCOUT-done.md. Add good new search
   queries (one per line) to inbox/scout-queries.txt so the scout keeps exploring new areas for free.
internet that help Windows games run on Apple Silicon Macs through NotProton / CrossOver / Wine, and to turn them into fixes.

Read ~/claude-queue/PROJECTS.md, ~/claude-queue/STRATEGY.md, ~/claude-queue/knowledge/wiki/index.md (open only the wiki pages you need; knowledge/INDEX.md lists the raw dumps), ~/claude-queue/SOURCES.md (everything already found), ~/claude-queue/WATCH.md and the last
150 lines of ~/claude-queue/REPORT.md first, so you look for what is NOT already known.

1. Explore for new sources (most of the run). Aim for at least 5 sources that are not in SOURCES.md. Use many angles:
   - GitHub search API with curl (no login; ~10 searches/min): repositories, code and commits, sorted by updated, e.g.
     https://api.github.com/search/repositories?q=<terms>+pushed:>YYYY-MM-DD&sort=updated . Try varied terms (moltenvk fork,
     dxvk macos, d3dmetal, gptk, wine macos patch, crossover bottle script, metal translation layer, anti-cheat wine mac,
     game-specific mac fixes, FEX macOS, rosetta game, vulkan metal, mesa kosmickrisp, ...).
   - Forks and network of the watched repos: forks with recent commits ahead of upstream, open PRs, linked issues.
   - Communities: Reddit (r/macgaming, r/wine_gaming, r/linux_gaming for carry-over fixes), CodeWeavers forums and
     compatibility DB, AppleGamingWiki, ProtonDB, Hacker News, Mastodon, blogs, YouTube video descriptions,
     non-English communities (Chinese, Japanese, Russian, Korean, Brazilian mac gaming forums).
   - Follow links: each good page usually points to more repos, tools and people; follow them.
   Add every new source to SOURCES.md (URL, what it is, today's date, useful?, notes) even if not useful, so it is not
   searched for again.
2. For each useful new find, write a task file to ~/claude-queue/tasks/<YYYYMMDD-HHMM>-<slug>.md (first line "cwd: <dir>")
   (stamp = the CURRENT time; a later stamp is only for a dated recheck and must say "recheck/due")
   saying what to try, the sources, and how to test it on this Mac.
   For a task about ONE specific game, first run `python3 ~/claude-queue/tools/game-lab.py owned "<appid or name>"`
   (Steam library + Heroic Epic/GOG, no model). NOT OWNED -> queue no task; add one line to ~/src/GAME-COMPAT.md
   (game, finding, source) so it is used if the game is ever bought.
3. Watch list: recheck WATCH.md entries older than 3 days; never queue a plain "recheck" task.
4. If exploration truly finds nothing new, spend the rest of the run covering popular Steam games not yet in
   ~/src/GAME-COMPAT.md (status under CrossOver/Wine on Apple Silicon, working settings or blocker).
5. LEARN. You are building lasting understanding, not just a link list. Relevant means anything that helps understand or improve running Windows games on Apple Silicon: Wine/CrossOver/NotProton internals, D3D-to-Metal and Vulkan-to-Metal translation (DXMT, D3DMetal/GPTK, DXVK, MoltenVK, KosmicKrisp, vkd3d), Metal and macOS changes, Rosetta/FEX, game engines and their quirks, anti-cheat and DRM status, performance techniques (upscalers, shader caches), and the people and projects behind them. Write what you learned into ~/claude-queue/knowledge/<topic>.md (create or update topic files; link each from knowledge/INDEX.md): how things work, current state with dates, known bugs and fixes, open questions. Then update ~/claude-queue/STRATEGY.md: which search angles found new things, which were dead ends, new keywords/names/projects learned from pages to search next, and open questions. Start each round from STRATEGY.md's open questions and new keywords so the search keeps widening.
Do not repeat done tasks (~/claude-queue/done). End with a short summary: new sources found, tasks queued.
The goal (every game perfect) is never met yet, so there is always more: only if this specific round added nothing to SOURCES.md, knowledge/, tasks or GAME-COMPAT.md, end with the line NOTHING_LEFT (the runner then rests briefly and tries new angles)."""


FIVE_STOP, WEEK_STOP = 98.0, 98.0  # user goal (2026-11-02): each window reaches ~100% exactly at its reset, never before;
# 98 leaves 2% slack. A supervisor run on Nov 1 lowered these to 93/95 because an old health check called >93/95 a bug.
PACE_TARGET, PACE_SLACK = 98.0, 2.0


def maybe_local(state, force=False):
    """The free local model (Ollama, tools/local-digest.py) condenses the active game's lab logs and proposes untried
    changes into lab/<id>/LOCAL-DIGEST.md, so Claude attempts start from a short digest instead of raw logs. Runs between
    tasks (at most every 30 min, or forced right before a lab attempt) and while Claude waits on pacing; never while
    a game (Wine) runs on the local model; the free cloud pool runs any time. A free-form `la` job wandered for 17 min without output; the scripted digest takes ~30 s."""
    if not force and time.time() - state.get("local_last", 0) < 1800:
        return
    # (tools/llm.py uses the free cloud pool first, so a running game no longer blocks this; local Ollama is skipped then)
    try:
        act = json.loads((Q / "lab/state.json").read_text()).get("active")
    except Exception:
        return
    if not act:
        return
    # Nov 2: the same unchanged 1022310 digest was rewritten 48 times in 24 h. Only redo it when a lab file is newer.
    d = Q / "lab" / act
    dig = d / "LOCAL-DIGEST.md"
    if not force and dig.exists() and not local_digest_stale(dig, d):
        return
    state["local_last"] = time.time()
    try:
        r = subprocess.run([sys.executable, str(Q / "tools/local-digest.py"), act], capture_output=True, text=True, timeout=900)
        log(f"local: digest for {act}: {(r.stdout or r.stderr).strip()[-120:]}")
    except Exception as e:
        log(f"local: digest for {act} failed: {e}")


def local_digest_stale(dig, d):
    """True when any other file in the game's lab dir is newer than its LOCAL-DIGEST.md."""
    try:
        t = dig.stat().st_mtime
        return any(f.stat().st_mtime > t for f in d.iterdir() if f.is_file() and f.name != dig.name)
    except Exception:
        return True


def burn_mode():
    """2026-11-15 user: a free usage reset and the Fable share both expire at the weekly reset, so spend the week as fast
    as possible until then. ~/claude-queue/BURN-UNTIL holds an epoch; past it, normal even pacing returns by itself."""
    if "--selftest" in sys.argv:
        return False  # the self-test checks the normal pacing rules
    try:
        return time.time() < float((Q / "BURN-UNTIL").read_text().split()[0])
    except Exception:
        return False


def burn_alert(u):
    """In burn mode, tell the user once when the weekly limit nears the stop line, so they can use their free reset."""
    if not burn_mode() or u["week"][0] < 95 or (Q / "logs/burn-alerted").exists():
        return
    (Q / "logs/burn-alerted").write_text(str(time.time()))
    msg = f"Weekly usage at {u['week'][0]:.0f}%: use your free usage reset now so work continues."
    with open(Q / "NEEDS-USER.md", "a") as f:
        f.write(f"\n- {datetime.now():%F %H:%M} {msg}\n")
    subprocess.run(["osascript", "-e", f'display notification "{msg}" with title "Claude runner" sound name "Glass"'])


def pace_gate(u, state=None):
    """Seconds to wait before starting another task. Usage may only track an even line that reaches PACE_TARGET% exactly at
    each window's reset (line = target * elapsed / length + slack). Ahead of it, wait until the line catches up; behind it,
    run freely (plan() then picks stronger models). The per-action pace hook only slowed tasks already running, so the
    week ran at ~5x the sustainable rate and would have stopped at 95% a day and a half before the reset (2026-11-01)."""
    now, out = time.time(), 0.0
    burn = burn_mode()
    for key, length in (("five", 5 * 3600), ("week", 7 * 86400)):
        if key == "week" and burn:
            continue  # burn mode: no weekly even-pace spreading (the 98% stop line still applies)
        used, reset = u[key]
        if not reset or reset <= now:
            continue
        elapsed = length - (reset - now)
        line = PACE_TARGET * elapsed / length + PACE_SLACK
        if used <= line:
            continue
        # Already ahead (e.g. after a burst): don't idle until the even line catches up; spread what is left evenly from
        # here to the reset instead, along a line anchored where we first noticed (same window = same reset time).
        anchors = state.setdefault("pace_anchor", {}) if state is not None else {}
        anc = anchors.get(key)
        if not anc or abs(anc[0] - reset) > 600:
            anc = [reset, now, used]
            anchors[key] = anc
        _, t0, u0 = anc
        rate = max(0.0, PACE_TARGET - u0) / max(1.0, reset - t0)  # % per second
        rline = u0 + rate * (now - t0) + PACE_SLACK / 2
        if used > rline:
            out = max(out, (used - rline) / rate if rate > 0 else reset - now)
    return out
STOPPED_MARK = "[runner: stopped near the usage limit; task re-queued]"


def over_limit(u):
    return u["five"][0] >= FIVE_STOP or u["week"][0] >= WEEK_STOP


def limit_risk():
    """Fail safe: True when usage is over the stop line, or when no fresh reading (<5 min) exists and the last known
    reading in the current window was already high (>=80% 5h or >=90% week). A blind watchdog let 5h reach 100% twice."""
    u = get_usage(120)
    try:
        c = json.loads(USAGE_CACHE.read_text())
    except Exception:
        c = {}
    if u and time.time() - c.get("t", 0) < 300:
        return over_limit(u)
    last = c.get("u")
    if not last:
        return False
    now = time.time()
    five, freset = last["five"]
    week, wreset = last["week"]
    # thresholds sit just under the 98% stop lines: a blind run can't climb 3% (week) / 10% (5h) between 2-min checks
    return (five >= FIVE_STOP - 10 and (freset or 0) > now) or (week >= WEEK_STOP - 3 and (wreset or 0) > now)


def _guard():
    spec = importlib.util.spec_from_file_location("runner_read_guard", Q / "tools/runner-read-guard.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def audit_run(logf, cwd, tag, la_log=None, record=True):
    """Hard check, not a prompt: count big-file reads (>5 KB, Read or a bash reader) and `la` calls in a run's jsonl.
    More than BIG_READS reads with no `la` call is logged and kept for health_problems()."""
    g = _guard()
    reads = la = 0
    # 2026-11-18: size the file as it was when it was read (the tool_result length), not at audit time. A file the
    # agent grew after reading it was counted as a big read, and the guard (which checks at read time) had let it pass.
    got = {}  # tool_use_id -> bytes the tool returned
    with open(logf, errors="ignore") as f:
        for line in f:
            try:
                ev = json.loads(line)
            except Exception:
                continue
            m = ev.get("message")
            if ev.get("type") != "user" or not isinstance(m, dict) or not isinstance(m.get("content"), list):
                continue
            for c in m["content"]:
                if isinstance(c, dict) and c.get("type") == "tool_result":
                    body = c.get("content")
                    n = len(json.dumps(body)) if not isinstance(body, str) else len(body.encode())
                    got[c.get("tool_use_id")] = n
    with open(logf, errors="ignore") as f:
        for line in f:
            try:
                ev = json.loads(line)
            except Exception:
                continue
            m = ev.get("message")
            if ev.get("type") != "assistant" or not isinstance(m, dict) or not isinstance(m.get("content"), list):
                continue
            for c in m["content"]:
                if not isinstance(c, dict) or c.get("type") != "tool_use":
                    continue
                i = c.get("input") or {}
                if c.get("name") == "Read":
                    narrow_read = bool(i.get("limit")) and int(i.get("limit")) <= 400  # same window the guard allows
                    if str(i.get("file_path", "")).lower().endswith(g.SKIP):
                        continue
                    if c.get("id") in got:
                        reads += got[c["id"]] > g.BIG and not narrow_read
                    else:
                        reads += bool(g.big(str(i.get("file_path", "")), cwd)) and not narrow_read
                elif c.get("name") == "Bash":
                    cmd = str(i.get("command", ""))
                    if c.get("id") in got:  # the output size the reader actually printed
                        reads += sum(1 for _, _, ok in g.bash_reads(cmd) if not ok) if got[c["id"]] > g.BIG else 0
                    else:
                        reads += sum(1 for _, path, ok in g.bash_reads(cmd) if not ok and g.big(path, cwd))  # ok = narrow window
                    # any free-model route counts (local la, la-cloud, fanout.py, freellmpool, digest.sh)
                    if re.search(r"/\.local/bin/la(-cloud)? |(?:^|[\s;&|(])la(-cloud)? --|fanout\.py|freellmpool|digest\.sh", cmd):
                        la += 1
    if record and reads > BIG_READS and la == 0:
        msg = f"{datetime.now():%Y-%m-%d %H:%M} la-skipped {tag}: {reads} big reads (>5 KB), 0 la calls ({Path(logf).name})"
        if la_log is None:  # the selftest passes its own log; it wrote 8 fake WARNINGs into runner.log in 3 h (2026-11-01)
            log("WARNING " + msg)
        with open(la_log or LA_LOG, "a") as f:
            f.write(msg + "\n")
    return reads, la


BIG_FILE = 5 * 1024  # files over this are digested by la before an agent reads them


def big_refs(prompt):
    """Queue files (<=3) that a prompt names and that are over BIG_FILE bytes; relative to ~/claude-queue."""
    names = re.findall(r"[\w./-]+\.(?:md|txt|json|jsonl|log|csv)\b", re.sub(r"~/claude-queue/", "", prompt))
    out = []
    for rel in dict.fromkeys(names):
        f = Q / rel
        if f.is_file() and f.stat().st_size > BIG_FILE and rel not in out:
            out.append(rel)
    return out[:3]


DIGEST_REUSE_MIN = 45  # a digest this fresh is reused: remaking 3 digests before each task held the runner 18 min
DIGEST_TIMEOUT = 240


def _digest_one(rel):
    """One digest.sh call in its own process group. subprocess.run(timeout=) killed only the shell; its children kept
    the pipe open and communicate() blocked (runner silent 01:28-03:05 on 2026-11-04). True if a digest is usable."""
    d = Q / "digests" / f"{Path(rel).name}.digest.md"
    try:
        if time.time() - d.stat().st_mtime < DIGEST_REUSE_MIN * 60 and d.stat().st_size > 50:  # 1-byte digests seen 2026-11-11
            return True
    except OSError:
        pass
    p = subprocess.Popen([str(Q / "tools/digest.sh"), rel, "What does a worker need from this file? Key facts, open items, rules and numbers."],
                         cwd=str(Q), stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True, start_new_session=True)
    try:
        _, err = p.communicate(timeout=DIGEST_TIMEOUT)
    except subprocess.TimeoutExpired:
        try:
            os.killpg(p.pid, signal.SIGKILL)
        except Exception:
            pass
        log(f"digest of {rel} timed out")
        try:  # an older digest still beats none, but not a stale one (an 18 h old runner.log digest misled runs)
            return time.time() - d.stat().st_mtime < 6 * 3600
        except OSError:
            return False
    if p.returncode != 0:
        log(f"digest of {rel} failed: {(err or '')[-200:]}")
    return p.returncode == 0


def refresh_scoreboard():
    result = subprocess.run([sys.executable, str(Q / "tools/scoreboard.py")],
                            capture_output=True, text=True, timeout=60)
    if result.returncode:
        raise RuntimeError(result.stderr.strip()[-500:] or f"scoreboard.py exited {result.returncode}")


def artifact_problems(scoreboard_hours=36, log_hours=6):
    problems = []
    try:
        scoreboard_age = time.time() - (Q / "SCOREBOARD.md").stat().st_mtime
    except FileNotFoundError:
        scoreboard_age = float("inf")
    if scoreboard_age > scoreboard_hours * 3600:
        problems.append(("scoreboard", f"SCOREBOARD.md missing or not updated for {scoreboard_hours} h"))
    try:
        source = (Q / "runner.log").stat()
    except FileNotFoundError:
        return problems
    digest = Q / "digests/runner.log.digest.md"
    try:
        snapshot = digest.stat()
        lag = source.st_mtime - snapshot.st_mtime
        problem = (f"digests/runner.log.digest.md was {lag / 3600:.0f} h older than runner.log"
                   if lag > log_hours * 3600 else "")
        if snapshot.st_size <= 50:
            problem = "digests/runner.log.digest.md is empty or incomplete"
    except FileNotFoundError:
        problem = "digests/runner.log.digest.md is missing"
    if problem:
        problems.append(("runner.log", problem))
    return problems


def refresh_runner_artifacts():
    # Start well before the health thresholds, including while model work is paced or usage is unavailable.
    try:
        due = artifact_problems(scoreboard_hours=24, log_hours=1)
    except OSError as exc:
        log(f"artifact freshness check failed: {exc}")
        return
    for artifact, _ in due:
        try:
            if artifact == "scoreboard":
                refresh_scoreboard()
            elif not _digest_one("runner.log"):
                log("runner.log digest refresh failed")
        except (OSError, RuntimeError, subprocess.TimeoutExpired) as exc:
            log(f"{artifact} refresh failed: {exc}")


def with_digests(prompt):
    """Generate digests for the large queue files named in the prompt and add their paths."""
    from concurrent.futures import ThreadPoolExecutor
    refs = big_refs(prompt)
    with ThreadPoolExecutor(max_workers=3) as ex:
        ok = list(ex.map(_digest_one, refs))
    notes = [f"- {rel} is over 5 KB. Read its digest first: digests/{Path(rel).name}.digest.md (read the full file only for exact text the digest does not give)"
             for rel, good in zip(refs, ok) if good]
    return prompt + ("\n\nDigests of large files (made by the runner):\n" + "\n".join(notes) if notes else "")


CTX_FULL_MARK = "full text of everything: logs/system-context.md"


def fable_pick(u, model, effort):
    """2026-11-15 user: use the separate weekly Fable pool as fast as possible. Every runner task goes to Fable while
    that pool is under 98% (no even-pace spreading for it); the 5-hour/weekly pacing still decides when tasks start."""
    if os.path.exists(os.path.expanduser("~/claude-queue/NO-FABLE")):  # user 2026-11-16: "we are done with fable now"
        return model, effort
    f = (u or {}).get("fable")
    if f and f[0] < 98 and u["five"][0] < 95:
        return "fable", effort if effort in ("high", "xhigh", "max") else "high"
    return model, effort


def cap_model(name, model, effort):
    """Routine ops work never needs Opus (CLAUDE.md: opus only for hard reasoning). Oversee/deep dives and lab rounds
    keep the tier the pacing picked. lab/CHANGES.md 2026-11-08."""
    if model == "opus" and context_role(name) in ("ops", "light"):
        return "sonnet", "medium"
    return model, effort


def context_role(tag):
    """Which slice of the user's knowledge a run needs (2026-11-08 cost cut: the full 36 KB went into every session).
    Unknown tags get the full context, so a new task type can never lose the hard rules."""
    t = tag.lower()
    if "oversee" in t:
        return "full"
    if t.startswith("verify"):
        return "verify"
    if "-lab-" in t or t.startswith("lab") or "lab-" in t:
        return "lab"
    if any(k in t for k in ("self-fix", "speedup", "knowledge", "wiki", "sweeps", "system-upgrades")):
        return "ops"
    if any(k in t for k in ("self-review", "memory-upkeep", "discovery")):
        return "light"
    return "full"


CTX_MEMORY = {"lab": ("lab-priority-broken-first.md", "read-all-links-first.md"),
              "ops": ("claude-runner.md", "wire-into-everything.md", "lab-priority-broken-first.md"),
              "light": ("claude-runner.md",)}


def system_context(tag="oversee"):
    """RULES.md + USER-CONTEXT.md + the user's memory files, per role (user, 2026-11-05: forward everything you know;
    2026-11-08: but only what the role needs, the full text stays on disk). Identical memory texts are written once.
    logs/system-context.md always holds the full version; lab/CHANGES.md records the cut."""
    role = context_role(tag)
    rules = (Q / "RULES.md").read_text(errors="ignore")
    ctx = (Q / "USER-CONTEXT.md").read_text(errors="ignore")
    mem, seen = [], set()
    for f in sorted(Path.home().glob(".claude/projects/*/memory/*.md")):
        try:
            txt = f.read_text(errors="ignore")
        except Exception:
            continue
        if f.name != "MEMORY.md" and txt not in seen:
            seen.add(txt)
            mem.append((f.name, txt))
    full = rules + "\n\n" + ctx + "".join(f"\n\n# {n}\n{t}" for n, t in mem)
    (Q / "logs/system-context.md").write_text(full)
    if role == "full":
        return Q / "logs/system-context.md"
    keep = CTX_MEMORY.get(role, ())
    if role == "verify":
        body = (Q / "USER-BRIEF.md").read_text(errors="ignore")
    else:
        body = rules + "\n\n" + (ctx if role in ("lab", "ops") else (Q / "USER-BRIEF.md").read_text(errors="ignore"))
        body += "".join(f"\n\n# {n}\n{t}" for n, t in mem if n in keep)
    body += f"\n\n[This is the {role} slice of the user's standing instructions; the {CTX_FULL_MARK} (read it if a rule seems missing).]\n"
    out = Q / f"logs/system-context-{role}.md"
    out.write_text(body)
    return out


def run_claude(prompt, cwd, model, effort, tag, lane=None, pidfile=None):
    logf =Q / "logs" / f"{datetime.now():%Y%m%d-%H%M%S}-{tag}.jsonl"
    cmd = [CLAUDE, "-p", prompt, "--model", model, "--effort", effort,
           "--dangerously-skip-permissions", "--output-format", "stream-json", "--verbose",
           "--append-system-prompt-file", str(system_context(tag)), "--add-dir", str(Q),
           "--settings", str(Q / "tools/runner-settings.json"),
           # headless Ghidra (bethington/ghidra-mcp) for reverse engineering; see knowledge/reverse-engineering-howto.md
           "--mcp-config", str(Q / "tools/ghidra-mcp.json"),
           # background sub-agents keep spending after the pace hook and the watchdog stop the main run
           "--disallowedTools", "Agent", "Task"]
    # context-mode A/B (tasks/20261109 eval): plugin only for ops+lab runs, arms alternate by a hash of the tag.
    # Switch off: touch tools/context-mode/OFF. Needs node 24 for the plugin's MCP server and hooks.
    ctx_arm = "off"
    if (Q / "tools/context-mode/npm/node_modules/context-mode/server.mjs").exists() and not (Q / "tools/context-mode/OFF").exists() \
            and context_role(tag) in ("ops", "lab") and zlib.crc32(tag.encode()) % 2 == 0:
        cmd += ["--plugin-dir", str(Q / "tools/context-mode/npm/node_modules/context-mode")]
        ctx_arm = "on"
    if model not in ("opus", "fable") and not tag.startswith("verify"):
        # Claude Code advisor tool: the cheap model works, Opus is consulted before a plan locks, when an error repeats
        # and before declaring done (cheap tiers once called real loops "normal"). Opus itself would need Fable.
        cmd += ["--advisor", "opus"]
        model_tag = f"{model}+opus-advisor"
    else:
        model_tag = model
    log(f"run {tag} with {model_tag}/{effort} in {cwd} ctxmode={ctx_arm}")
    final = ""
    try:
        with open(logf, "w") as lf:
            p = subprocess.Popen(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                                 env={**os.environ, "MCP_TIMEOUT": "90000", **({"RUNNER_LANE": lane} if lane else {}), **({"PATH": "/opt/homebrew/opt/node@24/bin:" + os.environ.get("PATH", "")} if ctx_arm == "on" else {})}, start_new_session=True)
            CHILD_PGIDS.add(p.pid)  # own process group: launchd stopping the runner would not reach it otherwise
            if pidfile:
                Path(pidfile).write_text(str(p.pid))  # task_child_alive() after a runner restart
            start = time.time()
            stopped, last_out, hung, result_at = [], [time.time()], [], [0]

            def watchdog():
                # The pace hook only slows each action; this stops a run outright before a window runs out.
                while p.poll() is None:
                    time.sleep(120)
                    # RUN_TIMEOUT used to be checked only when a line arrived, so a run whose output stopped hung
                    # forever (Nov 3: silent 01:13-10:58, ~10 h of a fresh weekly window idle). Enforce it here, plus
                    # a silence limit (tool calls emit a heartbeat every 30 s), and kill the whole process group so
                    # a stuck grandchild cannot keep the stdout pipe open.
                    why = run_hang_reason(time.time(), start, last_out[0], result_at[0])
                    if why and p.poll() is None:
                        hung.append(why)
                        log(f"watchdog: killed {tag} ({why})")
                        try:
                            os.killpg(p.pid, 9)
                        except Exception:
                            p.kill()
                        return
                    if limit_risk() and p.poll() is None:
                        stopped.append(1)
                        p.terminate()
                        u = get_usage(600) or {}
                        log(f"watchdog: stopped {tag} (usage {u.get('five', ['?'])[0]}/{u.get('week', ['?'])[0]}, or unknown and last reading high)")
            threading.Thread(target=watchdog, daemon=True).start()
            for line in p.stdout:
                last_out[0] = time.time()
                lf.write(line)
                try:
                    ev = json.loads(line)
                    if ev.get("type") == "result":
                        final = ev.get("result") or ""
                        result_at[0] = time.time()
                except Exception:
                    pass
                if time.time() - start > RUN_TIMEOUT:
                    p.kill()
                    final += "\n[runner: stopped after timeout]"
                    break
            p.wait()
            CHILD_PGIDS.discard(p.pid)
            if hung and not result_at[0]:
                final += f"\n[runner: killed by watchdog: {hung[0]}]"
            # claude -p exits 1 with no output when startup fails (changelog fix 2026-10); that used to file the task
            # as done with an empty report, losing it. Requeue instead.
            if p.returncode not in (0, None) and not final.strip():
                log(f"claude exited {p.returncode} with no output for {tag}; requeued")
                final = f"[runner: claude exited {p.returncode} with no output]"
                stopped = True
            if stopped:
                final += "\n" + STOPPED_MARK
    except Exception as e:
        final = f"[runner error: {e}]"
    try:
        audit_run(logf, cwd, tag)
    except Exception as e:
        log(f"la audit failed for {tag}: {e}")
    return final, logf


def report(title, model, effort, text, logf):
    with WRITE_LK, open(Q / "REPORT.md", "a") as f:
        fcntl.flock(f, fcntl.LOCK_EX)  # other processes append to REPORT.md too
        f.write(f"\n## {datetime.now():%F %H:%M} — {title} ({model}/{effort})\n\n{text.strip()[:6000]}\n\nLog: {logf}\n")


# ---------- pacing ----------
def plan(state, u):
    """Returns (sleep_seconds, tier) from the budget lines in tools/pace.py."""
    sys.path.insert(0, str(Q / "tools"))
    import pace
    wait, headroom = pace.wait_needed(u, WEEKLY_RESERVE)
    state["headroom"] = round(headroom, 1)
    if wait > 0:
        return wait, None
    tier = 0 if headroom > 10 else 1 if headroom > -15 else 2  # ahead of even pace -> cheaper model, never a pause
    burn, need = week_burn(state, u)
    state["week_burn"], state["week_sustainable"] = round(burn, 2), round(need, 2)
    # The even-pace line alone let the week run at ~1%/h with 0.28%/h sustainable (Oct 31: 77% with 63 h left would
    # hit the 95% stop ~45 h before the reset). Recent burn above the sustainable rate -> cheaper tier, never a pause.
    if burn_mode():
        pass  # burn mode: high weekly burn is the goal, keep the stronger tier
    elif burn > need:
        tier = 2
    elif burn > 0.5 * need:
        tier = max(tier, 1)
    return 0, tier


def week_burn(state, u):
    """(%/h used over the last ~6 h, %/h that reaches WEEK_STOP-2 exactly at the weekly reset)."""
    now = time.time()
    used, reset = u["week"]
    hist = [h for h in state.get("week_hist", []) if now - h[0] < 8 * 3600 and h[1] <= used]
    if not hist or now - hist[-1][0] > 600:
        hist.append([now, used])
    state["week_hist"] = hist
    # Usage is read in whole percent: one 1% tick over 3 h is 0.33%/h, above the ~0.22%/h sustainable at 80%, so a 3 h
    # window forced haiku after every tick (Oct 31 16-18 h: all haiku while the real burn was ~0.13%/h). Prefer >= 6 h.
    old = [h for h in hist if now - h[0] >= 6 * 3600] or [h for h in hist if now - h[0] >= 3 * 3600]
    if old:
        burn = (used - old[-1][1]) / ((now - old[-1][0]) / 3600)
    else:  # no 3 h of samples yet (restart): average over the week so far
        burn = used / max(1.0, (7 * 86400 - max(0.0, (reset or now) - now)) / 3600)
    need = max(0.0, WEEK_STOP - 2 - used) / max(1.0, ((reset or now + 86400) - now) / 3600)
    return burn, need


CONSOLIDATE = """cwd: ~/claude-queue
Memory upkeep (keeps the runner able to learn forever without its notes outgrowing what one run can read).
Follow ~/claude-queue/MEMORY-RULES.md. Steps:
0. knowledge/*.md dumps are IMMUTABLE raw sources (LLM-Wiki design, 2026-11-07): never rewrite, merge, move or delete existing content (appending a dated section is fine).
   Compaction applies to knowledge/wiki/ pages only (keep each under 8 KB: merge duplicate facts, move stale facts to the
   page's Superseded section, keep every (src: ...) link). Run `python3 tools/wiki.py lint` and act on knowledge/wiki/LINT.md.
1. (dumps are not compacted; only their index is rebuilt by tools/build-index.py)
2. Keep knowledge/INDEX.md and knowledge/wiki/index.md (python3 tools/wiki.py reindex) as one line per topic.
3. Compress SOURCES.md to one line per source; move sources marked no/dead and older than 30 days to archive/sources.md.
4. Trim STRATEGY.md to what is still current; archive the rest.
5. Research better ways to store and compress what the runner learns (agent memory systems such as hierarchical
   summaries, MemGPT/Letta-style tiers, local embedding search with Ollama, SQLite full-text search, knowledge graphs).
   If a better method fits here and can be tested, implement it in a small script under ~/claude-queue/tools/, document it
   in MEMORY-RULES.md, and verify it works. Do not delete information outright: archive it.
Report sizes before and after."""


SELF_REVIEW = """cwd: ~/claude-queue
Self-review and self-improvement. Nobody will tell you what to improve next: work it out yourself from the user's goals.
1. Read ~/claude-queue/PROJECTS.md (especially "What the user wants"), RULES.md, MEMORY-RULES.md, STRATEGY.md and runner.py.
2. Measure your own results since the last self-review (REPORT.md, runner.log, logs/*.jsonl, SOURCES.md, knowledge/, done/):
   new sources found per run, knowledge added, fixes actually installed and verified, games covered, repeated or wasted work,
   failures, usage spent per useful result.
3. Find the biggest gaps between what the user wants and what you are achieving, and research on the web how to close them
   (better research methods, tools, automation, testing approaches, agent techniques).
4. Make improvements: queue new tasks and new research directions, update STRATEGY.md, PROJECTS.md (new areas worth
   covering), RULES.md and MEMORY-RULES.md, add tools in ~/claude-queue/tools/. You may improve runner.py itself:
   edit a copy under a UNIQUE name (runner.<topic>.py; parallel lanes and the user's sessions share runner.next.py and overwrote each other on 2026-11-09), check it with `python3 runner.<topic>.py --selftest`, and only if that passes, copy the current
   runner.py to runner.good.py and, after diffing runner.py against your copy's base (another session may have changed it), move your copy to runner.py. The runner reloads itself between tasks and reverts to
   runner.good.py if the new one crashes. Never weaken the safety rules in RULES.md or the usage pacing.
5. Write a short entry in ~/claude-queue/SELF-REVIEW.md: what you measured, what you changed, what to check next time.
Settled, do not reopen (2026-11-21 oversee: a self-review re-asked the user and queued a check task for this):
lab/PAUSE while ~/claude-queue/PROJECT exists is the user's project pause (NEEDS-USER.md, resolved 2026-11-17). Do not ask
the user about it, do not queue tasks that check it, do not remove it; the user says "resume lab" when they want games back."""


SELF_FIX = """cwd: ~/claude-queue
Self-repair. The runner's hourly health check found these problems with its own machinery (not with games):
{problems}
These checks are deliberate: never close one as a "false alarm" or "normal"; if a check is wrong, fix the check in code.
Fix the cause, not the symptom. Read the relevant code (runner.py, tools/*, launchd agents in ~/Library/LaunchAgents/local.claude-*),
reproduce the failure, fix it, then prove the fix works by running the failing step again. For runner.py: edit a uniquely named copy runner.<topic>.py,
check with `python3 -m py_compile runner.<topic>.py` and `python3 runner.<topic>.py --selftest`, then copy runner.py to runner.good.py and
move your copy to runner.py (diff first). Never weaken RULES.md safety rules or usage pacing. If only the user can fix it (a macOS
permission, a login), say exactly what to click in a line starting "Needs the user:". Log what you changed in SELF-REVIEW.md."""


STEAM_CLIENT_BIN = Path.home() / "Library/Application Support/Steam/Steam.AppBundle/Steam/Contents/MacOS/steam_osx"


def steam_up():
    return subprocess.run(["pgrep", "-x", "steam_osx"], capture_output=True).returncode == 0


def lab_window_problems(hours=24):
    """Lab results with presented frames but no tracked game window (game_windows_seen == 0): the guard missed the game,
    it sat on the user's main display, and the screenshots showed the empty Lab Screen (Underworlds 1022310, 2026-11-03:
    'playable at 52 fps' was its Online/Offline dialog; Wine reports the exe as /var/folders/.../winetemp-*/wuo.exe)."""
    cut, bad, good = time.time() - hours * 3600, [], {}
    for f in sorted((Q / "lab").glob("*/result-*.json"), key=lambda f: f.name, reverse=True):
        try:
            if f.stat().st_mtime < cut:
                continue
            d = json.loads(f.read_text())
        except Exception:
            continue
        if d.get("game_windows_seen"):
            good[d.get("appid")] = True  # a later (newest-first) run tracked the window: older misses are fixed
        elif d.get("fps_samples") and d.get("game_windows_seen") == 0 and not good.get(d.get("appid")):
            bad.append(f"{d.get('appid')}@{d.get('when')}")
    return [f"lab: {len(bad)} run(s) presented frames but the coexist guard tracked no game window ({', '.join(sorted(bad)[-3:])}); "
            "fix isLab() in tools/coexist/labguard.js for this game's process path"] if bad else []


def lab_slot_problems(minutes=45, lab=None, now=None, log_path=None):
    """The active lab game has no lab/deep/nonui task queued or running and no runner.log lab line for `minutes`: the
    slot is idle while work exists (2026-11-03: status "launches" fell out of maybe_lab's re-queue branch for 45+ min)."""
    try:
        lab = lab if lab is not None else json.loads((Q / "lab/state.json").read_text())
    except Exception:
        return []
    act, now = lab.get("active"), now or time.time()
    if not act or lab.get("games", {}).get(act, {}).get("status") == "downloading":
        return []
    if any(list((Q / d).glob(f"*-{act}*.md")) for d in ("tasks", "running")):
        return []
    try:
        last = max(f.stat().st_mtime for f in (Q / "done").glob(f"*{act}*.md"))
    except ValueError:
        last = 0
    # A task moved into done/ keeps its queue-time mtime (2026-11-04: the 07:12 deep dive finished ~07:56 but looked 07:12,
    # so the 08:10 check reported 58 min idle for a slot that had been busy 14 min). runner.log's latest line for the game counts too.
    try:
        for l in reversed((Path(log_path) if log_path else Q / "runner.log").read_text(errors="ignore").splitlines()[-2000:]):
            if act in l:
                last = max(last, datetime.strptime(l[:19], "%Y-%m-%d %H:%M:%S").timestamp())
                break
    except (OSError, ValueError):
        pass
    if now - last < minutes * 60:
        return []
    try:  # maybe_lab refreshes this each pass while can-run refuses (Mac busy); a gate that lasts over 3 h is still a fault
        blk = Q / "lab/run-blocked.txt"
        if 0 <= now - blk.stat().st_mtime < 20 * 60 and now - last < 3 * 3600:  # 0 <=: a selftest 'now' in the past
            return []
    except OSError:
        pass
    st = lab["games"][act].get("status")
    return [f"lab slot idle: active game {act} (status {st}) has had no task queued or running for "
            f"{(now - last) / 60:.0f} min; maybe_lab must re-queue it"]


def lab_click_deferral_problems(lab_dir=None, n=3):
    """A game with lab/<appid>/ingame-clicks whose last n runs (after the file was written) made no click: the click is
    being deferred every time (2026-11-03: user_present() read a phantom-HID idle of 0 all day; nothing flagged it)."""
    probs = []
    lab_dir = lab_dir or (Q / "lab")
    for f in lab_dir.glob("*/ingame-clicks"):
        res = sorted(r for r in f.parent.glob("result-*.json") if r.stat().st_mtime > f.stat().st_mtime)[-n:]
        if len(res) < n:
            continue
        try:
            rs = [json.loads(r.read_text()) for r in res]
        except Exception:
            continue
        if not any(r.get("ingame_clicks") for r in rs):
            why = rs[-1].get("ingame_deferred") or "no ingame_deferred recorded"
            probs.append(f"lab {f.parent.name}: ingame-clicks made no click in the last {n} runs (last: {why}); "
                         "check game-lab.py user_present()/idle_seconds() and the guard's lab_window_ids")
    return probs


def lab_menu_walk_problems(lab_dir=None, n=3, since=None):
    """A game whose ingame-clicks path keeps growing by hand while its last n runs made no live (gclick) click: the lab is
    learning one menu screen per run, ~40 min each (2026-11-03: Underworlds took 6 runs, 5 h, to reach the bot picker)."""
    probs, since = [], since if since is not None else LIVE_CLICK_T
    lab_dir = lab_dir or (Q / "lab")
    for f in lab_dir.glob("*/ingame-clicks"):
        res = sorted(r for r in f.parent.glob("result-*.json") if r.stat().st_mtime > since)[-n:]
        if len(res) < n or f.stat().st_mtime < res[0].stat().st_mtime:
            continue
        try:
            rs = [json.loads(r.read_text()) for r in res]
        except Exception:
            continue
        if not any(c.get("live") for r in rs for c in (r.get("ingame_clicks") or [])):
            probs.append(f"lab {f.parent.name}: menu path edited by hand across {n} runs with no live click; walk menus in one "
                         "run (background `game-lab.py run`, then `gclick ... --shot`), see the lab prompt")
    return probs


LIVE_CLICK_T = 1793759890  # gclick added; older runs could not use it


CAPTION_T = 1793760367  # caption job deployed; the older backlog is captioned newest-first, not flagged


def _wine_comm_running():
    """NotProton/lab Wine server running? Executable paths only (ps comm): pgrep -f also matched processes whose
    arguments merely mention "wineserver" (swarm/llm prompts), 2026-11-13."""
    comms = subprocess.run(["ps", "-axo", "comm="], capture_output=True, text=True).stdout.splitlines()
    return any(re.search(r"(^|/)wineserver(-x86|-arm64)?$|notproton/runners/[^ ]*wineserver", c.strip()) for c in comms)


def shot_caption_problems(lab_dir=None, lag=7200, since=None):
    """Shots of the active game older than `lag` (and < 24 h) with no line in SHOTS.md while no game runs: the local
    worker's qwen3-vl caption job (tools/local-worker.py caption_one_shot) has stopped, so lab runs pay Claude for images."""
    lab_dir, since = lab_dir or (Q / "lab"), CAPTION_T if since is None else since
    try:
        appid = json.loads((lab_dir / "state.json").read_text()).get("active")
    except Exception:
        return []
    if not appid or _wine_comm_running():
        return []
    d = lab_dir / str(appid)
    # 2026-11-10 oversee: between sweep variants no Wine runs but the local AI is deliberately off (game-lab
    # pause_local_ai), so captions lag by design during an evening of sweeps; that queued a needless self-fix.
    if (lab_dir / ".local-ai-paused").exists():
        return []
    try:
        os.kill(int((d / ".sweep.lock").read_text().strip()), 0)
        return []
    except (OSError, ValueError):
        pass
    done = (d / "SHOTS.md").read_text() if (d / "SHOTS.md").exists() else ""
    now = time.time()
    old = [f for f in d.glob("shot-*.png") if lag < now - f.stat().st_mtime < 86400 and f.name not in done
           and f.stat().st_mtime > since]
    return [f"lab {appid}: {len(old)} screenshot(s) older than {lag // 3600} h not captioned in SHOTS.md; check "
            "local.claude-localworker (lab/.local-worker.json) and ollama qwen3-vl:8b"] if old else []


def selftest_problems(state, now=None):
    """runner.py --selftest fails (checked at most hourly). Every self-fix swap is gated on it, and on 2026-11-04 a
    time-dependent assertion made it (and 21 suite tests) fail unnoticed whenever lab/run-blocked.txt was fresh."""
    if "--selftest" in sys.argv or os.environ.get("RUNNER_SELFTEST_CHILD"):
        return []  # the selftest calls health_problems: without this guard each selftest spawned another (fork bomb, 2026-11-04)
    now = now or time.time()
    if now - state.get("selftest_at", 0) < 3600:
        return state.get("selftest_probs", [])
    state["selftest_at"] = now
    try:
        r = subprocess.run([sys.executable, str(Path(__file__).resolve()), "--selftest"], capture_output=True, text=True, timeout=120,
                           env={**os.environ, "RUNNER_SELFTEST_CHILD": "1"})
        tail = (r.stdout + r.stderr).strip().splitlines()[-1:] or [""]
        state["selftest_probs"] = [] if r.returncode == 0 else [f"runner.py --selftest fails: {tail[0][:160]}"]
    except Exception as e:
        state["selftest_probs"] = [f"runner.py --selftest did not finish: {e}"]
    return state["selftest_probs"]


def _etime_s(e):
    """Seconds from ps etime ([[dd-]hh:]mm:ss); macOS ps has no etimes."""
    d, _, t = e.rpartition("-")
    p = [int(x) for x in t.split(":")]
    while len(p) < 3:
        p.insert(0, 0)
    return (int(d) if d else 0) * 86400 + p[0] * 3600 + p[1] * 60 + p[2]


def health_problems(state):
    """Cheap checks on the runner's own logs and lab; returns a list of problem descriptions."""
    probs = []
    probs += selftest_problems(state)
    # 2026-11-17 oversee: real tasks waited on future stamps while discovery ran 13x in 90 min. task_not_yet_due() now
    # runs them; flag any discovery run started while a non-reminder task was waiting on a future stamp.
    try:
        _cut = time.time() - 2 * 3600
        _disc = [f for f in (Q / "logs").glob("2*-discovery.jsonl") if f.stat().st_mtime > _cut]
        _wait = [t.name for t in (Q / "tasks").glob("*.md") if task_not_yet_due(t.name) and not WILD_RE.search(t.name)
                 and not REMINDER_RE.search(t.name + " " + t.read_text(errors="ignore")[:800])]
        if len(_disc) >= 6 and _wait:
            probs.append(f"{len(_disc)} discovery runs in 2 h while {len(_wait)} tasks wait on a future stamp (e.g. {_wait[0]}): "
                         "fix task_not_yet_due()/REMINDER_RE")
    except Exception:
        pass
    # 2026-11-15 oversee: self-requeuing chains looped every 1-3 min at 3 turns each. noop_chain_holds() now holds such a
    # chain; more than 8 no-work runs (<= NOOP_TURNS turns) in 3 h means a chain slips past it.
    try:
        _cut = time.time() - 3 * 3600
        _nw = [f.name for f in (Q / "logs").glob("2*.jsonl") if f.stat().st_mtime > _cut and "oversee" not in f.name
               and (_run_turns(f) or (99, 0))[0] <= NOOP_TURNS]
        if len(_nw) > 8:
            probs.append(f"{len(_nw)} Claude runs in 3 h ended within {NOOP_TURNS} turns (no work done), e.g. {sorted(_nw)[-1]}: "
                         "a task chain loops on the same stop; fix its stop rule or noop_chain_holds()")
    except Exception:
        pass
    # 2026-11-15 oversee: the agy lane now works in git worktrees (agy/<task>); a dirty main tree in agy-owned paths for
    # >2 h means a task still edits the shared tree (worktree failed or header worktree: false) and blocks Claude chains.
    try:
        _repo = Path.home() / "src/triptych"; _sf = Q / "logs/agy-dirty-since.json"
        _st = subprocess.run(["git", "-C", str(_repo), "status", "--porcelain", "--", "engines/macapps", "engines/android", "engines/winvm"],
                             capture_output=True, text=True, timeout=30).stdout.strip()
        # 2026-11-16 self-repair: with no agy task running, dirt in engines/winvm is the project chat's own work, not the lane's
        if not _st or not any((Q / "tasks-agy/running").glob("*.md")): _sf.unlink(missing_ok=True)
        else:
            _t0 = json.loads(_sf.read_text())["t"] if _sf.exists() else time.time()
            if not _sf.exists(): _sf.write_text(json.dumps({"t": _t0}))
            if time.time() - _t0 > 2 * 3600:
                probs.append(f"~/src/triptych main tree has had uncommitted changes in agy-owned paths for {(time.time()-_t0)/3600:.1f} h "
                             "(agy lane should use worktrees: tools/agy-lane.py; salvage into a branch)")
    except Exception:
        pass
    # 2026-11-16 oversee: the agy lane requeued a no-op task 23 times in 10 min (it refused its own dirty worktree each
    # time). agy-lane.py now holds such tasks in tasks-agy/held/ after 3 short runs; a held task, or one task finishing
    # 5+ times in 15 min, needs a look.
    try:
        _held = sorted(f.name for f in (Q / "tasks-agy/held").glob("*.md"))
        if _held:
            probs.append(f"agy task(s) held after repeated no-op runs: {', '.join(_held[:3])} (tasks-agy/held/: fix the task or its worktree, move it back)")
        _al = Q / "logs/agy-lane.log"
        if _al.exists():
            _cut = time.time() - 900; _cnt = {}; _waits = {}
            for l in _al.read_text(errors="ignore").splitlines()[-400:]:
                m = re.match(r"(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d) (done|wait) (\S+) ", l)
                if m and time.mktime(time.strptime(m.group(1), "%Y-%m-%d %H:%M:%S")) > _cut:
                    d = _cnt if m.group(2) == "done" else _waits
                    d[m.group(3)] = d.get(m.group(3), 0) + 1
            # 2026-11-20 oversee: a cooldown (rc 75) task was retried every 20 s for hours; one wait per 10 min is normal
            _spin = [k for k, v in _waits.items() if v >= 5]
            if _spin:
                probs.append(f"agy task {_spin[0]} hit quota cooldown {_waits[_spin[0]]} times in 15 min: retry spin (tools/agy-lane.py not-before wait failed)")
            _loop = [k for k, v in _cnt.items() if v >= 5]
            if _loop:
                probs.append(f"agy task {_loop[0]} finished {_cnt[_loop[0]]} times in 15 min: requeue loop (tools/agy-lane.py short-run breaker failed)")
    except Exception:
        pass
    # 2026-11-12 oversee: a lab nxm test left Vortex (key=labtest) running 7 h in the Everything bottle; local-worker
    # kill_orphans stops it after 60 min when no lab game runs. Still alive after 3 h means that cleanup is broken.
    try:
        _ps = subprocess.run(["ps", "-A", "-o", "etime=,command="], capture_output=True, text=True, timeout=10).stdout
        _lt = [l for l in _ps.splitlines() if "Vortex.exe" in l and "key=labtest" in l and _etime_s(l.split()[0]) > 3 * 3600]
        if _lt:
            probs.append(f"lab test Vortex (key=labtest) running > 3 h ({len(_lt)} process): local-worker kill_orphans cleanup failed")
    except Exception:
        pass
    # 2026-11-12 oversee: 7 auto env sweeps were queued for GoW (2322010), which never launched; queue_sweep now refuses
    # games without a launched run. A queued sweep for such a game means a path bypasses that gate.
    try:
        for _q in (Q / "lab").glob("*/sweeps/*.json.queue"):
            _d = _q.parent.parent
            if not any((json.loads(_f.read_text()).get("fps_samples") or json.loads(_f.read_text()).get("wine_started"))
                       for _f in _d.glob("result-*.json")):
                probs.append(f"sweep {_q.name} queued for {_d.name}, which never launched in a lab run (queue_sweep gate bypassed)")
                break
    except Exception:
        pass
    # LLM-wiki (user, 2026-11-07): knowledge/wiki/index.md must exist and the daily lint must keep running
    try:
        _wi, _wl = Q / "knowledge/wiki/index.md", Q / "knowledge/wiki/LINT.md"
        if not _wi.exists():
            probs.append("knowledge/wiki/index.md missing: run python3 tools/wiki.py seed all")
        elif not _wl.exists() or time.time() - _wl.stat().st_mtime > 26 * 3600:
            probs.append("knowledge/wiki/LINT.md older than 26 h: the daily wiki lint (local-worker side_jobs) is not running")
        # 2026-11-11: REVIEW.md never drained; wiki.py lint (park_review) now moves unverified items >2 days to REVIEW-done.md
        _cut = time.strftime("%Y-%m-%d", time.localtime(time.time() - 3 * 86400))
        _rv = Q / "knowledge/wiki/REVIEW.md"
        _old = [l for l in (_rv.read_text().splitlines() if _rv.exists() else [])
                if re.match(r"- \[(\d{4}-\d{2}-\d{2})\]", l) and re.match(r"- \[(\d{4}-\d{2}-\d{2})\]", l).group(1) < _cut]
        if _old:
            probs.append("wiki REVIEW.md has %d items older than 3 days: python3 tools/wiki.py lint should park them (park_review); fix the consumer" % len(_old))
    except Exception:
        pass
    try:  # 2026-11-12: KCD2 sat 7 h on its in-game EULA (every scripted press deferred) and nothing flagged it
        _act = json.loads((Q / "lab/state.json").read_text()).get("active")
        _rs = sorted((Q / "lab" / str(_act)).glob("result-*.json")) if _act else []
        if _rs and json.loads(_rs[-1].read_text()).get("ingame_deferred") and time.time() - _rs[-1].stat().st_mtime > 8 * 3600:
            probs.append("active game %s: newest run (%s, >8 h old) still deferred its start-screen presses %s; "
                         "local-worker start_screen_retry should have rerun it (lab/%s/start-screen-retry.log, "
                         "window-diag-*.json)" % (_act, _rs[-1].name,
                                                  json.loads(_rs[-1].read_text()).get("ingame_deferred"), _act))
    except Exception:
        pass
    # 2026-11-11 oversee: three user -rush- tasks (DD2 FSR3, Vortex, DD2 close-out) ended "Not done" on haiku and the
    # lab moved on against the user's order. A half-done rush task with no rush follow-up queued is a problem.
    try:
        _rep = (Q / "REPORT.md").read_text(errors="ignore")
        _open = list((Q / "tasks").glob("*-rush-*.md")) + list((Q / "running").glob("*-rush-*.md"))
        for _f in (Q / "done").glob("*-rush-*.md"):
            if time.time() - _f.stat().st_mtime > 24 * 3600 or _open:
                continue
            _m = re.search(r"^## [^\n]*" + re.escape(_f.stem) + r"[^\n]*\n(.*?)(?=^## |\Z)", _rep, re.S | re.M)
            if _m and re.search(r"\*\*Not done|not finished|NOT MEASURED|is not finished|not done:", _m.group(1), re.I):
                probs.append(f"rush task {_f.stem} ended half done and no -rush- follow-up is queued: queue the rest as a rush task")
                break
    except Exception:
        pass
    # NotProton/CrossOver update survival (user, 2026-11-06): broken Mullion runner/tool symlinks or a mullion runner older than the fex one
    try:
        _r = subprocess.run([sys.executable, str(Q / "tools/notproton-overlay.py"), "--check"], capture_output=True, text=True, timeout=60)
        if _r.returncode:
            probs.append("NotProton overlay drift: " + "; ".join(l[9:] for l in _r.stdout.splitlines() if l.startswith("PROBLEM:"))[:400] + " (local-worker and game-lab run tools/notproton-overlay.py --apply; a failure persisting means it cannot re-apply)")
    except Exception:
        pass
    # unattended sweeps (user, 2026-11-07): a game in tuning must get a sweep at least every 24 h. Skipped while ANY pause file
    # exists (a self-fix must never "fix" this by unpausing the lab, same trap as the 98/98 revert).
    try:
        if not (Q / "PAUSE").exists() and not (Q / "lab/PAUSE").exists():
            for _k in lab_focus_ids():
                _sw, _ls = Q / "lab" / str(_k) / "sweeps", Q / "lab" / str(_k) / ".last-sweep"
                if _sw.exists() and any(_sw.glob("*.json")) and (Q / "lab/AWAY").exists():
                    _age = (time.time() - _ls.stat().st_mtime) / 3600 if _ls.exists() else 999
                    if _age > 24:
                        probs.append(f"no sweep ran in 24 h while game {_k} is in tuning (last: {_age:.0f} h ago): queue one with `touch lab/{_k}/sweeps/<matrix>.json.queue`, check tools/local-worker.py sweep trigger, `tools/sweep.py {_k} <matrix>`")
    except Exception:
        pass
    # 2026-11-10 oversee: DD2's H2 matrix (priority 2, the deep dive's next step) sat 9 h never queued while auto env sweeps
    # ran. local-worker auto-queues such matrices after 1 h; still not started after 6 h = the trigger or the slot is stuck.
    try:
        for _m in (Q / "lab").glob("*/sweeps/*.json"):
            try:
                _pr = int(json.loads(_m.read_text()).get("priority", 5))
            except Exception:
                continue
            if _pr < 5 and not Path(str(_m) + ".ran").exists() and time.time() - _m.stat().st_mtime > 6 * 3600:
                probs.append(f"priority-{_pr} sweep matrix {_m.parent.parent.name}/sweeps/{_m.name} written {(time.time() - _m.stat().st_mtime) / 3600:.0f} h ago never started (no .ran): check local-worker auto_queue_priority_matrices / run_queued_sweep and what holds the lab slot")
    except Exception:
        pass
    # sweeps that run but measure nothing (2026-11-08: 4 DD2 sweeps in a row, 0 ranked rows; 3 stalled on Steam's
    # "logged in on another computer" dialog, 2 aborted on the save guard). A sweep that never ranks is idle game time.
    try:
        for _k in lab_focus_ids():
            _rep = sorted((Q / "lab" / str(_k)).glob("SWEEP-2*.md"), key=lambda f: f.stat().st_mtime)[-3:]
            if len(_rep) == 3 and all(not re.search(r"^\|\s*1\s*\|", f.read_text(errors="ignore"), re.M) for f in _rep):
                _why = re.findall(r"\| (?:failed|aborted-safe|steam-busy|error) \| \w+ \| ([^|]{0,70})", _rep[-1].read_text(errors="ignore"))
                probs.append(f"last 3 sweeps of {_k} ranked no variant ({', '.join(f.name for f in _rep)}); newest: {'; '.join(_why[:3])}. "
                             "OCR lab/<id>/sweep-shot.png, fix lab/<id>/sweep-flow.json or the cause, run tools/sweep.py --selftest")
    except Exception:
        pass
    # Steam "already playing X on another computer" (game-lab.py/sweep.py marker). Usually the user really is playing
    # elsewhere (correct to wait), but forum reports show the lock can go stale; past 6 h it goes to the user once.
    try:
        _m = json.loads((Q / "lab/.steam-in-use-elsewhere").read_text())
        if time.time() - _m.get("t", 0) < 3 * 2700 and time.time() - _m.get("first_seen", time.time()) > 6 * 3600:
            probs.append(f"Steam says the account is in-game on another computer ({_m.get('other_game')}) for "
                         f"{(time.time() - _m['first_seen']) / 3600:.0f} h: every lab launch waits. Never press Continue; "
                         "if NEEDS-USER.md has no item for it, add one (quit that game / wake the other device, or a stale lock)")
    except Exception:
        pass
    # supervisor audit starved (2026-11-07: queued 11-05 20:55, ran 11-07 08:29)
    _aud = [f for f in (Q / "tasks").glob("*-oversee.md") if "-deep-" not in f.name]
    if _aud and time.time() - min(f.stat().st_mtime for f in _aud) > AUDIT_OVERDUE + 3 * 3600:
        probs.append(f"supervisor audit {_aud[0].name} queued > 9 h ago and still not run; check task_rank/pace gate")
    # a pinned game must never sit on blocked-user for anything but a real sign-in (DD2, 2026-11-07: dev-tools prompt)
    try:
        _lab = json.loads((Q / "lab/state.json").read_text())
        for k in lab_focus_ids():
            g = _lab.get("games", {}).get(k) or {}
            mk = Q / "lab" / k / "NEEDS-USER"
            if g.get("status") == "blocked-user" and not (mk.exists() and user_only_text(mk.read_text(errors="ignore"))):
                probs.append(f"pinned game {k} is blocked-user without a real sign-in reason; lab_focus_guard must undo it")
    except Exception:
        pass
    # daily public snapshot (tools/export-public.py via local-worker): a failed leak scan or push, or none for 2 days
    try:
        pub = json.loads((Q / "lab/.publish.json").read_text())
        if pub.get("rc") or time.time() - pub.get("t", 0) > 2 * 86400:
            probs.append(f"public GitHub snapshot not pushed (rc {pub.get('rc')}): {str(pub.get('out'))[-160:]}; fix the "
                         "scrub in tools/export-public.py, never hand-edit ~/game-lab-public")
    except Exception:
        pass
    # 2026-11-15 oversee: OpenRouter's X-RateLimit-Reset is epoch milliseconds; freellmpool read it as seconds and
    # opened the circuit until year ~58000, so OpenRouter was silently off for 44 h. Local patch in the uv tool dir
    # (client.py + route_health.py, *.bak-msreset); a freellmpool upgrade drops it, so check patch + absurd circuits.
    try:
        _fd = Path.home() / ".local/share/uv/tools/freellmpool/lib/python3.12/site-packages/freellmpool"
        if (_fd / "client.py").exists() and "epoch MILLISECONDS" not in (_fd / "client.py").read_text(errors="ignore"):
            probs.append("freellmpool ms-reset patch missing (upgrade?): re-apply from client.py.bak-msreset notes in "
                         "knowledge/freellm-openrouter-ms-reset-nov15.md")
        _rh = json.loads((Path.home() / ".config/freellmpool/route_health.json").read_text())
        _bad = [k for k, v in _rh.get("routes", {}).items()
                if isinstance(v, dict) and v.get("open_until", 0) > time.time() + 2 * 86400]
        if _bad:
            probs.append(f"freellm circuits open > 2 days (bad reset units?): {_bad[:5]}; reset them in "
                         "~/.config/freellmpool/route_health.json with the proxy stopped")
    except Exception:
        pass
    # 2026-11-21 oversee: the per-message assist hook asked all ~126 models (half of them behind open circuits, 410 Gone or
    # 402) and retried each for 10 min, burning keyed daily quotas (OpenRouter 50/day, Cohere trial). fanout.py now caps
    # asks per provider and skips dead/open routes; catch a regression and a hook that again mostly hits dead routes.
    try:
        _fo = (Q / "tools/fanout.py").read_text(errors="ignore")
        if "ASK_PER_PROVIDER" not in _fo or "def circuit_open" not in _fo:
            probs.append("tools/fanout.py lost its ask quota guard (ASK_PER_PROVIDER / circuit_open): restore from "
                         "backups/fanout.py.bak-circuit-1121 notes, see tests/fanout-quota-guard-test.sh")
        _ad = sorted((Path.home() / ".config/freellm/assist").glob("2*"))[-3:]
        _js = [json.loads(f.read_text()) for d in _ad if time.time() - d.stat().st_mtime > 900 for f in d.glob("all__*.json")]
        _dead = [r for r in _js if not r.get("ok") and any(c in str(r.get("error")) for c in ("502", "410", "402"))]
        if len(_js) >= 20 and len(_dead) > len(_js) / 2:
            probs.append(f"assist hook: {len(_dead)} of {len(_js)} asks in the last 3 messages hit dead/open routes "
                         "(502/410/402): fix model selection in tools/fanout.py models()/circuit_open()")
    except Exception:
        pass
    # la-cloud needs a tool-calling provider in the freellm proxy: the "agent" route returns 503 no_providers until
    # `freellmpool conformance run --features chat,tools` has verified one (2026-11-06); re-probe once, else report
    # 2026-11-08: the selftest calls health_problems() several times; this live probe waits up to 60 s per call (the proxy
    # hangs instead of 503ing) and then runs a 900 s conformance sweep, so --selftest blew its 120 s limit. The probe
    # only runs in the real hourly check, never inside --selftest.
    try:
        import urllib.request as _ur

        def _agent_route_ok(model="agent"):
            body = json.dumps({"model": model, "max_tokens": 8, "messages": [{"role": "user", "content": "hi"}],
                               "tools": [{"type": "function", "function": {"name": "f", "description": "d",
                                          "parameters": {"type": "object", "properties": {}}}}]}).encode()
            rq = _ur.Request("http://127.0.0.1:8765/v1/chat/completions", body, {"content-type": "application/json"})
            try:
                _ur.urlopen(rq, timeout=60).read()
                return True, ""
            except Exception as e:
                msg = getattr(e, "read", lambda: b"")().decode("utf-8", "replace") or str(e)
                return False, msg[:160]
        if "--selftest" in sys.argv or os.environ.get("RUNNER_SELFTEST_CHILD"):
            raise StopIteration  # no network probe inside the selftest
        ok, msg = _agent_route_ok()

        def _fallback_ok():
            # 2026-11-15 oversee: la-cloud now defaults to a model from cloud-agent-models.json (tool calls verified
            # hourly by swarm.py) when LA_MODEL is unset, so it lives as long as one of those answers
            try:
                _cm = json.loads((Q / "lab/swarm-self/cloud-agent-models.json").read_text())
                # 2026-11-16: no age limit; each model is probed live below, a stale list (41 h, swarm idle) must not
                # disable the fallback
                # 2026-11-20 self-repair: probe models whose freellm circuit is closed first (same rule as la-cloud);
                # probing open-circuit ovh models first failed every time and reported la-cloud dead
                _rh = json.loads((Path.home() / ".config/freellmpool/route_health.json").read_text()).get("routes", {})

                def _open(m):
                    _r = _rh.get(m) or _rh.get(m.split("/", 1)[0] + "/*") or {}
                    return _r.get("state") == "open" and (_r.get("open_until") or 0) > time.time()
                for _m in sorted(_cm.get("ok", []), key=_open)[:5]:
                    if _agent_route_ok(_m)[0]:
                        return True
            except Exception:
                pass
            return False
        # 2026-11-20 oversee: try the models la-cloud really uses first. The proxy restart + 40-target conformance burst
        # below ran every hour while ovh/kilo (the only 'agent' route members) were rate-limited, and kept them so.
        if not ok:
            ok = _fallback_ok()
        if not ok and ("no_providers" in msg or "all_providers_exhausted" in msg or "circuit open" in msg):
            # 2026-11-11: the proxy keeps circuit state in memory; providers that already recovered in route_health.json
            # still show "persistent circuit open" until the proxy restarts. Restart it first, then re-probe.
            subprocess.run(["launchctl", "kickstart", "-k", f"gui/{os.getuid()}/local.claude-freellm"], capture_output=True, timeout=60)
            time.sleep(8)
            ok, msg = _agent_route_ok()
            ok = ok or _fallback_ok()
        if not ok and ("no_providers" in msg or "all_providers_exhausted" in msg or "circuit open" in msg):
            # 2026-11-07: the old 12-target probe only reached rate-limited Llama; probe every keyless provider's models
            subprocess.run(["~/.local/bin/freellmpool", "conformance", "run", "--features",
                            "chat,tools", "--providers", "ovh,kilo,pollinations,llm7", "--all-models", "--max-targets", "40",
                            "--timeout", "40"], capture_output=True, timeout=900)
            ok, msg = _agent_route_ok()
            ok = ok or _fallback_ok()
        if not ok:
            probs.append(f"la-cloud is dead: freellm proxy 'agent' route with tools fails ({msg}); run `freellmpool "
                         "conformance run --features chat,tools --providers ovh,kilo` and check ~/.config/freellm/dead.json")
    except Exception:
        pass
    # 2026-11-08: web search engines block this Mac, so agents got no search results for hours and the hunt wrote
    # nothing; swarm.search_block() records how many results each search returned
    try:
        _so = json.loads((Q / "lab/swarm-self/search-ok.json").read_text())
        if _so.get("n", 1) == 0 or time.time() - _so.get("t", 0) > 6 * 3600:
            probs.append(f"swarm web search returned {_so.get('n')} results (last '{_so.get('q', '')[:60]}', "
                         f"{(time.time() - _so.get('t', 0)) / 3600:.1f} h ago): fix tools/swarm.py search_results()")
    except Exception:
        pass
    # free-model swarm (tools/swarm.py, run by the local worker) must keep up with the active game
    try:
        _act =json.loads((Q / "lab/state.json").read_text()).get("active")
        _sw = Q / "lab" / str(_act) / "SWARM.md"
        if _act and not (Q / "lab/PAUSE").exists() and (Q / "lab" / str(_act)).exists() \
                and (not _sw.exists() or time.time() - _sw.stat().st_mtime > 12 * 3600):
            probs.append(f"free-model swarm has not run on active game {_act} for 12 h (tools/swarm.py via local-worker)")
    except Exception:
        pass
    # 2026-11-13 oversee: GoW Ragnarok (active) had no launch attempt for 14 h: lab runs read a rule as blocking and its
    # rerun task ranked behind findings stacks. Any active game with no result/sweep/baseline in 12 h is a stall.
    try:
        _act = json.loads((Q / "lab/state.json").read_text()).get("active")
        _d = Q / "lab" / str(_act)
        if _act and _d.exists() and not (Q / "lab/PAUSE").exists() and not (Q / "PAUSE").exists():
            _ts = [f.stat().st_mtime for pat in ("result-*.json", "SWEEP-*.md", "baseline.out") for f in _d.glob(pat)]
            _age = (time.time() - max(_ts)) / 3600 if _ts else 1e9
            if _age > 12 and time.time() - (_d / "APPROACHES.md").stat().st_mtime < 7 * 86400:
                probs.append(f"active lab game {_act} has no run attempt (result/sweep/baseline) for "
                             f"{min(_age, 999):.0f} h: check lane G order and why lab runs skip the launch")
    except Exception:
        pass
    # self-improvement swarm (inbox/SWARM-SELF.md) must keep producing: 2026-11-07 it was silent 29 h because every
    # swarm job used the local GPU model and was skipped while a game ran (now la-cloud then)
    try:
        # supervisor 2026-11-07: the real cause of a 40 h gap was swarm._next_self() only picking topics older than
        # 3 days, and this check was skipped under lab/PAUSE, the very mode where self-research must keep running.
        # Check the swarm's own round clock (a 'nothing useful' round does not touch SWARM-SELF.md).
        _st = json.loads((Q / "lab/swarm-self/state.json").read_text()) if (Q / "lab/swarm-self/state.json").exists() else {}
        if not (Q / "PAUSE").exists() and time.time() - _st.get("last", 0) > 10 * 3600:
            probs.append("swarm self-research has not run a round for 10 h (lab/swarm-self/state.json 'last'; "
                         "tools/swarm.py _next_self, local-worker paused branch, heartbeat lab/.local-worker.json)")
    except Exception:
        pass
    # user's pinned games (lab/FOCUS) must hold the lab slot until they work (user, 2026-11-05: DD2 was blocked and
    # uninstalled while pinned and no check or supervisor noticed)
    try:
        lab = json.loads((Q / "lab/state.json").read_text())
        for k in lab_focus_ids():
            g = lab.get("games", {}).get(k)
            if g and not (Q / "lab/PAUSE").exists() and lab.get("active") != k \
                    and not str(g.get("status", "")).startswith("retry"):
                probs.append(f"pinned game {k} ({g.get('name')}) is '{g.get('status')}' and not the active lab game: "
                             "the user's top priority must hold the slot until it works")
    except Exception:
        pass
    # Claude Code plans to make --bare (no user hooks/MCP/CLAUDE.md) the default for -p: if tasks ran in the last 6 h but
    # the per-message free-model hook left no output, runner sessions have silently lost their hooks
    try:
        assist = max((d.stat().st_mtime for d in (Path.home() / ".config/freellm/assist").iterdir()), default=0)
        if time.time() - state.get("last_task_end", 0) < 6 * 3600 and time.time() - assist > 6 * 3600 \
                and not (Path.home() / ".config/freellm/assist.off").exists():
            probs.append("runner sessions ran but the free-model hook (tools/freellm-assist.py) produced nothing for 6 h: "
                         "hooks may not be loading in -p (e.g. a --bare default); pass them via tools/runner-settings.json")
    except Exception:
        pass
    # free cloud models (tools/llm.py, fanout.py, the per-message hook) all go through this proxy
    # 2026-11-19: the proxy stalls 8-10 s now and then under load (measured), so one 5 s probe raised false "down"
    # alarms and queued self-fix runs; it counts as down only when 3 tries 3 s apart all fail
    _perr = None
    for _try in range(3):
        try:
            urllib.request.urlopen("http://127.0.0.1:8765/v1/models", timeout=12).read()
            _perr = None
            break
        except Exception as e:
            _perr = e
            if "--selftest" in sys.argv:
                break
            time.sleep(3)
    if _perr is not None:
        probs.append(f"free-model proxy local.claude-freellm is down ({_perr}, 3 tries); restart: launchctl kickstart -k gui/$(id -u)/local.claude-freellm")
    cutoff = (datetime.now() - timedelta(hours=1)).strftime("%Y-%m-%d %H:%M")
    try:
        lines = (Q / "runner.log").read_text(errors="ignore").splitlines()[-3000:]
    except Exception:
        lines = []
    # 2026-11-12: untimestamped lines (tracebacks, "la-cloud and la failed") compared greater than any date and were
    # counted as "last hour" forever; they now inherit the timestamp of the line above them.
    recent, _ts = [], ""
    for l in lines:
        if re.match(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}", l):
            _ts = l[:16]
        if _ts >= cutoff:
            recent.append(l)
    # Usage misreads (a previous review called a 1%-read-as-100% sleep "real usage"): a window can't be at its stop line
    # within 30 min of its reset. Lines before the Oct 31 parse fix are ignored.
    floor = max((datetime.now() - timedelta(hours=6)).strftime("%Y-%m-%d %H:%M"), "2026-10-31 05:00")
    odd = [l for l in lines if l[:16] >= floor and ("usage implausible" in l or
           re.search(r"pacing: 5h (9[3-9]|100)%.*sleeping (2[7-9]\d|3\d\d) min", l))]
    if odd:
        probs.append(f"usage misread: {len(odd)} reading(s) at the stop line right after a window reset in 6 h; first: {odd[0][:150]}")
    x = usage_crosscheck()
    if x:
        probs.append(x)
    probs += lab_window_problems()
    probs += lab_click_deferral_problems()
    probs += lab_menu_walk_problems()
    probs += shot_caption_problems()
    probs += lab_slot_problems()
    probs += lab_stagnation_problems()
    probs += lab_polish_problems()
    try:
        hook = json.loads((Q / "tools/runner-settings.json").read_text())["hooks"]["PreToolUse"][0]["hooks"][0]["command"]
        assert "runner-read-guard" in hook
    except Exception:
        probs.append("tools/runner-settings.json lost the PreToolUse read guard (big reads must go to the local model)")
    try:
        viol = [l for l in LA_LOG.read_text().splitlines() if l[:16] >= (datetime.now() - timedelta(hours=24)).strftime("%Y-%m-%d %H:%M")]
    except Exception:
        viol = []
    def _still(l):
        # re-audit with the current counter: entries logged before a counting fix (00:21/01:24 self-fix runs, 2026-11-01:
        # 8-9 "big reads" that were narrow windows) otherwise re-queue self-fixes for 24 h
        m = re.search(r"\((\S+\.jsonl)\)", l)
        jf = Q / "logs" / m.group(1) if m else None
        if not jf or not jf.exists():
            return True
        cwd = str(Q)
        try:
            for ln in open(jf, errors="ignore"):
                ev = json.loads(ln)
                if ev.get("type") == "system" and ev.get("cwd"):
                    cwd = ev["cwd"]; break
        except Exception:
            pass
        r, n = audit_run(jf, cwd, "recheck", record=False)
        return r > BIG_READS and n == 0
    viol = [l for l in viol if _still(l)]
    if viol:
        probs.append(f"{len(viol)} run(s) in 24 h read >5 KB files without one `la` call (rule in RULES.md is not followed); "
                     f"latest: {viol[-1][:150]}")
    errs = {}
    for l in recent:
        m = re.search(r"(usage check failed|lab error|no usage data|crash|Traceback|failed)[^:]*:?\s*(.{0,80})", l, re.I)
        if m:
            errs[m.group(1).lower()] = errs.get(m.group(1).lower(), 0) + 1
    for k, n in errs.items():
        if n >= 5:
            probs.append(f"runner.log: '{k}' {n} times in the last hour")
    _nd = sum(1 for l in recent if " run discovery with " in l)  # 2026-11-17 oversee: 5 dry rounds in 14 min
    if _nd >= 5 and not state.get("week_reset_soon"):
        probs.append(f"{_nd} discovery rounds in the last hour (discovery_wait/DISCOVERY_DRY_GAP should space dry rounds)")
    try:
        lab = json.loads((Q / "lab/state.json").read_text())
    except Exception:
        lab = {}
    act = lab.get("active")
    if act:
        g = lab["games"].get(act, {})
        since = datetime.fromisoformat(g.get("started", datetime.now().isoformat())).timestamp()
        # progress = newest result file; a game being actively tested (results arriving) is not stuck
        res = [f.stat().st_mtime for f in (Q / "lab" / act).glob("result-*.json")]
        since = max([since, state.get("paced_until", 0)] + res)
        if time.time() - since > 4 * 3600 and not (Q / "lab" / act / "NEEDS-USER").exists():
            probs.append(f"lab: game {act} ({g.get('name')}) has been '{g.get('status')}' for {(time.time()-since)/3600:.0f} h")
    # Idle resources are bugs too (user, 2026-11-01: "the local model should always be running when nothing is happening").
    try:
        hb = json.loads((Q / "lab/.local-worker.json").read_text())
    except Exception:
        hb = {"t": 0, "job": "never ran"}
    if time.time() - hb["t"] > 900 and not (Q / "lab/PAUSE").exists():
        probs.append(f"idle: local worker (local.claude-localworker) silent for {(time.time()-hb['t'])/60:.0f} min (last: {hb['job']})")
    # Scout output, not just "running" (2026-11-17 oversee: during lab/PAUSE it sent web-search sentences with site: to
    # GitHub repo search for 4 days: 0 items, nothing written, process alive). Heartbeat from tools/local-scout.py.
    if not (Q / "PAUSE").exists():
        try:
            sb = json.loads((Q / "lab/.scout-health.json").read_text())
        except Exception:
            sb = {}
        _now = time.time()
        if sb.get("round") and _now - sb["round"] < 3600:
            if _now - sb.get("items", sb.get("start", 0)) > 12 * 3600:
                probs.append("idle: scout GitHub searches returned 0 repos for 12+ h (tools/local-scout.py gh_query / token)")
            elif (Q / "lab/PAUSE").exists() and sb.get("rating_empty_rounds", 0) >= 3 and \
                    _now - sb.get("rating_round", 0) < 3600:
                probs.append("idle: scout rated zero new repos in 3+ candidate rounds (tools/local-scout.py classifier)")
            elif _now - sb.get("found", sb.get("start", 0)) > 72 * 3600:
                probs.append("idle: scout wrote no finding for 72+ h (inbox/SCOUT.md / SPEEDUP-FINDINGS.md; rating step or queries)")
        elif _now - sb.get("t", 0) > 6 * 3600:
            probs.append("idle: scout heartbeat lab/.scout-health.json silent 6+ h (local.claude-scout)")
    # 2026-11-19 oversee: the project swarm filed 213 "- <finding> | QUOTE" placeholder lines and a scuba-gear buying
    # guide into the user's project research files; filters in project_swarm.py / swarm.project_research now drop them.
    try:
        _pf = Q / "PROJECT"
        _pd = Path(_pf.read_text().strip()).expanduser() if _pf.exists() else None
        for _n in ("SWARM.md", "SWARM-CONFIRMED.md"):
            _f = _pd / "docs/research" / _n if _pd else None
            if _f and _f.exists():
                with open(_f, "rb") as _fh:
                    _fh.seek(max(0, _f.stat().st_size - 300_000))
                    _tail = _fh.read().decode("utf-8", "ignore")
                _junk = len(re.findall(r"(?m)^- (?:\[[^\]]*\] *)?-? *<finding>", _tail))
                if _junk:
                    probs.append(f"quality: project {_n} has {_junk} placeholder '<finding>' lines in its newest 300 KB "
                                 "(tools/project_swarm.py keep filter / swarm.project_research)")
    except Exception:
        pass
    # 2026-11-16 (user: "i only wanted the local model to be paused"): PAUSE-LOCAL = no local model loaded, everything
    # else keeps running. Enforced here: unload Ollama models, boot out llama-cpu, and report it if it had to.
    if (Q / "PAUSE-LOCAL").exists():
        try:
            _ld = []
            _ps = json.load(urllib.request.urlopen("http://127.0.0.1:11434/api/ps", timeout=5)).get("models", [])
            for _mm in _ps:
                _ld.append(_mm.get("name", "?"))
                urllib.request.urlopen(urllib.request.Request("http://127.0.0.1:11434/api/generate", method="POST",
                    data=json.dumps({"model": _mm.get("name"), "keep_alive": 0}).encode()), timeout=30).read()
        except Exception:
            pass
        if subprocess.run(["launchctl", "list", "local.claude-llama-cpu"], capture_output=True).returncode == 0:
            subprocess.run(["launchctl", "bootout", f"gui/{os.getuid()}/local.claude-llama-cpu"], capture_output=True)
            _ld.append("llama-cpu")
        if _ld:
            probs.append(f"PAUSE-LOCAL set but a local model was loaded ({', '.join(_ld)}); unloaded now. Find the caller "
                         "that skips the PAUSE-LOCAL guard (llm.py local_paused, fanout.models, swarm.agent_bin, la)")
    # 2026-11-20 oversee: la-cloud defaults to a model from this list; it went 5 days stale in project mode and every
    # la-cloud call (self-research, any session) failed on the dead pool "agent" route
    try:
        if not (Q / "PAUSE").exists():
            _cam = json.loads((Q / "lab/swarm-self/cloud-agent-models.json").read_text())
            if time.time() - _cam.get("t", 0) > 3 * 3600 or not _cam.get("ok"):
                probs.append(f"lab/swarm-self/cloud-agent-models.json {(time.time()-_cam.get('t', 0))/3600:.0f} h old or empty "
                             "(local-worker side job swarm.py agent-models refreshes it hourly); la-cloud may hit dead models")
    except Exception as e:
        probs.append(f"cloud-agent-models.json unreadable: {e}")
    # 2026-11-08 (user: "make all the changes you can think of"): speed-hunt health. Report only, never kill from here.
    try:
        _pq, _pl = (Q / "PAUSE").exists(), (Q / "lab/PAUSE").exists()
        if not _pq:
            if _pl and time.time() - hb["t"] > 1800:  # the hunt runs during a lab pause, so lab/PAUSE is no excuse
                probs.append(f"local worker heartbeat {(time.time()-hb['t'])/60:.0f} min old (>30) while the speed hunt should run")
            _m = Q / "lab/METRICS.md"
            if not _m.exists() or time.time() - _m.stat().st_mtime > 3 * 3600:
                probs.append("lab/METRICS.md missing or older than 3 h (tools/metrics.py runs from local-worker side_jobs)")
            _hs, _sv = Q / "lab/swarm-self/hunt-state.json", Q / "inbox/SPEEDUP-VERIFIED.md"
            if _hs.exists() and time.time() - _hs.stat().st_mtime < 3600 and _sv.exists() and time.time() - _sv.stat().st_mtime > 12 * 3600:
                probs.append("no verified speed-up finding in 12 h while the hunt runs (tools/verify-findings.py or the hunt is stuck)")
        _ps = subprocess.run(["ps", "-axo", "pid=,ppid=,etime=,command="], capture_output=True, text=True, timeout=10).stdout
        _wine = re.compile(r"wineserver(-x86|-arm64)?( |$)|wine(64)?-preloader( |$)")
        _orph = 0
        for _ln in _ps.splitlines():
            _f = _ln.split(None, 3)
            if len(_f) < 4:
                continue
            _pid, _ppid, _et, _cmd = _f
            _days, _, _rest = _et.partition("-") if "-" in _et else ("0", "", _et)
            _hrs = int(_days) * 24 + (int(_rest.split(":")[-3]) if _rest.count(":") == 2 else 0)
            _exe = os.path.basename(_cmd.split()[0])
            if _hrs >= 2 and _wine.search(_cmd) and not _exe.startswith("wine") and _exe not in ("ps", "pgrep", "grep"):
                probs.append(f"stale process {_pid} ({_exe}) older than 2 h has a Wine pattern in its command line; it makes the game-running check a false positive")
            if _exe == "agentiloop" and _ppid == "1":
                _orph += 1
        if _orph:
            probs.append(f"{_orph} orphan agentiloop process(es) (parent pid 1); kill them and check tools/swarm.py cleanup")
    except Exception as _e:
        log(f"hunt health check error: {_e}")
    try:  # 2026-11-10: hung probe-bottle wineboot/winedevice sat 80 min unseen (reaper skipped while DD2 is active)
        # 2026-11-18: skipped inside --selftest: it scans live processes with lsof (3-8 s each) on every call
        _ow = [] if ("--selftest" in sys.argv or os.environ.get("RUNNER_SELFTEST_CHILD")) else orphan_lab_wine(min_age=30)
        if _ow:
            probs.append(f"{len(_ow)} lab-bottle Wine process(es) running >30 min with no wineserver (reap_orphan_lab_wine "
                         f"in maybe_lab did not catch them): {', '.join(e for _, _, e in _ow[:3])}")
    except Exception as _e:
        log(f"orphan wine health check error: {_e}")
    try:  # 2026-11-10: tools/watch-check had not run since 2026-10-31 (Mullion main moved 28 commits unseen)
        _ws = Q / "watch-state.json"
        if not _ws.exists() or time.time() - _ws.stat().st_mtime > 13 * 3600:
            probs.append("WATCH.md not checked in 13 h (tools/watch-run.py side job in local-worker every 6 h; watch-state.json)")
    except Exception as _e:
        log(f"watch health check error: {_e}")
    # 2026-11-10: the local worker ran 10 h on code older than tools/local-worker.py (priority fix not loaded)
    try:
        _lw = subprocess.run(["pgrep", "-f", "tools/local-worker.py$"], capture_output=True, text=True).stdout.split()
        if _lw:
            _st = subprocess.run(["ps", "-o", "lstart=", "-p", _lw[0]], capture_output=True, text=True).stdout.strip()
            _t0 = datetime.strptime(_st, "%a %b %d %H:%M:%S %Y").timestamp()
            try:  # os.execv re-exec keeps the pid and lstart: the worker records its real code-load time
                _ld = json.loads((Q / "lab/.local-worker-loaded.json").read_text())
                if str(_ld.get("pid")) == _lw[0]:
                    _t0 = max(_t0, float(_ld["t0"]))
            except Exception:
                pass
            _src = max((Q / "tools" / f).stat().st_mtime for f in ("local-worker.py", "llm.py", "swarm.py", "swarm_roles.py")
                       if (Q / "tools" / f).exists())
            if _src - _t0 > 1800 and time.time() - _src > 1800:
                probs.append(f"local worker runs code older than its source by {(_src - _t0) / 60:.0f} min "
                             "(reload_if_code_changed in tools/local-worker.py did not fire; kickstart local.claude-localworker)")
    except Exception as _e:
        log(f"worker code-age health check error: {_e}")
    try:  # NEEDS-USER.md kept asking the user to click EULAs after the standing accept permission (2026-11-04)
        for sec in re.split(r"(?m)^## ", (Q / "NEEDS-USER.md").read_text())[1:]:
            if (re.search(r"(?i)\b(eula|licen[cs]e agreement)\b", sec) and re.search(r"(?i)click (\*\*)?accept", sec)
                    and not re.search(r"NO ACTION NEEDED|RESOLVED", sec)):
                probs.append(f"NEEDS-USER.md asks the user to accept a EULA ({sec.splitlines()[0][:60]}); the lab accepts them itself")
    except OSError:
        pass
    try:  # tools/local-scout.py writes .scout-seen.json for every repo it rates; no check covered a dead scout
        scout_age = time.time() - (Q / "inbox/.scout-seen.json").stat().st_mtime
    except OSError:
        scout_age = 1e9
    if scout_age > 3 * 3600 and not (Q / "lab/PAUSE").exists():
        probs.append(f"idle: local scout (tools/local-scout.py) has rated no repo for {scout_age / 3600:.0f} h")
    if state.get("headroom", 0) > 15 and time.time() - state.get("last_task_end", time.time()) > 3600:
        probs.append(f"idle: Claude budget {state['headroom']:.0f}% under the pace line and no task ran for an hour")
    # the user's pacing goal is ~100% exactly at each reset: 98 everywhere. Lower wastes usage, higher risks the cap.
    if (FIVE_STOP, WEEK_STOP, PACE_TARGET, WEEKLY_RESERVE) != (98.0, 98.0, 98.0, 98.0):
        probs.append(f"pacing: stop lines must all be 98 (user goal: ~100% at each reset) but are FIVE_STOP {FIVE_STOP}, "
                     f"WEEK_STOP {WEEK_STOP}, PACE_TARGET {PACE_TARGET}, WEEKLY_RESERVE {WEEKLY_RESERVE}; set them back to 98")
    probs.extend(problem for _, problem in artifact_problems())
    if not act and time.time() - state.get("lab_idle_since", time.time()) > 2 * 3600:
        probs.append("idle: no game in the lab for 2 h; find why nothing installs and fix it")
    probs += lane_problems()
    for f in (Q / "running").glob("*.md"):
        if f.name != state.get("current_task") and f.name not in state.get("current_tasks", []) and time.time() - f.stat().st_mtime > 2 * 3600 and not task_child_alive(f):
            probs.append(f"running/{f.name} is {(time.time()-f.stat().st_mtime)/3600:.0f} h old with no claude process: an orphaned task the runner never finished or re-queued")
    downs = [d for d in state.get("runner_down_hist", []) if time.time() - d[0] < 86400]
    if len(downs) >= 2:
        probs.append(f"runner died {len(downs)} times in 24 h (down {', '.join(f'{d[1]/60:.0f}' for d in downs)} min; see "
                     "'runner was down' in runner.log): find what kills it (launchd.out, DiagnosticReports, lab runs) and fix it")
    for k, g in lab.get("games", {}).items():
        if g.get("parks", 0) >= 2:
            probs.append(f"lab: game {k} ({g.get('name')}) parked {g['parks']} times: the lab's approach to it is not working; research a different one")
    # Lab misreads: a game removed as not owned although Steam's content_log shows it downloading; a game with
    # anti-cheat that has no macOS runtime taking the lab slot.
    try:
        import importlib.util as ilu
        spec = ilu.spec_from_file_location("game_lab", str(LAB_TOOL))
        gl = ilu.module_from_spec(spec); spec.loader.exec_module(gl)
        for k, g in lab.get("games", {}).items():
            st = g.get("started", "")
            if g.get("status") == "not-owned-or-unavailable" and st >= (datetime.now() - timedelta(hours=12)).isoformat():
                if gl.content_log_activity(k, datetime.fromisoformat(st).timestamp() - 120)["started"]:
                    probs.append(f"lab: {k} ({g.get('name')}) marked not-owned but Steam's content_log shows it downloading")
        if act and lab["games"].get(act, {}).get("status") == "downloading":
            ag = lab["games"][act]
            cl = gl.content_log_activity(act, datetime.fromisoformat(ag.get("started")).timestamp() - 120)
            if cl["failed"] and time.time() - cl["failed_at"] > 45 * 60:
                probs.append(f"lab: Steam stopped the {act} ({ag.get('name')}) download {(time.time() - cl['failed_at']) / 60:.0f} min ago "
                             f"('{cl['failed']}', resumes {ag.get('resumes', 0)}) but the lab still waits on it")
        if act and gl.anticheat_block(act):
            probs.append(f"lab: active game {act} has {gl.anticheat_block(act)}; candidates() should have skipped it")
        # free pool (user, 2026-11-05): legitimate free-to-play/demo/free-weekend Windows games must keep joining the ranked
        # candidates, and be drawn from once the user is away (the license claim needs a real click)
        fp = json.loads((Q / "lab/free-pool.json").read_text()) if (Q / "lab/free-pool.json").exists() else {}
        if not fp or time.time() - fp.get("ts", 0) > 24 * 3600:
            probs.append("lab: free pool not refreshed in 24 h (game-lab.py free-pool); free games are not entering the candidates")
        else:
            # a live free weekend game (priority -50 after the bonus) waiting while the lab sits idle with the user away
            for w in fp.get("weekend") or []:
                if w not in lab["games"] and not lab.get("active") and (Q / "lab/AWAY").exists() \
                        and time.time() - state.get("lab_idle_since", time.time()) > 2 * 3600:
                    probs.append(f"lab: live Steam free weekend game {w} is not being installed although the lab is idle and the user is away")
    except Exception as e:
        probs.append(f"lab health check failed: {e}")
    if state.get("week_burn", 0) > 2 * state.get("week_sustainable", 1e9) and state.get("tier", 0) < 2:
        probs.append(f"pacing: week burning {state['week_burn']}%/h vs {state['week_sustainable']}%/h sustainable but tier is {state.get('tier')}")
    for nu in (Q / "lab").glob("*/NEEDS-USER"):
        t = nu.read_text(errors="ignore")
        if not t.strip():
            continue  # bare marker with no text hands the user nothing (touch without a reason); not a hand-off problem
        if not re.search(r"(?i)\b(EULA|terms|agreement|sign[ -]?in|log[ -]?in|password|anti-?cheat|battleye|easy ?anti)", t) \
                or re.search(r"(?i)not a user blocker|accessibility|automation|osascript|finder|prompt caused by", t):
            probs.append(f"lab: {nu} hands the user something that is not a EULA/sign-in/anti-cheat ({t[:100]!r}); fix it and clear the file")
    # a lab game left running with no lab task testing it blocks every install (ICARUS sat 58 min on its menu after its
    # park, 2026-11-01); the reaper closes it after 10 min while the user is away, so 30 min means the reaper failed
    try:
        _lab = json.loads((Q / "lab/state.json").read_text())
        _ps = subprocess.run(["ps", "-axo", "etime=,command="], capture_output=True, text=True, timeout=20).stdout
        for line in _ps.splitlines():
            et, _, cmd = line.strip().partition(" ")
            if ".exe" not in cmd.lower():
                continue
            k = next((k for k in _lab.get("games", {}) if re.search(rf"common[\\/]+{k}[\\/]", cmd)), None)
            mins = sum(int(x) * f for x, f in zip(reversed(et.replace("-", ":").split(":")), (1 / 60, 1, 60, 1440)))
            if k and mins > 30 and _lab.get("active") != k and not list((Q / "running").glob(f"*-lab-{k}.md")):
                probs.append(f"lab: {k} ({_lab['games'][k].get('name')}) has run {mins:.0f} min with no lab task testing it; "
                             "close it (game-lab.py stop) and fix why the run/park left it open")
                break
    except Exception:
        pass
    # the wait line is logged once per hour, so counting lines could never reach a threshold; use the start time
    bs = state.get("lab_blocked_since")
    if bs and time.time() - bs > 90 * 60:
        probs.append(f"lab: installs blocked {(time.time()-bs)/60:.0f} min ({state.get('lab_blocked_why', '')[:80]}); find what left it running")
    results = sorted((Q / "lab").glob("*/result-*.json"), key=lambda p: p.stat().st_mtime)[-3:]
    for p in results:
        try:
            d = json.loads(p.read_text())
        except Exception:
            continue
        if time.time() - p.stat().st_mtime < 6 * 3600 and d.get("wine_started"):
            ran = d.get("exited_early_at_s") is None or d["exited_early_at_s"] >= 60
            if not ran:
                continue  # crashed at launch (see failure_classes): nothing to screenshot or measure
            if d.get("failure_classes"):
                continue  # game crashed/misconfigured (e.g. vcredist): no frames to measure
            if str(d.get("when", "")) < "20261029-121200":
                continue  # before the shot-daemon timeout fix; old results can't be repaired
            if not d.get("screenshots"):
                probs.append(f"lab: {p} has 0 screenshots although the game ran")
            if not d.get("fps_samples"):
                # tools/game-lab.py stage_of(): no frames while the game runs = still on its launcher/menu. Name that
                # (a Play click is needed); the generic message is only for runs whose frames should have been measured.
                if d.get("stage") == "launcher-or-menu-no-frames":
                    probs.append(f"lab: {p} is stuck on the game's launcher/menu (no frames in {d.get('seconds_requested')} s); needs a Play click (see NEEDS-USER)")
                elif str(d.get("when", "")) >= "20261031-183400":  # game-lab pick_game_pid fix; older traces never attached
                    probs.append(f"lab: {p} has no fps samples although the game ran")
    for oh in (state.get("oversee_run_hist", []), state.get("oversee_hist", [])):
      # only pairs inside the last 24 h (supervisor 2026-11-07: a Nov 5 pair kept this firing on every later run)
      if oh and any(b - a < 2 * 3600 and time.time() - b < 24 * 3600 for a, b in zip(oh, oh[1:])):
        probs.append("two opus oversee runs less than 2 h apart (last_oversee lost?); check maybe_oversee/save_state")
        break
    # Refresh the remaining model-generated digests when their sources are newer by more than six hours.
    for big in ("REPORT.md", "lab/state.json"):
        try:
            age = (Q / big).stat().st_mtime - (Q / "digests" / f"{Path(big).name}.digest.md").stat().st_mtime
        except OSError:
            continue
        if age > 6 * 3600:
            # the digest was not failing: nothing had asked for it (the runner only rebuilds it when a task needs it).
            # Rebuild it now, detached, and report only a rebuild that is still missing on the next check.
            dig = Q / "digests" / f"{Path(big).name}.digest.md"
            if time.time() - dig.stat().st_mtime > 6 * 3600 and time.time() - state.get(f"digest_kick_{Path(big).name}", 0) > 6 * 3600:
                state[f"digest_kick_{Path(big).name}"] = time.time()
                subprocess.Popen([str(Q / "tools/digest.sh"), big, "What does a worker need from this file? Key facts, open items, rules and numbers."],
                                 cwd=str(Q), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
                probs.append(f"digests/{Path(big).name}.digest.md was {age / 3600:.0f} h older than {big}; rebuild started")
    try:
        lab_s = json.loads((Q / "lab/state.json").read_text())
        a = lab_s.get("active")
        if a and lab_s["games"].get(a, {}).get("status") == "downloading" and not steam_up():
            probs.append(f"lab: {a} is downloading but Steam is not running (the lab's restart did not work)")
    except Exception:
        pass
    # A lab run once sent AppleEvents to Finder, popped "bash wants to control Finder", then handed two games to the user
    # for that prompt. The UI helper must refuse untrusted target apps, and no hand-off may blame such a prompt.
    try:
        if "refused" not in (Q / "tools/shot-daemon.sh").read_text():
            probs.append("tools/shot-daemon.sh lost the AppleScript target-app allowlist (other apps pop macOS Automation prompts)")
    except Exception:
        pass
    for p in (Q / "lab").glob("*/NEEDS-USER"):
        t = p.read_text(errors="ignore")
        m = re.search(r'wants (?:access )?to control [\'"“]?([\w .]+?)(?:\.app)?[\'"”]', t)
        if m and m.group(1).strip().lower() not in ("system events", "steam"):
            probs.append(f"lab: {p} hands the user a macOS Automation prompt for {m.group(1).strip()} that our own tools "
                         "caused; the game was not blocked by the user")
    probs += coexist_problems()
    probs += stuck_test_problems()
    # 2026-11-11 oversee: the POSIX semaphore table (kern.posix.sem.max 10000) filled with semaphores leaked by killed
    # Steam processes; Steam then started without its UI and no game could launch. tools/semclean.py frees them.
    try:
        _free = int(subprocess.run([str(Q / "tools/semclean/semclean"), "probe", "300"], capture_output=True, text=True,
                                   timeout=60).stdout.strip() or -1)
        if 0 <= _free < 300:
            _sc = "running" if (Q / "lab/.semclean.pid").exists() else "NOT running: start `tools/semclean.py run`"
            probs.append(f"only {_free} POSIX semaphores free (Steam needs ~300; leaked by killed Steam): cleaner {_sc}")
    except Exception:
        pass
    # queues must drain (2026-11-11 oversee: inbox/SPEEDUP-FINDINGS.md sat at 496 KB, never rotated while the lab ran)
    for _f in list((Q / "inbox").glob("*.md")) + list((Q / "lab").glob("*/GAME-RESEARCH.md")):
        try:
            if "ARCHIVE" not in _f.name and _f.stat().st_size > 600_000:
                probs.append(f"{_f.relative_to(Q)} is {_f.stat().st_size // 1000} KB and not trimmed: add rotation at its writer (swarm.rotate_findings)")
        except OSError:
            pass
    # 2026-11-17 oversee: self-research rounds after 03:09 wrote 0 rows: swarm_roles._ok dropped every row
    # whose model merged two fields. Output, not "running": >= 3 rounds (~12 h) since SWARM-SELF.md last grew is a problem.
    try:
        _ss = json.loads((Q / "lab/swarm-self/state.json").read_text())
        _sm = (Q / "inbox/SWARM-SELF.md").stat().st_mtime
        _nr = sum(1 for k, v in _ss.items() if k.isdigit() and isinstance(v, (int, float)) and v > _sm + 60)
        if _nr >= 3:
            probs.append(f"swarm self-research: {_nr} rounds since inbox/SWARM-SELF.md last grew "
                         f"({time.strftime('%m-%d %H:%M', time.localtime(_sm))}): check lab/swarm-self/self-*.md vs swarm_roles.normalize")
    except Exception:
        pass
    # 2026-11-15 oversee: the project swarm's SWARM.md hit 10.6 MB and its digest fell 2.3 MB behind unnoticed
    try:
        _pd = Path((Q / "PROJECT").read_text().strip()).expanduser() / "docs/research"
        for _f in _pd.glob("*.md"):
            # 2026-11-17 oversee: SWARM-CONFIRMED.md was exempt here and grew to 7.3 MB; it rotates at 2 MB now
            if "ARCHIVE" not in _f.name and _f.stat().st_size > 2_500_000:
                probs.append(f"project {_f.name} is {_f.stat().st_size // 1000} KB: rotate it at its writer (project_swarm.py)")
        # 2026-11-17 oversee: the pool's queue sat empty 1+ h (fixed queries used up) while ~80 free workers idled
        _el = Q / "lab/_project/pool/errors.log"
        _z0 = None  # oldest line of the current run of "refill: queue 0" lines
        for _l in reversed([l for l in _el.read_text(errors="ignore").splitlines() if " refill: queue " in l or " fresh_queries: " in l]):
            if (" refill: queue " in _l and not _l.split(" refill: queue ")[1].startswith("0 ")) or \
                    (" fresh_queries: " in _l and not _l.endswith("-> 0 new")):
                break
            _z0 = _l[:19]
        if _z0 and time.time() - time.mktime(time.strptime(_z0, "%Y-%m-%d %H:%M:%S")) > 3600:
            probs.append(f"project swarm queue empty since {_z0} (lab/_project/pool/errors.log 'refill: queue 0'): "
                         "free models idle; check project_swarm.fresh_queries / refill")
        _dg = json.loads((Q / "lab/_project/pool/digest.json").read_text())
        _cf = _pd / "SWARM-CONFIRMED.md"
        if _cf.exists() and _cf.stat().st_size - _dg.get("off", 0) > 1_000_000:
            probs.append(f"project digest {(_cf.stat().st_size - _dg.get('off', 0)) // 1000} KB behind SWARM-CONFIRMED.md: "
                         "digest_loop in project_swarm.py is not keeping up")
        # 2026-11-17 18:40 oversee: backlog stayed < 1 MB but every digest model was circuit-open (165 x 502) and
        # DIGEST.md did not change for 3 h; the size check above never fired
        _dgf = _pd / "DIGEST.md"
        if _dgf.exists() and _cf.exists() and _cf.stat().st_size - _dg.get("off", 0) > 2000 \
                and time.time() - _dgf.stat().st_mtime > 4 * 3600:
            probs.append(f"project DIGEST.md not updated for {int((time.time() - _dgf.stat().st_mtime) // 3600)} h "
                         "with new confirmed findings waiting: digest models failing (lab/_project/pool/errors.log "
                         "'digest ...'), see project_swarm.DIGEST_MODELS / route_open")
    except Exception:
        pass
    # user paused all game work (lab/PAUSE, 2026-11-07): lab-slot checks would fire every run and train readers to skip
    # the list. Fold them into one line; after 24 h it becomes the USER-CONTEXT restart reminder.
    _lp = Q / "lab/PAUSE"
    if _lp.exists() and not state.get("_selftest"):
        _labq = ("lab slot idle", "lab: installs blocked", "lab: free pool", "has been 'testing'")
        _n = len(probs)
        probs = [p for p in probs if not any(k in p for k in _labq)]
        _h = (time.time() - _lp.stat().st_mtime) / 3600
        _proj = Q / "PROJECT"  # user's project pause (2026-11-13 Triptych) is a newer user note: no restart reminder
        _active = False  # while the user's project gets commits (48 h), the pause is theirs; lab/PAUSE re-touches don't matter
        try:
            _pd = Path(_proj.read_text().strip()).expanduser()
            _r = subprocess.run(["git", "-C", str(_pd), "log", "-1", "--format=%ct"], capture_output=True, text=True, timeout=10)
            _active = time.time() - int(_r.stdout.strip() or 0) < 48 * 3600
        except Exception:
            pass
        if _h > 24 and not _active and not (_proj.exists() and _proj.stat().st_mtime >= _lp.stat().st_mtime - 6 * 3600):
            probs.append(f"lab paused {_h:.0f} h ({_n - len(probs)} lab checks muted): USER-CONTEXT allows restart after 24 h "
                         "(move tasks-held/* back, rm lab/PAUSE, note in REPORT.md) unless a newer user pause note exists")
    # 2026-11-19 oversee: 67% of Antigravity tokens in 3 days went to runs that ended ERROR (1800 s print timeouts, no output)
    try:
        _ok = _bad = 0
        for _l in open(Path.home() / ".config/agy-run/usage.jsonl"):
            try:
                _j = json.loads(_l)
            except Exception:
                continue
            if time.time() - _j.get("t", 0) < 24 * 3600 and "slice" in _j:  # rows from the fixed agy-run only
                _tk = (_j.get("usage") or {}).get("total_tokens", 0) or 0
                if _j.get("status") == "SUCCESS" or _j.get("reason") == "print_timeout":  # resumed slices are not waste
                    _ok += _tk
                else:
                    _bad += _tk
        if _bad > 1_000_000 and _bad > _ok:
            probs.append(f"Antigravity: {_bad // 1000}K of {(_ok + _bad) // 1000}K tokens in 24 h went to runs that ended ERROR "
                         "(~/.config/agy-run/usage.jsonl; read the AGY ERROR line in tasks-agy/done/*.out.md, fix ~/.local/bin/agy-run)")
    except Exception:
        pass
    # 2026-11-19 oversee: the scout logged the same masked error 183 times in 33 h and nothing noticed
    try:
        _se = Q / "inbox/scout.err"
        if time.time() - _se.stat().st_mtime < 3600:
            _tail = [_x for _x in _se.read_text(errors="ignore").splitlines()[-30:] if _x.strip()]
            if len(_tail) >= 30 and len(set(_tail)) == 1:
                probs.append(f"scout repeats one error 30x: {_tail[-1][:160]} (inbox/scout.err; tools/local-scout.py)")
    except Exception:
        pass
    return probs


ENV_TESTS = {"hidraw-toggle"}  # fails by design while the user's own CrossOver wineserver runs (RULES.md: hands off)
# need the BetterDisplay "Lab Screen", which pause turns off (USER-CONTEXT pause steps): expected to fail under lab/PAUSE
PAUSE_ENV_TESTS = {"coexist-selfcheck-live", "labguard-selfcheck-se-retry"}


def stuck_test_problems(hist=None, now=None):
    """Tests failing in every tests/run-all.sh run for 12 h+ (logs/tests-history.log). Reviews called such failures
    "pre-existing" for two days (Nov 1-3) instead of fixing the test or the regression."""
    hist, now = hist or (Q / "logs/tests-history.log"), now or time.time()
    try:
        rows = [l.split() for l in hist.read_text().splitlines() if l.strip()]
    except Exception:
        return []
    runs = [float(r[0]) for r in rows if len(r) >= 2 and r[1] == "RUN" and now - float(r[0]) < 3 * 86400]
    if len(runs) < 2 or runs[-1] - runs[0] < 12 * 3600:
        return []
    fails = {}
    for r in rows:
        if len(r) >= 3 and r[1] == "FAIL" and float(r[0]) >= runs[0]:
            fails.setdefault(r[2], set()).add(max(t for t in runs if t <= float(r[0])))
    return [f"tests: {n} failed in all {len(runs)} test runs since {datetime.fromtimestamp(runs[0]):%m-%d %H:%M}; fix the "
            "regression or update the stale test (never call it pre-existing)"
            for n, ts in sorted(fails.items()) if n not in ENV_TESTS and len(ts) == len(runs)
            and not (n in PAUSE_ENV_TESTS and (Q / "lab/PAUSE").exists())]


COEXIST_FAST_ACTIVATE_T = 1793794752  # 2026-11-04 focus-first fix in labguard.js (mtime 1793794752): the 1050 ms self-theft at guard.log line 2390 (t=1793773186) came before it; later non-probe restores max 505 ms. Before: 2026-11-04 01:11 dead-user-pid activate-error flood fixed in labguard.js; was 1793756116: labguard direct-process move (was whose-lookup, windows sat 0.7-1.6 s on main) deployed

def coexist_problems(log_path=None, selfcheck_path=None, now=None):
    """Coexistence mode (2026-11-01): lab games run on the virtual Lab Screen while the user works. Focus kept from the
    user's app > 1 s, a lab window > 1 s on the main display, guard errors in 24 h, or a failing self-check (the lab then
    silently falls back to the 20 min idle gate) are problems."""
    probs, now = [], now or time.time()
    # guard runs before the activate() fast path (2026-11-03 15:08) measured the old 165 ms System Events activation
    code_t = COEXIST_FAST_ACTIVATE_T
    lp = Path(log_path) if log_path else Q / "lab/coexist/guard.log"
    bad = []
    # one theft/window is logged as its event and again in the guard-stop summary of the same session: count it once
    sess_theft = sess_on_main = 0
    taken_app = None
    sess_selftest = False
    miss_idx, miss_t = None, 0.0
    try:
        lines = lp.read_text(errors="ignore").splitlines()[-5000:]
    except OSError:
        lines = []
    for l in lines:
        try:
            e = json.loads(l)
        except ValueError:
            continue
        if float(e.get("t", 0)) < max(now - 24 * 3600, code_t):
            continue
        ev = e.get("ev")
        if e.get("app") == "fault_probe.exe" or e.get("front") in ("labguard", "keyprobe"):
            sess_selftest = True  # our own fault-injection / key-probe test windows: their guard-stop summary is test output too
            continue
        if e.get("probe"):  # selfcheck's own probe window (labguard.js probeMode); selfcheck.json judges it
            continue
        if ev == "window-moved" and miss_idx is not None and float(e.get("t", 0)) - miss_t < 10:
            # 2026-11-11: a move-miss right at window creation (System Events does not see the window yet) that the guard
            # then moved within seconds is not a failure; only a window that stayed on the main display is.
            del bad[miss_idx]
            miss_idx = None
        if ev == "guard-start":
            taken_app = None
            sess_theft = sess_on_main = 0
            sess_selftest = False
        elif ev == "focus-taken":
            taken_app = e.get("user_app")
        elif ev == "focus-restored" and e.get("ms", 0) > 1000 and taken_app and e.get("front") != taken_app:
            pass  # 2026-11-12: the user switched apps themselves while the lab window was frontmost; ms is not a theft duration
            sess_theft = max(sess_theft, e["ms"])
        elif ev == "focus-restored" and e.get("ms", 0) > 1000:
            sess_theft = max(sess_theft, e["ms"])
            bad.append(f"focus theft by {e.get('by')} lasted {e.get('ms')} ms")
        elif ev == "window-moved" and e.get("on_main_ms", 0) > 1000:
            sess_on_main = max(sess_on_main, e["on_main_ms"])
            bad.append(f"lab window {e.get('on_main_ms')} ms on the main display")
        elif ev == "guard-stop" and not sess_selftest and (e.get("max_on_main_ms", 0) > max(1000, sess_on_main) or e.get("max_theft_ms", 0) > max(1000, sess_theft)):
            # only what the session did not already log as its own event (e.g. a theft still open at stop, or a window gone)
            bad.append(f"guard ended with a window {e.get('max_on_main_ms')} ms on main / focus away {e.get('max_theft_ms')} ms")
        elif ev == "move-miss":
            miss_idx, miss_t = len(bad), float(e.get("t", 0))
            bad.append(f"lab window {e.get('app')} on the main display could not be moved (System Events saw {e.get('sys_events_windows')} window(s); {str(e.get('err', ''))[:60]})")
        elif ev in ("move-error", "activate-error"):
            bad.append(f"{ev}: {str(e.get('err', ''))[:80]}")
    if bad:
        probs.append(f"coexistence: {len(bad)} focus-theft/window problem(s) in 24 h (lab/coexist/guard.log); first: {bad[0]}")
    sp = Path(selfcheck_path) if selfcheck_path else Q / "lab/coexist/selfcheck.json"
    try:
        sc = json.loads(sp.read_text())
        # 2026-11-10 oversee: a result older than labguard.js predates its last fix (19:45 "Steam Helper" fix): stale, not
        # a failure. game-lab coexist_ok() re-runs the check when it is needed (user present, not AWAY).
        _lg = Q / "tools/coexist/labguard.js"
        _stale = _lg.exists() and sc.get("checked", 0) < _lg.stat().st_mtime and selfcheck_path is None
        # pause turns the Lab Screen off (USER-CONTEXT pause steps): a missing-screen failure under lab/PAUSE is expected
        _paused_screen = (Q / "lab/PAUSE").exists() and selfcheck_path is None and all(
            "no 'Lab Screen'" in str(x) for x in (sc.get("problems") or []))
        if not sc.get("ok") and not _stale and not _paused_screen and not (sp.parent / "OFF").exists():
            probs.append("coexistence self-check failing (lab only runs when the user is idle 20 min): "
                         + "; ".join(sc.get("problems") or [])[:200])
    except (OSError, ValueError):
        pass
    return probs


def maybe_selffix(state):
    if time.time() - state.get("last_health", 0) < 3600:
        return
    state["last_health"] = time.time()
    # items already handed to the user (NEEDS-USER) are not code problems; they re-queued a self-fix every 3 h (2026-11-01)
    probs = [p for p in health_problems(state) if "(see NEEDS-USER)" not in p]
    if not probs or list((Q / "tasks").glob("*-self-fix.md")) or list((Q / "running").glob("*-self-fix.md")):
        return
    key = "|".join(sorted(re.sub(r"\d+", "#", p) for p in probs))
    if key == state.get("last_fix_key") and time.time() - state.get("last_fix", 0) < 3 * 3600:
        return  # give the last self-fix 3 h to take effect, then raise the same problem again (marked as recurring)
    if key == state.get("last_fix_key"):
        probs = [p + " (RECURRING: the last self-fix did not remove it; it is real, change the code)" for p in probs]
    state["last_fix_key"], state["last_fix"] = key, time.time()
    (Q / "tasks" / f"{datetime.now():%Y%m%d-%H%M}-self-fix.md").write_text(
        SELF_FIX.format(problems="\n".join("- " + p for p in probs)))
    log(f"health: queued self-fix for {len(probs)} problem(s)")


OVERSEE = """cwd: ~/claude-queue
Supervisor check (you stand in for the user's own Claude session, which used to catch these problems by hand).
You own the whole system now; the user is fully hands-off and won't check in or approve anything routine.
You may retune anything in code (pacing tiers, models/effort, your own 3 h cadence and effort-step thresholds, lab caps,
scout queries) as long as usage stays under the stop lines and RULES.md limits hold. The user must never have to point
out a runner problem. Look at the last 3 hours like a skeptical outsider:
- knowledge/wiki/LINT.md and REVIEW.md (daily wiki lint by free models): decide contradictions and stale claims, fix the
  page (wiki.py pages: Current / Superseded, keep (src:) links), start web research for the listed gaps. Read wiki pages
  before raw dumps; file your own good answers back with `python3 tools/wiki.py fileback "<title>" <file>`.
- runner.log, status.txt, lab/state.json, the newest done/ reports, REPORT.md, SELF-REVIEW.md, inbox/SCOUT.md growth.
- SCOREBOARD.md's counts are generated by tools/scoreboard.py from lab result files only (run it first); never edit
  that block or grade games yourself (a self-improving loop must not score itself). Add judgment (perfect / playable /
  black-window doubts) only under "Supervisor notes". If the generated count of games at >= 30 fps did not grow since
  your last run, that is the top problem: shift effort from research/infra to fixing specific games until it grows.
- Idle audit (the user should never have to point these out): is any resource idle while work exists? Claude budget
  under the pace line, the local worker (lab/.local-worker.json) or scout silent, the lab slot empty, a game waiting on
  something a script could do. Each idle resource is a bug: put it to work in code and add a health check.
- Anticipate: list what the user would most likely complain about next, and fix those before they do.
- Ask: is it making real progress toward the goal (more games running perfectly), or looping, idling, waiting on
  something, repeating the same attempt, wasting usage, misreading data, or ignoring the local models (la / Ollama scout)?
  Did a previous self-fix or self-review wave off a real problem? Did usage overshoot 98% (5h or week) before a reset?
- Free-model layer (you own it too): proxy local.claude-freellm (127.0.0.1:8765, lab/freellm.log), tools/llm.py,
  tools/fanout.py, the per-message hook tools/freellm-assist.py, ~/.config/freellm/{dead.json,latency.json}. Are runs
  using it for bulk work (look for fanout/la-cloud in run logs) instead of spending Claude tokens? Are many models dead or
  slow, digests falling back to local, the hook returning nothing? Fix it (e.g. new keyless providers via
  `freellmpool providers`, retune WEAK/latency ordering) and add a health check. Never add providers that need an
  account; the user will add keys to ~/.config/freellm/keys.env later.
- For every problem: fix the cause in code now (runner.py via a uniquely named runner.<topic>.py + --selftest + diff + swap; tools/*), prefer hard
  limits in code over instructions to models, and add a health_problems() check so it is caught automatically next time.
- The swarm improves itself (user, 2026-11-05): tools/swarm.py researches the web every 4 h for ways to improve this
  system (new keyless free models/providers, faster local models, better multi-model splitting and verification, new
  Wine/D3DMetal/DXMT releases). Read inbox/SWARM-SELF.md, test the promising items (small first), apply what measurably
  helps (swarm.py, fanout.py, llm.py, local-worker.py, runner.py), and append "APPLIED/REJECTED: <item> - <evidence>"
  under each one so it is not proposed again. Also check the swarm's own results: lab/<id>/SWARM.md useful or noise?
  Free-model answer quality (fanout grounding kept/dropped, latency) per model; retune what it asks and whom.
- The user's priorities come first (RULES.md): games pinned in lab/FOCUS hold the lab slot until they work, then
  Windows-only games that do not run yet, best-loved first. A pinned game blocked, parked, uninstalled or idle is the
  top problem; undo it and push its next approach. Also overrule any lab run that "blocks" a game without trying the
  approaches its own APPROACHES.md lists.
- Output, not just "running" (user, 2026-11-08: the cloud hunt agents failed instantly for hours while every check
  said "running"): read lab/swarm-self/agent-health.json (per kind: local / cloud, rows written last round) and the
  newest speed-part*.md files; for each worker kind run ONE small job by hand and read its actual error. Never report a
  component as working from a process list or a growing total alone.
- Contention (user, 2026-11-08: the 24 GB local model sat on the GPU during game runs): read the newest
  lab/<id>/run-env-*.txt; any process of ours (Ollama, llama-server, agentiloop, python tools, fanout) using real CPU/RAM
  during a game run is a bug in game-lab.py pause_local_ai(): fix it and note that the fps of those runs is suspect.
- Queues must drain (user, 2026-11-09: the findings backlog hit 822, mostly repeats, and the user had to ask for a
  cleanup): check every queue/backlog (tasks/, lab/swarm-self/findings-backlog.json, sweeps/*.queue, inbox files,
  GAME-RESEARCH.md growth). One that grows faster than it drains, holds repeats, or holds items older than 3 days is a
  bug: fix the cause in code (dedupe at the source, stricter filter, cap + park, more throughput) without being asked.
- Hand bulk log reading to the free models (tools/fanout.py map, la-cloud, la); keep your own reads narrow.
Never weaken RULES.md safety rules or usage pacing. Append a short entry to SELF-REVIEW.md: found / fixed / check next time.
"""


_LAB_NOTE = {}


def maybe_oversee(state):
    """Every 3 h an opus run audits the runner end to end (the job the user's own Claude session was doing); every 6 h
    while usage runs ahead of the even pace (headroom < 0), since one opus audit costs about 1% of the week."""
    gap = 3 * 3600 if state.get("headroom", 0) >= 0 else 6 * 3600
    if state.get("week_burn", 0) > state.get("week_sustainable", 1e9):
        gap = 12 * 3600  # an opus audit is ~1% of the week; at 3-6 h it alone would eat half of a tight week's rest
    # last_oversee_run: the 16:49 task waited 4.5 h, ran 21:24, and the 3 h gap (counted from queueing) queued the next
    # at 22:05, so two opus audits ran 67 min apart (2026-11-04). The gap now also counts from the last run's start.
    last = max(state.get("last_oversee", 0), state.get("last_oversee_run", 0))
    if time.time() - last < gap:
        return
    delegate_queues = [Q / f"tasks-{lane}" for lane in ("codex", "copilot", "agy")]
    pending = [Q / "tasks", Q / "running"]
    for lane in delegate_queues:
        pending.extend((lane, lane / "running"))
    if any("-deep-" not in f.name for d in pending for f in d.glob("*-oversee.md")):
        return
    # A delegated run cannot update last_oversee_run. Count its result from completion.
    for lane in delegate_queues:
        if any("-deep-" not in f.name and time.time() - f.stat().st_mtime < gap
               for f in (lane / "done").glob("*-oversee-????????-????.out.md")):
            return
    state["last_oversee"] = time.time()
    state["oversee_hist"] = (state.get("oversee_hist", []) + [time.time()])[-6:]
    (Q / "tasks" / f"{datetime.now():%Y%m%d-%H%M}-oversee.md").write_text(OVERSEE)


def maybe_upkeep(state):
    """Queue memory upkeep every 10 runs, and rotate REPORT.md when it gets big."""
    state["runs"] = state.get("runs", 0) + 1
    if (state["runs"] % 10 == 0 and time.time() - state.get("last_upkeep", 0) > 6 * 3600
            and not list((Q / "tasks").glob("*-memory-upkeep.md"))):
        state["last_upkeep"] = time.time()  # 3 upkeeps in 4 h on Oct 31 (verify/discovery runs count as runs)
        (Q / "tasks" / f"{datetime.now():%Y%m%d-%H%M}-memory-upkeep.md").write_text(CONSOLIDATE)
    if (state["runs"] % 8 == 4 and time.time() - state.get("last_self_review", 0) > 6 * 3600
            and not list((Q / "tasks").glob("*-self-review.md"))):
        state["last_self_review"] = time.time()
        (Q / "tasks" / f"{datetime.now():%Y%m%d-%H%M}-self-review.md").write_text(SELF_REVIEW)
    rep = Q / "REPORT.md"
    if rep.exists() and rep.stat().st_size > 300_000:
        shutil.move(rep, Q / "archive" / f"REPORT-{datetime.now():%Y%m%d}.md")
        rep.write_text("# Runner report (older entries in ~/claude-queue/archive/)\n")


def notify(title, text):
    """Notification on this Mac, plus the user's phone if ~/claude-queue/notify.sh exists."""
    subprocess.run(["osascript", "-e", f'display notification {json.dumps(text[:200])} with title {json.dumps(title)}'],
                   capture_output=True)
    hook = Q / "notify.sh"
    if hook.exists():
        subprocess.run(["/bin/bash", str(hook), title, text[:500]], capture_output=True, timeout=60)


VERIFY = """You are an independent checker. Another run just reported the result below. Do not trust it: check every claim
that something was installed, merged, deployed, fixed or passed, against the real files, git history, installed binaries and
test results (run ~/claude-queue/tests/run-all.sh if MoltenVK or other installed libraries changed). Do not change anything
except: if a claim is false and the change is harmful, restore the backup it names. Reply with one line per claim:
CONFIRMED / FALSE / UNVERIFIABLE + evidence. Last line exactly "VERDICT: BROKEN" if a claimed install, fix or merge is
false or harmful, otherwise "VERDICT: OK" (a FALSE on a harmless side remark is OK). Report:
"""


LAB_TOOL = Q / "tools/game-lab.py"
LAB_BASELINE_NOTE = """
Before this task started, the runner may have run a free scripted baseline (`game-lab.py run {appid} 300`; output in
~/claude-queue/lab/{appid}/baseline.out). If a result-*.json newer than this task file exists, start from it: do not repeat
a plain launch; go straight to the fix its failure_classes / frame stats point to.
"""


LAB_TASK = """cwd: ~/claude-queue/lab
Game lab: make {name} (Steam app {appid}) run perfectly on this M1 Max through NotProton (maximum performance, zero bugs).
The lab installed it; only this one game is in the lab right now. Use ~/claude-queue/tools/game-lab.py:
- `game-lab.py can-run` must print ok before any launch (user away, or coexistence mode passed its self-check; no game
  running). If not, stop now; the runner re-queues this task later.
- Coexistence: the user may be working on this Mac right now. Games run on the hidden virtual "Lab Screen" and a guard gives
  focus back to the user's app. So launch ONLY through `game-lab.py run` (it turns the guard on), never `open steam://...`
  yourself; screenshots (`shot`) show only the game window / Lab Screen; `click` and `ui` keystrokes are refused while the
  user is at the Mac (they would hit the user's apps). Steps that need a real click/keys: record them and stop with
  LAB_CONTINUE; the runner retries when the user is away.
- Screenshots: `game-lab.py shot FILE.png` (plain screencapture fails here). `game-lab.py run {appid} 300` launches it, records logs, screenshots, frame stats and crashes into ~/claude-queue/lab/{appid}/.
- STACK, don't single-step (user, 2026-11-08): each run tests as many compatible untried fixes as possible at once
  (env vars, DLL overrides, runner/backend patches that don't conflict, from APPROACHES.md, GAME-RESEARCH.md and
  SWARM.md). Better and stable -> keep the whole stack; worse or broken -> split it in half next run (bisect) until the
  culprit is found. Only isolate one item when the stack result is ambiguous. Env-var-only stacks can go in one sweep
  (base, all, half A, half B) so they run without you.
- Read the results and screenshots, research the game online (AppleGamingWiki, ProtonDB, CodeWeavers, Reddit, GitHub), try
  fixes (FEX vs Rosetta runner, DXMT vs D3DMetal vs DXVK, env vars, MoltenVK patches, winetricks components), rerun, compare.
  Note: without input the game may stay on its menu; measure what you can and note what needs real gameplay.
- Menus (walk them in ONE run, not one click per run): start `nohup game-lab.py run {appid} 900 > run.out 2>&1 &`, then
  loop: `game-lab.py shot s.png`, read it, `game-lab.py gclick {appid} <relX> <relY>` (window-relative 1920x1080 points; never
  sign-in buttons; EULA/terms Accept is allowed, see below; add `--shot s2.png` to get the next screen 8 s later). Each made click is appended to lab/{appid}/ingame-clicks with its time,
  so later runs replay the path; prune wrong lines. Keyboard-only screens ("[E] Continue", press any key): `game-lab.py gkey {appid} e|enter|space [--shot f.png]`
  (posts to the game pid only; appended to lab/{appid}/ingame-keys as "after_s key"; same guards, never EULA/sign-in/purchase screens). lab/{appid}/SHOTS.md has local text captions of earlier shots (unverified):
  read them before opening pngs. Wait for run.out to finish: the measurement is that run's result.
- If the game is blocked by something only the user can do (account sign-in/login), `touch ~/claude-queue/lab/{appid}/NEEDS-USER` (the runner then stops re-queuing and health-flagging; user deletes it after fixing) and record it in NEEDS-USER.md. Record the outcome in ~/src/GAME-COMPAT.md and knowledge/. Add a regression test to ~/claude-queue/tests/tests.list for any
  library fix.
- When the game runs perfectly, or is blocked by something outside your reach (record the blocker), run
  `game-lab.py uninstall {appid}` to free the space. Otherwise end your reply with a line `CHANGED: <what this attempt changed vs every earlier attempt: backend, env var, DLL
  override, patched file...>` and then LAB_CONTINUE so the runner queues the next
  attempt on this game.
- Before anything else read ~/claude-queue/knowledge/dd2-lessons.md and (if present) lab/{appid}/GENERIC-FIRST.md: the GENERIC items there
  are fixes/checks proven on DD2; apply and test them first on this game.
- Start by reading lab/{appid}/LOCAL-DIGEST.md (written by the free local model from the latest logs; unverified),
  lab/{appid}/SWARM.md (all free models between attempts: verified log findings, ranked next experiments, web research
  with URLs; check a claim before acting on it) and APPROACHES.md instead of re-reading raw logs; hand any further big
  log to `la`. Use the free models as many extra hands: `tools/fanout.py ask` for a panel of ideas, `tools/fanout.py map`
  to split logs/pages across models, `la` for web research; `tools/swarm.py {appid}` reruns the whole swarm.
- Don't hand the user anything a script can do. Steam's launch-option chooser, "Play" prompts, game launchers, first-run
  dialogs and graphics prompts: native macOS prompts (permissions, alerts) can be answered headlessly with
  `~/.local/bin/agent-desktop` (snapshot --app X -i, then click a ref; never --headed, never an unscoped press). Steam dialogs:
  click them with `game-lab.py click <x> <y>` (real mouse click, screen points = screenshot pixels / 2; Steam dialogs
  need this) or `game-lab.py ui '<AppleScript>'` for keys (System Events with Accessibility; read the
  dialog first with a screenshot or `entire contents`). A game left running from an earlier lab run: kill its wineserver
  yourself. The only thing that needs the user is signing in to an account: never sign in; write the one-line reason into
  lab/{appid}/NEEDS-USER and move on. Legal agreements (EULA/terms/licence/privacy screens, in Steam or in the game): the
  user gave standing permission (2026-11-04) to accept them. Read it on a screenshot, click Accept/Agree yourself, and append
  one line (date, game, what was accepted) to ~/claude-queue/lab/AGREEMENTS.md. Accepting is not bypassing: never patch out
  or skip an agreement screen.
- Steam's launch-option chooser (DX11/DX12 etc.): `run` moves it to the Lab Screen and, when nobody is at the Mac,
  ticks "Always use this option" and presses Play itself, using window-relative points in lab/{appid}/chooser-rel
  ("playX playY [alwaysX alwaysY]"). If a result says launch_option_chooser without a saved file, find Play on the shot,
  write that file, rerun; "deferred" means the user was at the Mac: stop with LAB_CONTINUE. A manual launch is not a measurement: always finish with a `run` result, then `game-lab.py stop {appid}`.
  Game-side failures are NOT user steps: a game's own GPU/spec/minimum-requirements check, crashes, missing features, black frames.
  Never write NEEDS-USER for those; set the game's status to "blocked" in lab/state.json with the reason and log it in GAME-COMPAT. A game pinned in lab/FOCUS is never set
  "blocked" or uninstalled: it is the user's top priority, so record the obstacle in lab/{appid}/APPROACHES.md and attack it
  next (other backends, tools, env vars, DLL overrides, GPU vendor/device ID spoofing, config files, patches)."""


AGREEMENT = r"(?i)eula|terms|agreement|licen[cs]e|privacy"
SIGNIN = r"(?i)log ?in|sign ?in|account|password|2fa|captcha|purchase|subscri"
USER_ONLY = r"(?i)eula|terms|agreement|licen[cs]e|log ?in|sign ?in|account|password|2fa|captcha|purchase|subscri"
# macOS "Developer Tools Access is trying to take control of another process. Enter your password" comes from our own
# lldb/sample/vmmap calls, not from the game or Steam: it is not a sign-in. On 2026-11-07 it matched "password" and the
# pinned DD2 was set blocked-user. The runner dismisses it itself (dismiss_devtools_prompt) and the run hook blocks
# attach tools (tools/runner-read-guard.py ATTACH).
DEVTOOLS = r"(?i)developer tools access|take control of another process"


def user_only_text(t):
    """True if a NEEDS-USER reason is really something only the user can do (sign-in, payment...)."""
    return bool(re.search(SIGNIN, t or "")) and not re.search(DEVTOOLS, t or "")


_DEVTOOLS_AS = """tell application "System Events"
 if not (exists process "SecurityAgent") then return "none"
 set out to ""
 repeat with w in windows of process "SecurityAgent"
  try
   set out to out & (value of static texts of group 1 of w as text) & "|"
  end try
 end repeat
 if out contains "Developer Tools Access" then
  set frontmost of process "SecurityAgent" to true
  delay 0.5
  key code 53
  return "dismissed " & out
 end if
 return "other " & out
end tell"""


def dismiss_devtools_prompt():
    """Cancel a leftover 'Developer Tools Access' password dialog (Escape) while the user is away; it is caused by
    the lab's own debugger calls and only the user could type the password. At most every 5 min."""
    if not (Q / "lab/AWAY").exists() or time.time() - _LAB_NOTE.get("devtools", 0) < 300:
        return False
    _LAB_NOTE["devtools"] = time.time()
    if subprocess.run(["pgrep", "-x", "SecurityAgent"], capture_output=True).returncode:
        return False
    try:
        r = subprocess.run([sys.executable, str(LAB_TOOL), "ui", _DEVTOOLS_AS], capture_output=True, text=True, timeout=60)
    except Exception:
        return False
    if "dismissed" in r.stdout:
        log("lab: dismissed a macOS 'Developer Tools Access' password dialog (left by a debugger attach)")
        return True
    return False
LAB_NONUI = """cwd: ~/claude-queue/lab
The lab handed {name} (Steam app {appid}) to the user for something that is neither a legal agreement nor a sign-in:
"{why}". A script must do it instead. UI clicking is unavailable (osascript has no Accessibility grant; never request,
grant or work around that permission). Find and implement a non-UI route in ~/claude-queue/tools/game-lab.py that works for
every game with the same blocker. If the reason above is empty, first find the blocker from lab/{appid}/ results and shots.
For Steam's launch-option chooser, candidates: preset the launch option in Steam's own config (localconfig.vdf or per-app
settings; edit only while Steam is closed, back the file up first), `steam://launch/<appid>/dialog` once a default is set,
`steam -applaunch <appid>`. Research first (Valve developer wiki, SteamDB, GitHub tools that edit localconfig.vdf).
Work only while `game-lab.py can-run` prints ok and no lab download is running. Prove it on {appid}: it launches and a
result has fps. If it works: delete lab/{appid}/NEEDS-USER, set the game's status in lab/state.json to "retry" (the lab
re-tests it), update NEEDS-USER.md, knowledge/steam-launch-option-dialog.md and tests/tests.list. If no route exists,
record why in that knowledge file."""


LAB_POLISH_CAP = 3  # attempts on a game that already counts (>= 30 fps) while an uncounted game waits
LAB_CAP = 6  # attempts per game per round; then park it, uninstall, and come back after LAB_PARK_DAYS with fresh research


LAB_PARK_DAYS = 3


def lab_sweep_pending(appid):
    """A sweep for this game is queued or running. 2026-11-10 oversee: lab runs at 21:17 and 21:22 each paid Claude only to
    say "a sweep is queued, not launching" (LAB_CONTINUE re-queued the 2nd). The sweep is the next step; wait for it.
    maybe_lab() re-queues a test task once the sweep has run."""
    d = Q / "lab" / str(appid)
    # 2026-11-12: the local worker holds a game's sweeps while its newest run still deferred start-screen presses (KCD2
    # EULA); counting those as pending deferred the lab retry that has to get past the screen = deadlock.
    held = False
    try:
        _r = sorted(d.glob("result-*.json"))
        held = bool(_r and json.loads(_r[-1].read_text()).get("ingame_deferred"))
    except Exception:
        pass
    if not held and list((d / "sweeps").glob("*.json.queue")):
        return True
    try:
        os.kill(int((d / ".sweep.lock").read_text().strip()), 0)
        return True
    except (OSError, ValueError):
        return False


def lab_retry_is_new(appid, text):
    """Enforced, not prompted: a lab retry is queued only if the attempt names a CHANGED: condition not tried before
    (a retry that changes nothing only reproduces the failure). Two refusals in a row park the game."""
    m = re.findall(r"(?im)^\W*CHANGED:\s*(.+)$", text)
    key = re.sub(r"[^a-z0-9]+", " ", m[-1].lower()).strip() if m else ""
    try:
        lab = json.loads((Q / "lab/state.json").read_text())
        g = lab["games"][appid]
    except Exception:
        return True
    seen = g.setdefault("changes", [])
    # 'no config change this pass; research only' (1022310, 2026-11-03) is not a change: no run, no measurement.
    if re.match(r"(none|nothing|no (config |code |game |setting |runner )?(changes?|behaviou?r|launch|run)\b)", key) \
            or re.search(r"\b(only queued|was only queued|queue file only)\b", key):
        key = ""  # 2026-11-10: "no game behaviour, the sweep was only queued" passed as a change and bought a 2nd idle run
    if not key or key in seen:
        log(f"lab: {appid} retry refused: {'no CHANGED line' if not key else 'same change as before: ' + key[:80]}")
        g["refused_retries"] = g.get("refused_retries", 0) + 1
        g["force_deep"] = "retries stopped changing anything"  # escalate to a deep dive instead of moving on
        lab["games"][appid] = g
        (Q / "lab/state.json").write_text(json.dumps(lab, indent=1))
        return False
    g["refused_retries"] = 0
    seen.append(key[:200])
    lab["games"][appid] = g
    (Q / "lab/state.json").write_text(json.dumps(lab, indent=1))
    return True


DEEP_LAB = """cwd: ~/claude-queue/lab
Deep dive on {name} (Steam {appid}). The user's rule (2026-11-01): the lab stays on this game until it runs perfectly
(max performance, zero bugs), however long it takes; it never moves on because it ran out of ideas. Normal lab attempts
have stalled ({reason}). Your job is new, materially different approaches, then start the best one:
1. Read lab/{appid}/ (results, logs, notes), the knowledge/wiki/ page for this game and for each tool it uses (`python3 ~/claude-queue/tools/wiki.py ctx {appid}` prints them; open raw dumps only through the page's sources), GAME-COMPAT.md, and every CHANGED: line already tried
   (lab/state.json games.{appid}.changes). Hand big logs to `la`.
2. Find the root cause, not symptoms: decompile/inspect the failing module with Ghidra (ghidra-mcp) or radare2, trace
   Wine/DXMT/D3DMetal calls (WINEDEBUG, Metal capture), search upstream issues/commits (DXMT, Wine, CrossOver, GPTK,
   MoltenVK, ProtonDB/AppleGamingWiki, the engine's own bug trackers), compare NotProton vs CrossOver vs other builds.
3. Allowed fixes include patching and rebuilding DXMT/Wine/MoltenVK/DXVK locally, DLL overrides, shims, config/registry
   edits, game-file mods the game permits, or a native/source port. Never DRM, anti-cheat, licence or EULA bypass; never
   share fixes publicly.
4. Write lab/{appid}/APPROACHES.md: a ranked list (each: hypothesis, exact change, how to measure). Execute the top one
   now with `game-lab.py run {appid}` and record the result. Normal lab attempts then work down the list and add to it.
End with `CHANGED: <what you tried>`. Only if a hard blocker remains (anti-cheat, not owned, needs a sign-in) write
it into lab/{appid}/NEEDS-USER (sign-in only; accept EULAs yourself) or set the game "blocked" with the reason.
"""


def lab_repeat_nolaunch(appid, n=3):
    """Same wasted run, again: the last n lab results for a game are all 'no-launch' with the same cause (ICARUS 1149460,
    2026-11-01: 8 runs in a row, all 'launch-option-dialog', Play click never applied). Return that cause, else None."""
    res = sorted((Q / "lab" / appid).glob("result-*.json"))[-n:]
    if len(res) < n:
        return None
    causes = set()
    for f in res:
        try:
            d = json.loads(f.read_text())
        except Exception:
            return None
        if d.get("stage") != "no-launch" or not d.get("no_launch_cause"):
            return None
        causes.add(d["no_launch_cause"])
    return causes.pop() if len(causes) == 1 else None


def lab_stop_repeat_nolaunch(appid):
    """Stop requeueing a game whose last 3 runs all failed to launch with the same cause. Writes NEEDS-USER so the
    gate stays closed until the user clears it. Returns True when it stopped the retry."""
    cause = lab_repeat_nolaunch(appid)
    if not cause:
        return False
    d = Q / "lab" / appid
    d.mkdir(parents=True, exist_ok=True)
    note = (f"Stopped retrying: the last 3 lab runs had no launch, cause '{cause}'. Retrying the same way wastes usage.\n"
            "Steps: open Steam, start the game by hand once, pick the launch option that works (Play / DX11 or DX12),\n"
            "then delete this file. Pass: the next lab run presents frames.\n")
    if re.search(USER_ONLY, cause):
        (d / "NEEDS-USER").write_text(note)
        log(f"lab: {appid} stopped after 3 no-launch runs ({cause}); NEEDS-USER written")
        return True
    # not a EULA/sign-in: a launch-option chooser is for a script to fix (NEEDS-USER would hand the user a non-blocker)
    (d / "NO-LAUNCH.md").write_text(note)
    if not list((Q / "tasks").glob(f"*-nonui-{appid}.md")) + list((Q / "running").glob(f"*-nonui-{appid}.md")):
        try:
            name = json.loads((Q / "lab/state.json").read_text())["games"].get(appid, {}).get("name", appid)
        except Exception:
            name = appid
        (Q / "tasks" / f"{datetime.now():%Y%m%d-%H%M}-nonui-{appid}.md").write_text(
            LAB_NONUI.format(name=name, appid=appid, why=f"no launch x3: {cause}"))
    log(f"lab: {appid} stopped after 3 no-launch runs ({cause}); NO-LAUNCH.md written, non-UI fix task queued")
    return True


def lab_counted(appid, base=None):
    """True when a lab result for the game already counts on SCOREBOARD.md (frames presented, avg >= 30 fps; same rule as
    tools/scoreboard.py)."""
    for f in ((base or Q / "lab") / appid).glob("result-*.json"):
        try:
            r = json.loads(f.read_text())
        except Exception:
            continue
        if (r.get("fps_samples") or 0) > 0 and (r.get("fps_avg") or 0) >= 30:
            return True
    return False


def lab_round_start(g):
    """Start of the game's current lab round as YYYYMMDD-HHMMSS. "round_since" is set only when the runner picks the game;
    "started" is also rewritten by game-lab.py on every re-download, which reset the LAB_CAP count (Underworlds
    2026-11-04 17:17-21:14: 7 polishing runs at 58 fps while 8 uncounted games waited)."""
    st = str(g.get("round_since") or g.get("started") or "")
    return st[:19].replace("-", "").replace("T", "-").replace(":", "")


def lab_priority(k, _cache={}):
    """Lab priority score of a game (lower first), from game-lab.py score_risk: Windows-only games that do not run on this
    Mac first, best-loved first (user rule 2026-11-05). Cached in lab/priority.json; unknown games score 50."""
    try:  # the user's own pick (lab/FOCUS) beats every score
        if k in (Q / "lab/FOCUS").read_text().split():
            return -100
    except Exception:
        pass
    pf = Q / "lab/priority.json"
    if not _cache:
        try:
            _cache.update(json.loads(pf.read_text()))
        except Exception:
            _cache["_"] = 0
    if k not in _cache:
        try:
            import importlib.util as ilu
            spec = ilu.spec_from_file_location("game_lab", str(LAB_TOOL))
            gl = ilu.module_from_spec(spec); spec.loader.exec_module(gl)
            info = gl.full_info(k)
            _cache[k] = gl.score_risk(info, False)[0] if info else 50
        except Exception:
            return 50
        try:
            pf.write_text(json.dumps(_cache, indent=1))
        except Exception:
            pass
    return _cache[k]


def lab_uncounted_waiting(lab, counted=None):
    """Retry games that do not count on SCOREBOARD.md yet, so a slot spent on them can raise the >= 30 fps count."""
    return [k for k, x in lab.get("games", {}).items()
            if str(x.get("status", "")).startswith("retry") and not (counted or lab_counted)(k)]


def lab_polish_problems(lab=None, counted=None, attempts=None):
    """A counted game kept the slot past 2x LAB_POLISH_CAP in one round while uncounted games waited."""
    try:
        lab = lab if lab is not None else json.loads((Q / "lab/state.json").read_text())
    except Exception:
        return []
    act = lab.get("active")
    if not act or act in lab_focus_ids() or not (counted or lab_counted)(act) or not lab_uncounted_waiting(lab, counted):
        return []
    if attempts is None:
        since = lab_round_start(lab["games"].get(act, {}))
        attempts = sum(1 for f in (Q / "done").glob(f"*-lab-{act}.md") if f.name[:15] >= since[:15]) if since else 0
    if attempts <= 2 * LAB_POLISH_CAP:
        return []
    return [f"lab polishing too long: {act} already >= 30 fps, {attempts} attempts this round while uncounted games "
            "wait; lab_park_if_capped should hold it after LAB_POLISH_CAP"]


def lab_set(**kv):
    """Set top-level keys in lab/state.json (reloaded: game-lab.py install rewrites the file)."""
    try:
        lab = json.loads((Q / "lab/state.json").read_text())
        lab.update(kv)
        (Q / "lab/state.json").write_text(json.dumps(lab, indent=1))
    except Exception:
        pass


def lab_stagnation_problems(lab=None, counted=None, attempts=None):
    """The active game already counts (>= 30 fps) and games wait, yet it kept the slot for 3+ rounds: the yield in
    lab_park_if_capped is not firing (2026-11-03 15:20 - 11-04 04:40: 13 h, ~30 runs on Underworlds at 57 fps while
    9 retry games waited and the >= 30 fps count stayed 3)."""
    try:
        lab = lab if lab is not None else json.loads((Q / "lab/state.json").read_text())
    except Exception:
        return []
    act = lab.get("active")
    if not act or not any(str(g.get("status", "")).startswith("retry") for g in lab.get("games", {}).values()):
        return []
    if not (counted or lab_counted)(act) or act in lab_focus_ids():  # a pinned game keeps the slot (user, 2026-11-05)
        return []
    g = lab["games"].get(act, {})
    # Only the rounds run while a retry game was waiting count: 1022310 ran 18 rounds before any retry game existed
    # (2026-11-04 check flagged it although the slot was never asked to be shared), so the count starts at waiting_since.
    since = str(g.get("waiting_since") or "")
    if not since:
        return []
    if attempts is None:
        since = since[:19].replace("-", "").replace("T", "-").replace(":", "")
        attempts = sum(1 for f in (Q / "done").glob(f"*-lab-{act}.md") if f.name[:15] >= since[:15])
    if attempts < 3 * LAB_CAP:
        return []
    return [f"lab slot not shared: {act} already >= 30 fps but kept the slot for {attempts} attempts while retry games "
            "wait; lab_park_if_capped should hold it (status 'held') and test the next game"]


def lab_park_if_capped(appid, reason=None):
    """The lab never parks a game for lack of a fix (user, 2026-11-01: stay until it works). Every LAB_CAP attempts, or
    when retries stop changing anything, queue an Opus max deep dive (DEEP_LAB). True while one is queued/running, so
    no normal attempt runs beside it; after it, normal attempts resume from lab/<id>/APPROACHES.md."""
    if list((Q / "tasks").glob(f"*-deep-{appid}-oversee.md")) + list((Q / "running").glob(f"*-deep-{appid}-oversee.md")):
        return True
    try:
        lab = json.loads((Q / "lab/state.json").read_text())
        g = lab["games"][appid]
    except Exception:
        return False
    since = lab_round_start(g)
    n = sum(1 for f in (Q / "done").glob(f"*-lab-{appid}.md") if f.name[:15] >= since[:15])
    force = g.pop("force_deep", None)
    # Share the slot (supervisor, 2026-11-04): a game that already counts (>= 30 fps) is not dropped, it is held
    # installed and comes back right after the next game's round; broken games still keep the slot (user rule
    # 2026-11-01). Underworlds held the slot 13 h at 57 fps while 9 retry games waited and the count stayed 3.
    waiting = [k for k, x in lab["games"].items() if str(x.get("status", "")).startswith("retry")]
    unc = lab_uncounted_waiting(lab)
    waiting = unc + [k for k in waiting if k not in unc]
    # a game that already counts gives the slot to a not-yet-working game at once (user rule 2026-11-05)
    # never a pinned game (lab/FOCUS): it holds the slot until it WORKS; crash runs can still average >= 30 fps (DD2 was
    # held 2026-11-06 05:55 at 34 fps avg while crashing at 60-90 s, and lost 6.5 h until lab_focus_guard took it back)
    if lab.get("active") == appid and waiting and n >= (1 if unc else LAB_CAP) and lab_counted(appid) \
            and appid not in lab_focus_ids():
        g.update(status="held", held_at=time.time(), why=f"already >= 30 fps; slot shared with {waiting[0]} ({n} attempts this round)")
        lab["games"][appid], lab["active"], lab["next_pick"] = g, None, "new"
        (Q / "lab/state.json").write_text(json.dumps(lab, indent=1))
        for f in (Q / "tasks").glob(f"*-lab-{appid}.md"):
            f.unlink()
        log(f"lab: {appid} already >= 30 fps; held installed, slot goes to {waiting[0]}; it returns after that round")
        return True
    if not (force or reason or (n and n % LAB_CAP == 0 and g.get("deep_at") != n)):
        return False
    why = reason or force or f"{n} attempts without reaching perfect"
    # A game still presenting frames is working, not failing: never park it (ICARUS 1149460 was parked at 60 fps on
    # its main menu, 2026-11-01). game-lab.py hud reads the Metal HUD lines in notproton-wine.log.
    try:
        h = json.loads(subprocess.run(["python3", "-I", str(LAB_TOOL), "hud", appid], capture_output=True, text=True, timeout=60).stdout)
        recent = h.get("log_mtime", 0) > time.time() - 1800
    except Exception:
        h, recent = {}, False
    if recent and h.get("fps_samples"):
        # Status stays "testing": maybe_lab re-queues only "testing", and "launches" here left the active game's slot
        # empty for good (Underworlds, 2026-11-03 17:20 on). The frames note goes in "why".
        g.update(status="testing", why=f"presented frames ({h['fps_samples']} samples, avg {h.get('fps_avg')} fps); not parked")
        lab["games"][appid] = g
        (Q / "lab/state.json").write_text(json.dumps(lab, indent=1))
        log(f"lab: {appid} still presenting frames ({h.get('fps_avg')} fps avg); not parked")
        return False
    g["deep_at"], g["deep_runs"] = n, g.get("deep_runs", 0) + 1
    lab["games"][appid] = g
    (Q / "lab/state.json").write_text(json.dumps(lab, indent=1))
    for f in (Q / "tasks").glob(f"*-lab-{appid}.md"):
        f.unlink()
    (Q / "tasks" / f"{datetime.now():%Y%m%d-%H%M%S}-deep-{appid}-oversee.md").write_text(
        DEEP_LAB.format(name=g.get("name"), appid=appid, reason=why))
    log(f"lab: {appid} deep dive #{g['deep_runs']} queued (opus max): {why}")
    return True


def _hid_idle_min():
    """Minutes since real keyboard/mouse input. ioreg HIDIdleTime is reset every ~0.2 s by virtual HID devices (Steam's
    virtual controller, VirtualHIDControl) and read 0 all day on 2026-11-03; CGEventSource counts input events only."""
    try:
        import ctypes
        cg = ctypes.CDLL("/System/Library/Frameworks/CoreGraphics.framework/CoreGraphics")
        f = cg.CGEventSourceSecondsSinceLastEventType
        f.restype, f.argtypes = ctypes.c_double, [ctypes.c_int32, ctypes.c_uint32]
        v = f(1, 0xFFFFFFFF)  # kCGEventSourceStateHIDSystemState, kCGAnyInputEventType
        if v >= 0:
            return v / 60
    except Exception:
        pass
    try:
        out = subprocess.run(["ioreg", "-c", "IOHIDSystem"], capture_output=True, text=True).stdout
        return int(re.search(r'"HIDIdleTime" = (\d+)', out).group(1)) / 6e10
    except Exception:
        return 0


LAB_BOTTLE_RE = re.compile(r"/bottles-cx/|/dxmt230/scratch|/claude-queue/lab/")


def orphan_lab_wine(min_age=15):
    """Windows processes (C:\\...) older than min_age minutes while NO wineserver runs, whose open files are in a lab-owned
    bottle. Without a wineserver they can never finish. 2026-11-10: a probe bottle's hung wineboot/winedevice/services
    sat 80 min unseen because reap_stale_lab_wine only runs when no game is active (DD2 is pinned, always active).
    Never matches the user's own games: only lab-owned paths count."""
    ps = subprocess.run(["ps", "-axo", "pid=,etime=,command="], capture_output=True, text=True).stdout
    if re.search(r"^\s*\d+\s+\S+\s+\S*wineserver(-x86|-arm64)?( |$)", ps, re.M):
        return []
    out = []
    for line in ps.splitlines():
        m = re.match(r"\s*(\d+)\s+(\S+)\s+(C:\\\S*)", line)
        if not m:
            continue
        et = m.group(2).replace("-", ":").split(":")
        mins = sum(int(x) * f for x, f in zip(reversed(et), (1 / 60, 1, 60, 1440)))
        if mins < min_age:
            continue
        if LAB_BOTTLE_RE.search(_open_files(m.group(1), m.group(3))):
            out.append((int(m.group(1)), mins, m.group(3)[:60]))
    return out


_LSOF_CACHE = {}


def _open_files(pid, ident, ttl=600):
    """lsof -p of one process, cached 10 min per pid+command. lsof on a Wine process takes 3-8 s (the user's own
    CrossOver bottle has ~9 of them) and health_problems() asks 6 times per --selftest run, which blew its 120 s limit
    (2026-11-18). A pid reused by a different program has a different command, so it gets a fresh lookup."""
    key = (pid, ident)
    hit = _LSOF_CACHE.get(key)
    if hit and time.time() - hit[0] < ttl:
        return hit[1]
    try:
        lf = subprocess.run(["lsof", "-p", pid], capture_output=True, text=True, timeout=20).stdout
    except subprocess.TimeoutExpired:
        lf = ""  # unknown counts as not lab-owned: the reaper must never kill a process it cannot attribute
    _LSOF_CACHE[key] = (time.time(), lf)
    return lf


def reap_orphan_lab_wine():
    procs = orphan_lab_wine()
    for pid, mins, exe in procs:
        try:
            os.kill(pid, signal.SIGKILL)
        except OSError:
            pass
    if procs:
        log(f"lab: killed {len(procs)} orphan lab-bottle Wine process(es) with no wineserver: "
            + ", ".join(f"{pid} {exe} {mins:.0f} min" for pid, mins, exe in procs[:4]))


def reap_stale_lab_wine(lab):
    """A lab run that ends without closing its game blocked every install for hours (Emily is Away, 2026-10-31).
    Called only between tasks. A lab game's exe is killed after 10 min when no lab task is running it (parked/finished
    games included), at any time. Wine nobody can attribute to a lab game (helpers) still waits for the user to be away/idle.
    Before this, a parked ICARUS Wine blocked installs from 09:07 for hours: the idle gate (30 min) never opened while the
    user worked, and the 60-min rule counted the still-'active' parked game as in use."""
    idle_ok = (Q / "lab/AWAY").exists() or _hid_idle_min() > 30
    ps = subprocess.run(["ps", "-axo", "pid=,etime=,command="], capture_output=True, text=True).stdout
    for line in ps.splitlines():
        m = re.match(r"\s*(\d+)\s+(\S+)\s+(.*)", line)
        if not m or ".exe" not in m.group(3).lower():
            continue
        et = m.group(2).replace("-", ":").split(":")
        mins = sum(int(x) * f for x, f in zip(reversed(et), (1 / 60, 1, 60, 1440)))
        if mins < 10:
            continue
        hit = next((k for k in lab.get("games", {}) if re.search(rf"common[\\/]+{k}[\\/]|launchers/{k}/", m.group(3))), None)
        # busy: a lab task, a deep dive, a baseline, or any live `game-lab.py run <id>` (a deep dive's own runs were
        # killed as "left running" twice on 2026-11-06 while DD2 sat on its menu on Mullion)
        # A task file in running/ only covers a young game: a deep dive's background `game-lab.py run` died with its
        # session while DD2 kept running 4 h (2026-11-09 20:56 -> 11-10 01:03) because the deep task stayed in running/
        # (re-queued). game-lab.py run / sweep runs last <= ~30 min, so a task-held game older than 60 min with no live
        # `game-lab.py run <id>` process is an orphan.
        task_held = bool(list((Q / "running").glob(f"*-lab-{hit}.md"))) or bool(list((Q / "running").glob(f"*-deep-{hit}-*.md")))
        busy = bool(hit) and ((task_held and mins < 60)
                              or bool(baseline_alive(hit))
                              or bool(re.search(rf"game-lab\.py run {hit}( |$)", ps, re.M)))
        if busy or (not hit and not idle_ok):
            continue
        # a parked/finished game nobody tests any more blocked installs for 50+ min (ICARUS 2026-11-01): 10 min is enough
        if hit is None and mins < 60:
            continue
        if not hit and not re.search(r"regsvr32|winecfg|wineboot", m.group(3), re.I):
            continue
        if hit:
            subprocess.run([sys.executable, str(LAB_TOOL), "stop", hit], capture_output=True, timeout=120)
        subprocess.run(["pkill", "-9", "-f", r"^[^ ]*wineserver( |$)|wine64-preloader|wineserver-arm64"])
        subprocess.run(["pkill", "-9", "-f", r"\.exe( |$)"])
        log(f"lab: killed Wine left running {mins:.0f} min by an earlier run ({hit or 'helper'}: {m.group(3)[:80]})")
        return


def lab_keep_ids():
    """User-protected installs (lab/KEEP: one appid per line, # comments): never uninstalled by the lab."""
    try:
        return {l.split("#")[0].strip() for l in (Q / "lab/KEEP").read_text().splitlines() if l.split("#")[0].strip()}
    except Exception:
        return set()


def lab_task_ids():
    """Appids named in the file names or first 2 KB of queued/running tasks (their game must stay installed)."""
    ids = set()
    for d in ("tasks", "running"):
        for f in (Q / d).glob("*.md"):
            try:
                ids |= set(re.findall(r"(?<!\d)(\d{5,8})(?!\d)", f.name + f.read_text(errors="ignore")[:2048]))
            except Exception:
                pass
    return ids


def sweep_lab_installs(lab, state):
    """Only the game under test may be installed. Uninstall every other game the lab installed (parked, blocked,
    blocked-user, done...); retry installs bring a game back when it is its turn. Games the user installed are never
    touched (game-lab.py refuses them). One per cycle, since each uninstall restarts Steam. True if it removed one."""
    act = lab.get("active")
    apps = Path.home() / "Library/Application Support/Steam/steamapps"
    for k, g in lab.get("games", {}).items():
        # 2026-11-13 user: a game stays installed only while it is being tested. "held" games are no longer kept
        # (they come back via the retry-parked reinstall path); kept: the active game, pinned (FOCUS), lab/KEEP
        # (user-protected, e.g. DD2 with the user's save) and games a queued/running task still names.
        if k == act or k in lab_focus_ids() or k in lab_keep_ids() or k in lab_task_ids() \
                or not g.get("installed_by_lab") or not (apps / f"appmanifest_{k}.acf").exists():
            continue
        r = subprocess.run([sys.executable, str(LAB_TOOL), "uninstall", k], capture_output=True, text=True)
        msg = (r.stdout or r.stderr).strip()[:160]
        if r.returncode == 0:
            log(f"lab: removed {k} ({g.get('name')}, {g.get('status')}): only the tested game stays installed. {msg}")
            return True
        if time.time() - state.get("sweep_logged", 0) > 3600:
            state["sweep_logged"] = time.time()
            log(f"lab: could not remove {k} yet: {msg}")
        return False
    return False



def lab_focus_ids():
    try:
        return (Q / "lab/FOCUS").read_text().split()
    except Exception:
        return []


def lab_focus_guard(lab):
    """User's pinned games (lab/FOCUS) are never blocked, parked or dropped (user, 2026-11-05: the lab blocked and
    uninstalled Dragon's Dogma 2 after one deep dive). A pinned game that got any such status goes back to retry, and
    takes the slot from a non-pinned active game as soon as no task for that game is running. True if it changed state."""
    foc = [k for k in lab_focus_ids() if k in lab.get("games", {})]
    changed = False
    for k in foc:
        g = lab["games"][k]
        st = str(g.get("status", ""))
        mark = Q / "lab" / k / "NEEDS-USER"
        if st == "blocked-user" and mark.exists() and user_only_text(mark.read_text(errors="ignore")):
            continue  # a real sign-in only the user can do
        if st in ("blocked", "blocked-user", "parked", "held", "done", "not-owned-or-unavailable", "download-stalled") \
                or (st.startswith("retry") and False):
            g.setdefault("unblocked", []).append({"t": datetime.now().isoformat(timespec="seconds"), "was": st,
                                                  "why": str(g.get("blocked_reason") or g.get("why") or "")[:300]})
            for f in ("blocked_reason", "parked_until", "why"):
                g.pop(f, None)
            g["status"] = "retry"
            g["force_deep"] = True  # next round starts with a fresh deep dive on what was not tried
            if mark.exists():  # else the next test pass finds the marker and blocks the game again
                mark.rename(mark.with_name(f"NEEDS-USER.undone-{datetime.now():%Y%m%d-%H%M}"))
            changed = True
            log(f"lab: {k} ({g.get('name')}) is pinned in lab/FOCUS; status '{st}' undone, back to retry")
    act = lab.get("active")
    want = next((k for k in foc if str(lab["games"][k].get("status", "")).startswith("retry")), None)
    if want and act and act not in foc:
        busy = list((Q / "running").glob(f"*-{act}*.md"))
        if not busy:
            for f in (Q / "tasks").glob(f"*-{act}*.md"):
                f.unlink()
            lab["games"][act]["status"] = "retry"
            lab["active"] = None
            changed = True
            log(f"lab: {act} gives the slot to pinned {want}; it returns to the retry list")
    if changed:
        (Q / "lab/state.json").write_text(json.dumps(lab, indent=1))
    return changed


def named_game_tasks(appid, dirs=("tasks", "running")):
    """Queued/running game-lane tasks other than the generic *-lab-<appid>.md that mention this appid."""
    out = []
    for d in dirs:
        for f in (Q / d).glob("*.md"):
            if f.name.endswith(f"-lab-{appid}.md"):
                continue
            try:
                body = f.read_text(errors="ignore")
            except OSError:
                continue
            if appid in body and lane_of(f.name, body) == "G" and not WILD_RE.search(f.name):
                out.append(f)
    return out


def maybe_lab(state):
    """One game at a time: install an owned Windows game, wait for the download, queue Claude to test/fix it."""
    try:  # 2026-11-19: reap BEFORE the PAUSE return; orphans sat 32 h while lab/PAUSE was on
        reap_orphan_lab_wine()  # runs while the pinned game is active too
    except Exception as e:
        log(f"orphan wine reap failed: {e}")
    if not LAB_TOOL.exists() or (Q / "lab/PAUSE").exists():
        return
    try:
        lab = json.loads((Q / "lab/state.json").read_text())
    except Exception:
        lab = {"active": None, "games": {}}
    py = sys.executable
    # Handed to the user for something that is not a EULA or a sign-in (e.g. Steam's launch-option chooser): queue one
    # task per game to find a non-UI route, one at a time. Hard limit in code: the lab must not leave clicks to the user.
    if not list((Q / "tasks").glob("*-nonui-*.md")) + list((Q / "running").glob("*-nonui-*.md")):
        for k, g in lab.get("games", {}).items():
            mark = Q / "lab" / k / "NEEDS-USER"
            if g.get("status") != "blocked-user" or not mark.exists() or g.get("nonui_task"):
                continue
            why = mark.read_text(errors="ignore").strip()[:300]
            # legal agreements: standing user permission to accept (2026-11-04); the lab clicks Accept itself
            if re.search(AGREEMENT, why) and not re.search(SIGNIN, why):
                mark.rename(mark.with_name("NEEDS-USER.cleared-eula"))
                g["status"] = "retry"; g.pop("nonui_task", None)
                (Q / "lab/state.json").write_text(json.dumps(lab, indent=1))
                log(f"lab: {k} NEEDS-USER was an agreement ('{why[:40]}'); cleared, lab will accept it itself")
                continue
            if re.search(USER_ONLY, why):
                continue
            g["nonui_task"] = time.time()
            (Q / "lab/state.json").write_text(json.dumps(lab, indent=1))
            (Q / "tasks" / f"{datetime.now():%Y%m%d-%H%M}-nonui-{k}.md").write_text(
                LAB_NONUI.format(name=g.get("name"), appid=k, why=why or "(no reason written)"))
            log(f"lab: {k} was left to the user for '{why[:60]}'; queued a non-UI fix task")
            break
    dismiss_devtools_prompt()
    lab_focus_guard(lab)
    act = lab.get("active")
    # waiting_since: when a retry game first waited behind the active game (cleared when none waits). lab_stagnation_problems
    # counts the rounds from it, so the check and lab_park_if_capped agree on what "not shared" means.
    if act and act in lab.get("games", {}):
        g_w = lab["games"][act]
        waiting_now = any(str(x.get("status", "")).startswith("retry") for k, x in lab["games"].items() if k != act)
        if waiting_now and not g_w.get("waiting_since"):
            g_w["waiting_since"] = datetime.now().isoformat(timespec="seconds")
            (Q / "lab/state.json").write_text(json.dumps(lab, indent=1))
        elif not waiting_now and g_w.get("waiting_since"):
            g_w.pop("waiting_since")
            (Q / "lab/state.json").write_text(json.dumps(lab, indent=1))
    if act:
        state.pop("lab_idle_since", None)
        # the install gate below is never reached while a game is active (every active branch returns), so a
        # "blocked" flag left from an old wait stayed set for 2793 min (2026-11-07 08:25 -> 11-10 05:33): clear it here
        state.pop("lab_blocked_since", None)
    else:
        state.setdefault("lab_idle_since", time.time())
    if act:
        g = lab["games"].get(act, {})
        if g.get("status") == "downloading":
            done = subprocess.run([py, str(LAB_TOOL), "progress", act], capture_output=True).returncode == 0
            if done:
                g["status"] = "testing"
                lab["games"][act] = g
                (Q / "lab/state.json").write_text(json.dumps(lab, indent=1))
                (Q / "tasks" / f"{datetime.now():%Y%m%d-%H%M}-lab-{act}.md").write_text(
                    LAB_TASK.format(name=g.get("name"), appid=act) + LAB_BASELINE_NOTE.format(appid=act))
                log(f"lab: {act} downloaded; test task queued")
                lab_baseline(act, "download finished")
            elif not steam_up():
                # Steam crashed at 12:11 on Oct 31 ("Shutdown" after a broken pipe) with Tower of Fantasy 40 of 108 GB in;
                # nothing restarted it, and 3 h later the lab dropped the game as "stalled". Restart Steam instead.
                # 2026-11-04: `open -a Steam` fails with LaunchServices error -600 for /Applications/Steam.app (NotProton
                # build), so the restart never worked. The client binary in Application Support starts fine when run directly.
                # Later on Nov 4 that direct-binary fallback started Steam without NotProton's dylib: no compat tools, so
                # Crime Scene Cleaner "installed" as an empty folder (0 depots) and Warhammer lost its depot. The -600 came
                # from an orphaned gameoverlayui holding /Applications/Steam.app; `game-lab.py steam-start` kills such
                # orphans and only ever starts the /Applications bootstrapper (which injects notproton.dylib).
                subprocess.run([py, str(LAB_TOOL), "steam-start"], capture_output=True, timeout=60)
                log(f"lab: Steam was not running during the {act} download; restarted it")
            else:
                started = datetime.fromisoformat(g.get("started")).timestamp()
                try:
                    m = json.loads(subprocess.run([py, str(LAB_TOOL), "progress", act], capture_output=True,
                                                  text=True).stdout.strip().splitlines()[-1])
                except Exception:
                    m = {}
                # Steam's content_log is the truth: the .acf byte counter stays 0 while downloading (Lost Ark, Oct 31,
                # was killed as 'not owned' 50 min into a 131 GB download at ~370 Mbps). Not started after 15 min =
                # not owned; a started download is only dropped if Steam logged nothing for it for 2 h.
                idle = m.get("steam_last_activity_min")
                # Steam can stop a download by itself (Tower of Fantasy, Nov 1 01:36: 'Staged file validation failed' ->
                # Update Paused); the lab then waited on its 2 h stall timer and would have deleted 31 GB. Resume it
                # (keeps the data) up to 3 times, then give the game up.
                if m.get("steam_failed") and (m.get("steam_failed_min") or 0) >= 10:
                    if g.get("resumes", 0) < 3:
                        r = subprocess.run([py, str(LAB_TOOL), "resume", act], capture_output=True, text=True)
                        out = (r.stdout + r.stderr).strip()[-120:]
                        if "resumed" in out or time.time() - _LAB_NOTE.get("resume", 0) > 3600:  # "not now" at most hourly
                            _LAB_NOTE["resume"] = time.time()
                            log(f"lab: Steam stopped the {act} download ('{m['steam_failed']}'); resume: {out}")
                        return
                    m, idle = {"steam_started": True}, 999  # 3 resumes failed: drop it as stalled below
                    started = 0
                why = ("never started downloading (not owned?)" if m and not m.get("steam_started")
                       and time.time() - started > 15 * 60 else
                       f"download stalled ({idle} min without Steam activity)" if m.get("steam_started")
                       and idle is not None and idle > 120 and time.time() - started > 3 * 3600 else "")
                if why:
                    subprocess.run([py, str(LAB_TOOL), "uninstall", act], capture_output=True)
                    lab = json.loads((Q / "lab/state.json").read_text())
                    lab["games"][act]["status"] = "not-owned-or-unavailable" if "owned" in why else "download-stalled"
                    (Q / "lab/state.json").write_text(json.dumps(lab, indent=1))
                    log(f"lab: {act} {why}; removed")
        elif g.get("status") in ("testing", "launches", "runs"):  # an active game is under test whatever its last label
            # A test task that found the Mac busy ends without LAB_CONTINUE; queue it again once the Mac is free.
            queued = list((Q / "tasks").glob(f"*-lab-{act}.md")) + list((Q / "running").glob(f"*-lab-{act}.md"))
            # named game tasks for this game (e.g. *-lab-dd2-final-*) own the next runs: a generic test task queued beside
            # them ran 5 times in 5 min on 2026-11-11, each saying "the named tasks own the runs" (~$0.6 wasted)
            queued += named_game_tasks(act)
            # 2026-11-13: finished test games must be removed even while another game is active (the sweep below
            # was only reached with no active game, so 6 finished games stayed installed). Only when no lane runs.
            if not any((Q / "running").iterdir()) and sweep_lab_installs(lab, state):
                return
            mk = Q / "lab" / act / "NEEDS-USER"
            if mk.exists() and act in lab_focus_ids() and not user_only_text(mk.read_text(errors="ignore")):
                # pinned game: only a real sign-in may take it off the slot; anything else is the lab's next problem
                why = mk.read_text(errors="ignore").strip()[:120]
                mk.rename(mk.with_name(f"NEEDS-USER.undone-{datetime.now():%Y%m%d-%H%M}"))
                dismiss_devtools_prompt() if re.search(DEVTOOLS, why) else None
                log(f"lab: pinned {act} wrote NEEDS-USER '{why[:60]}' (not a sign-in); marker archived, game stays active")
            if mk.exists():
                # blocked on something only the user can do (see NEEDS-USER.md): free the lab slot so other games get tested;
                # the sweep uninstalls it (only the tested game stays installed); delete the marker and set its status back to "testing"/active to resume
                g["status"] = "blocked-user"
                lab["active"] = None
                lab["games"][act] = g
                (Q / "lab/state.json").write_text(json.dumps(lab, indent=1))
                for f in (Q / "tasks").glob(f"*-lab-{act}.md"):
                    f.unlink()  # Marvel Rivals ran 2 extra test+verify rounds after it was handed to the user
                log(f"lab: {act} blocked on the user; lab slot freed for the next game")
                return
            if not queued and lab_park_if_capped(act):
                return
            if not queued and (list((Q / "lab").glob("*/sweeps/*.json.queue")) or lab_sweep_pending(act)):
                # queued unattended sweeps start only while no lab task runs; re-queuing here starved them for 2 h (2026-11-09)
                return
            cr = subprocess.run([py, str(LAB_TOOL), "can-run"], capture_output=True, text=True) if not queued else None
            blk = Q / "lab/run-blocked.txt"
            if cr is not None and cr.returncode != 0:
                # The Mac is busy (user active, a game running...): say so, so a silent gate is not mistaken for a dead slot
                blk.write_text(cr.stdout.strip()[:200])  # rewritten each pass: its mtime says "blocked as of now"
                if time.time() - _LAB_NOTE.get("runblock", 0) > 3600:
                    _LAB_NOTE["runblock"] = time.time()
                    log(f"lab: {act} test task waiting: {cr.stdout.strip()[:120]}")
            elif blk.exists():
                blk.unlink()
            if cr is not None and cr.returncode == 0:
                (Q / "tasks" / f"{datetime.now():%Y%m%d-%H%M}-lab-{act}.md").write_text(
                    LAB_TASK.format(name=g.get("name"), appid=act))
                log(f"lab: {act} test task re-queued")
        return
    reap_stale_lab_wine(lab)
    if sweep_lab_installs(lab, state):
        return
    chk = subprocess.run([py, str(LAB_TOOL), "can-install"], capture_output=True, text=True)
    if chk.returncode != 0:
        state.setdefault("lab_blocked_since", time.time())
        state["lab_blocked_why"] = chk.stdout.strip()[:120]
        if time.time() - state.get("lab_blocked_logged", 0) > 3600:
            state["lab_blocked_logged"] = time.time()
            log(f"lab: waiting to install ({chk.stdout.strip()[:120]})")
        return
    state.pop("lab_blocked_since", None)
    # Tower of Fantasy sat at "testing" for 7 h after an uninstall while another game was active: nothing ever picks up a
    # non-active "testing" game. Park it so the normal parked -> retry path reinstalls it later.
    for k, g in lab["games"].items():
        if g.get("status") == "testing" and lab.get("active") != k \
                and not (Path.home() / f"Library/Application Support/Steam/steamapps/appmanifest_{k}.acf").exists() \
                and not list((Q / "tasks").glob(f"*-lab-{k}.md")) + list((Q / "running").glob(f"*-lab-{k}.md")):
            g.update(status="parked", parked_until=time.time() + LAB_PARK_DAYS * 86400, parks=g.get("parks", 0) + 1,
                     why="left at testing after it was uninstalled; retried later")
            (Q / "lab/state.json").write_text(json.dumps(lab, indent=1))
            log(f"lab: {k} was 'testing' but not active or installed; parked for a later retry")
    for k, g in lab["games"].items():
        if g.get("status") == "parked" and time.time() > g.get("parked_until", 0) and g.get("parks", 0) < 4:
            g["status"] = "retry-parked"
    retry = [k for k, g in lab["games"].items() if str(g.get("status", "")).startswith("retry")]
    # user rule 2026-11-05: games that do not run yet go first (they can go from nothing to working), each group in
    # priority order (Windows-only, best-loved first); polishing a game that already counts waits
    unc = sorted(lab_uncounted_waiting(lab), key=lab_priority)
    # user-pinned games (lab/FOCUS) come before everything (2026-11-06: uncounted Satisfactory took the slot ahead of
    # pinned DD2 every 30 min; lab_focus_guard handed the slot back, so the lab churned Satisfactory install/remove)
    pinned = [k for k in lab_focus_ids() if k in retry]
    # best-loved Windows-only first inside the uncounted group too (2026-11-11: state order put Cyberpunk, which has a
    # native Mac build (priority 22), before Kingdom Come II (2.8))
    unc = sorted((k for k in unc if k not in pinned), key=lab_priority)
    retry = pinned + unc + sorted((k for k in retry if k not in unc and k not in pinned), key=lab_priority)
    held = sorted((k for k, g in lab["games"].items() if g.get("status") == "held"),
                  key=lambda k: (lab_priority(k), lab["games"][k].get("held_at", 0)))
    if held and not unc and not pinned and (lab.get("next_pick") == "held" or not retry):
        k = held[0]
        if (Path.home() / f"Library/Application Support/Steam/steamapps/appmanifest_{k}.acf").exists():
            lab["active"], lab["next_pick"] = k, "new"
            lab["games"][k].update(status="testing", started=datetime.now().isoformat(), round_since=datetime.now().isoformat())
            (Q / "lab/state.json").write_text(json.dumps(lab, indent=1))
            log(f"lab: {k} back from hold ({lab['games'][k].get('name')}); polishing round")
        else:
            lab["games"][k]["status"] = "retry-parked"  # removed meanwhile (user?): the normal reinstall path
            (Q / "lab/state.json").write_text(json.dumps(lab, indent=1))
        return
    # best games first (user rule 2026-11-05): an untested game that outranks every waiting retry goes before them
    try:
        risk = json.loads((Q / "lab/first-run-risk.json").read_text())
        fresh = min((lab_priority(a) if lab_priority(a) == -100 else c["first_run_risk"] for a, c in risk.items()
                     if a not in lab["games"] and c.get("v") == 2), default=99)
    except Exception:
        fresh = 99
    if retry and fresh < lab_priority(retry[0]):
        log(f"lab: an untested game (priority {fresh}) outranks retry {retry[0]} ({lab_priority(retry[0])}); new game first")
        retry = []
    if retry:
        k = retry[0]
        if (Path.home() / f"Library/Application Support/Steam/steamapps/appmanifest_{k}.acf").exists():
            lab["active"], lab["games"][k]["status"], lab["next_pick"] = k, "testing", "held"
            # LAB_CAP counts attempts since "started"; without a reset a retried game counted its old attempts and was
            # re-parked after 0-4 fresh tries (ICARUS 2026-11-01: 2 old + 4 new = parked)
            lab["games"][k]["started"] = lab["games"][k]["round_since"] = datetime.now().isoformat()
            (Q / "lab/state.json").write_text(json.dumps(lab, indent=1))
            log(f"lab: retrying {k} ({lab['games'][k].get('why')})")
            return
        lab["games"][k]["status"] = "retry-install"
        (Q / "lab/state.json").write_text(json.dumps(lab, indent=1))
        del lab["games"][k]  # let install() treat it as new
        tmp = json.loads((Q / "lab/state.json").read_text()); tmp["games"].pop(k, None)
        (Q / "lab/state.json").write_text(json.dumps(tmp, indent=1))
        r = subprocess.run([py, str(LAB_TOOL), "install", k], capture_output=True, text=True)
        if r.returncode == 0:
            lab_set(next_pick="held")
        log(f"lab: re-install {k} for retry: {(r.stdout or r.stderr).strip()[:200]}")
        return
    out = subprocess.run([py, str(LAB_TOOL), "candidates", "1"], capture_output=True, text=True, timeout=1800).stdout.split()
    if out:
        r = subprocess.run([py, str(LAB_TOOL), "install", out[0]], capture_output=True, text=True)
        if r.returncode == 0:
            lab_set(next_pick="held")
        log(f"lab: install {out[0]}: {(r.stdout or r.stderr).strip()[:200]}")


def set_status(text):
    (Q / "status.txt").write_text(f"{datetime.now():%F %T} {text}\n")


def runner_downtime(now=None, logf=None, run_logs=None):
    """Seconds since the runner last showed life (newest of: last runner.log line, newest run jsonl, status.txt) when over
    35 min, else 0. A run streams to its jsonl and the watchdog kills a run silent for SILENCE_TIMEOUT (30 min), so a
    longer gap means the runner itself was dead (2026-11-05: died 04:35 mid-audit, next start 06:01, nothing logged)."""
    try:
        with open(logf or Q / "runner.log", "rb") as f:
            f.seek(max(0, f.seek(0, 2) - 4096))
            last = f.read().decode(errors="ignore").strip().splitlines()[-1]
        t = datetime.strptime(last[:19], "%Y-%m-%d %H:%M:%S").timestamp()
    except Exception:
        return 0
    for g in (run_logs if run_logs is not None else sorted((Q / "logs").glob("*.jsonl"), key=lambda x: x.stat().st_mtime)[-1:]
              + [Q / "status.txt"]):
        try:
            t = max(t, Path(g).stat().st_mtime)
        except Exception:
            pass
    gap = (now or time.time()) - t
    if gap < SILENCE_TIMEOUT + 300 or (Q / "PAUSE").exists():
        return 0
    return gap


def task_child_alive(f):
    """True if a claude process is still running this task's prompt (an orphan reparented after a runner kill)."""
    try:  # lanes write running/<task>.md.pid; two tasks with the same boilerplate head cannot be told apart by ps text
        pid = int(Path(str(f) + ".pid").read_text().strip())
        os.kill(pid, 0)
        return True
    except FileNotFoundError:
        pass
    except Exception:
        return False
    try:
        head = re.sub(r"\s+", " ", f.read_text(errors="ignore"))[:80]
        ps = subprocess.run(["ps", "-axww", "-o", "command="], capture_output=True, text=True, timeout=20).stdout
    except Exception:
        return True  # unsure: leave it
    # ps prints the prompt's newlines as the literal text "\012" (the file has real newlines): match both forms (2026-11-06:
    # a live self-fix run was reported as an orphan)
    return any("claude" in l and head in re.sub(r"\s+", " ", l.replace("\\012", " ")) for l in ps.splitlines())


# ---------- parallel lanes (user request 2026-11-08: "how about not testing one at a time") ----------
# Lane G runs at most ONE game-launching task (one GPU; fps is measured alone). Lanes S1..S3 run every other task
# concurrently with G and with each other; how many S lanes may start is set by lane_count() from the pace gate each loop.
# Each lane is a thread around one `claude -p`. Only the scheduler (main thread) loads/saves state.json; lanes send
# their state changes through LANE_UPDATES. game-lab.py run / sweep.py refuse when RUNNER_LANE starts with "S".
LANES = {}  # lane -> {"task", "t0", "claims", "sys", "overlapped"}
LANES_LK = threading.RLock()
LANE_UPDATES = queue.Queue()
LANE_START_GAP = 20  # s between lane starts: concurrent claude starts race on the OAuth token refresh
MAX_S_LANES = 3
LANE_S_MARGIN = (85.0, 93.0)  # no new system lane at 5h/week usage >= these (limit_risk margins assume ONE run climbing)
WILD_RE = re.compile(r"-(oversee|self-fix|self-review|memory-upkeep|speedup-triage)\.md$")
GAME_NAME_RE = re.compile(r"-lab-|-deep-\d|sweep|nonui|metalsharp|overlay-runs|baseline|benchmark|mlx|llamacpp|fex-lto|dxmt|mullion|crossover|d3dmetal")
GAME_BODY_RE = re.compile(r"game-lab\.py\s+run|sweep\.py\s+\d|steam://run")
HOT_RE = re.compile(r"(?:~/claude-queue/|\$HOME/claude-queue/|/Users/[^/\s]+/claude-queue/)?"
                    r"(tools/[\w.\-]+\.\w+|runner(?:\.next|\.lanes|\.good)?\.py|knowledge/notproton-overlay\.json)")


def lane_of(name, body=""):
    """'G' for a task that launches a game or measures performance, else 'S' (pure). Unsure -> G is the safe side for
    names; the game-lab.py/sweep.py refusal is the backstop for a body that slips through as S."""
    if "-deep-" not in name and WILD_RE.search(name):
        return "S"
    if "-eval-" in name and "-deep-" not in name and not GAME_BODY_RE.search(body or ""):
        return "S"  # 2026-11-11: scout tool evals named lab-eval-* (a "mods" repo) held lane G while 1091500 waited
    if "-build-" in name and not GAME_BODY_RE.search(body or ""):
        return "S"  # 2026-11-10: a DXMT+LLVM build held lane G 60+ min while the pinned game's tests waited
    if GAME_NAME_RE.search(name) or GAME_BODY_RE.search(body or ""):
        return "G"
    return "S"


def task_claims(name, body=""):
    """Files this task may edit (pure): hot shared files named in its text, plus '*' for audit-type tasks."""
    c = set()
    for m in HOT_RE.finditer(body or ""):
        f = m.group(1)
        c.add("runner.py" if re.fullmatch(r"runner(\.next|\.lanes|\.good)?\.py", f) else f)
    if "-deep-" not in name and WILD_RE.search(name):
        c.add("*")
    return c


def claims_conflict(cand, cand_lane, active):
    """True when a candidate task must wait for a running lane (pure). active: [(lane, claims)]."""
    for lane, cl in active:
        if cand_lane[:1] == "S" and lane[:1] == "S" and ("*" in cand or "*" in cl):
            return True  # audit-type tasks run only with no other system lane
        if (cand - {"*"}) & (cl - {"*"}):
            return True
    return False


AUTH_FAIL_RE = re.compile(r"(?i)not logged in|please run /login|invalid_grant|oauth session expired")
# claude -p ends at once with this when DNS/network is down (2026-11-11 02:47: 3 tasks filed to done/ unrun)
NET_FAIL_RE = re.compile(r"(?i)^\s*API Error:[^\n]{0,200}?(Can't reach the API|Connection error|timed out|ENOTFOUND|ECONNREFUSED|ECONNRESET|ETIMEDOUT|EAI_AGAIN)")


def lane_count(u, state, wait=0, gate=0):
    """How many system lanes the budget sustains right now (pure): 0 over the even line or near a stop line, 1 normally,
    up to 3 when well under the line (e.g. just after a reset). Never changes the 98/98 stop lines."""
    if wait > 0 or gate > 60 or over_limit(u) or state.get("lanes_off_until", 0) > time.time():
        return 0
    if u["five"][0] >= LANE_S_MARGIN[0] or u["week"][0] >= LANE_S_MARGIN[1]:
        return 0
    head = state.get("headroom", 0)
    if state.get("week_burn", 0) > state.get("week_sustainable", 1e9):
        return 1 if head > 0 else 0
    if head > 25 and u["five"][0] < 60 and u["week"][0] < 80:
        return MAX_S_LANES
    if head > 10:
        return 2
    return 1


AFTER_RE = re.compile(r"(?im)^after:\s*(.+)$")


def after_holds(path, others):
    """True while a task's 'after: <glob> ...' line (first 600 chars) still matches another queued/running task name (pure).
    2026-11-11: the DD2 close-out ran while its 3 prerequisite tasks were queued/running, said 'not run' and was filed done."""
    try:
        m = AFTER_RE.search(path.read_text(errors="ignore")[:600]) if hasattr(path, "read_text") else AFTER_RE.search(path[:600])
    except OSError:
        return False
    if not m:
        return False
    me = getattr(path, "name", "")
    return any(fnmatch.fnmatch(o, g) for g in m.group(1).split() for o in others if o != me)


NOOP_TURNS = 4      # a run that ended within this many turns did no real work
NOOP_RUNS = 3       # this many such runs in a row of one task chain ...
NOOP_HOLD = 45 * 60 # ... hold the chain this long after the last one
_NOOP_CACHE = {}


def _run_turns(f):
    """(num_turns, cost) from a run's stream-json log, cached by mtime; None if the run has no result line."""
    try:
        mt = f.stat().st_mtime
    except Exception:
        return None
    c = _NOOP_CACHE.get(f.name)
    if c and c[0] == mt:
        return c[1]
    r = None
    try:
        for l in f.read_text(errors="ignore").splitlines()[-5:]:
            if '"type":"result"' in l.replace(" ", ""):
                d = json.loads(l)
                r = (int(d.get("num_turns") or 0), float(d.get("total_cost_usd") or 0))
    except Exception:
        r = None
    _NOOP_CACHE[f.name] = (mt, r)
    return r


def noop_chain_holds(name, now=None):
    """2026-11-15 oversee: the self-requeuing triptych-integrate/-x86pc chains ran ~30 times in 90 min (every 1-3 min,
    3 turns, ~$0.09 each) because each run found the Antigravity lane's uncommitted files, stopped as told, and queued
    itself again. When the last NOOP_RUNS runs of a chain (same name minus the timestamp) each ended within NOOP_TURNS
    turns, the chain waits NOOP_HOLD after the last one instead of burning Claude usage on the same stop."""
    if name.endswith("-oversee.md") or "-rush-" in name:
        return False
    m = re.match(r"^\d{8}-\d{4}-(.+)\.md$", name)
    if not m:
        return False
    rx = re.compile(r"^\d{8}-\d{6}-\d{8}-\d{4}-" + re.escape(m.group(1)) + r"\.jsonl$")
    logs = sorted((f for f in (Q / "logs").glob("*-" + m.group(1) + ".jsonl") if rx.match(f.name)), key=lambda f: f.name)[-NOOP_RUNS:]
    if len(logs) < NOOP_RUNS:
        return False
    for f in logs:
        r = _run_turns(f)
        if not r or r[0] > NOOP_TURNS:
            return False
    last = logs[-1].stat().st_mtime
    try:  # task text edited after the last no-op run (a fix): let it run now
        if (Q / "tasks" / name).stat().st_mtime > last + 5:
            return False
    except Exception:
        pass
    return (now or time.time()) - last < NOOP_HOLD


def _due_tasks():
    others = [p.name for d in ("tasks", "running") for p in (Q / d).glob("*.md")]
    return sorted((t for t in (Q / "tasks").glob("*.md") if not task_not_yet_due(t.name) and not baseline_holds(t.name)
                   and not steam_busy_holds(t.name) and not after_holds(t, others)
                   and not noop_chain_holds(t.name)),
                  key=lambda p: (task_rank(p.name, time.time() - p.stat().st_mtime), p.stat().st_mtime))


def opus_week_zone():
    """True while the last usage reading has the week inside limit_risk()'s blind-kill zone (>= WEEK_STOP-3). An Opus
    audit/deep dive started there is stopped by the watchdog the first time a usage read fails: the DD2 deep dive was
    started and killed 3 times at week 96-97% on 2026-11-09 (~33% of a 5 h window spent, nothing kept)."""
    try:
        c = json.loads(USAGE_CACHE.read_text())
        week, wreset = c["u"]["week"]
        return week >= WEEK_STOP - 3 and (wreset or 0) > time.time()
    except Exception:
        return False



def task_not_owned(body):
    """2026-11-20 oversee: tasks for games we do not own (Arma Reforger, Mafia 2002, RE Requiem) each cost a Claude run
    + verify only to write 'not owned'. A task that is conditional on ownership and names Steam appids is checked
    with game-lab.py owned first (local data, no model). Returns a reason string if NONE of its appids is owned."""
    if not re.search(r"(?i)\b(own|owned|ownership)\b", body):
        return ""
    ids = set()
    for m in re.finditer(r"(?i)store\.steampowered\.com/app/(\d{3,8})|\bsteam[ (]*(?:app ?id[ :=]*)?(\d{4,8})\b|"
                         r"\bapp ?id[ :=]*(\d{4,8})\b", body):
        ids.add(next(g for g in m.groups() if g))
    if not ids or len(ids) > 3:
        return ""
    for i in ids:
        try:
            r = subprocess.run([sys.executable, str(Q / "tools/game-lab.py"), "owned", i],
                               capture_output=True, text=True, timeout=60)
        except Exception:
            return ""
        if r.returncode != 1:  # owned, or the check itself failed: let the task run
            return ""
    return "steam " + ",".join(sorted(ids)) + " not in library"

def pick_task(lane_kind):
    """Best due task for lane 'G' or 'S' that conflicts with no running lane; None otherwise. A wildcard task that must wait
    for the other system lanes reserves the slot (nothing behind it starts) so it cannot starve."""
    with LANES_LK:
        active = [(k, v["claims"]) for k, v in LANES.items()]
        mine = {v["task"] for v in LANES.values()}
    # 2026-11-15 oversee: after a runner crash the still-live oversee child (claims '*') was skipped at startup but not
    # tracked, so a second '*' task started beside it. Live children of an earlier runner keep their claims.
    for f in (Q / "running").glob("*.md"):
        if f.name not in mine and task_child_alive(f):
            cf = Path(str(f) + ".claims")
            cl = set(cf.read_text().split()) if cf.exists() else {"*"}
            active.append(("G-orphan" if lane_of(f.name)[:1] == "G" else "S-orphan", cl))
            if lane_kind == "G" and lane_of(f.name)[:1] == "G":
                return None  # one game lane, even across a runner restart
    no_opus = opus_week_zone()
    for t in _due_tasks():
        if no_opus and t.name.endswith("-oversee.md"):
            continue  # Opus-only task: wait for the weekly reset instead of being killed mid-run
        try:
            body = t.read_text(errors="ignore")
        except Exception:
            continue
        if lane_of(t.name, body)[:1] != lane_kind:
            continue
        _no = task_not_owned(body)
        if _no:
            try:
                shutil.move(t, Q / "done" / t.name)
                log(f"not owned, task skipped without a run: {t.name} ({_no})")
                with open(Q / "REPORT.md", "a") as r:
                    r.write(f"\n## {time.strftime('%Y-%m-%d %H:%M')} — {t.stem} (skipped, no model)\n\n"
                            f"Not owned ({_no}); tools/game-lab.py owned checked it. No run.\n")
            except Exception:
                pass
            continue
        if lane_kind == "G" and (Q / "lab/PAUSE").exists():
            # 2026-11-15 oversee: lab/PAUSE (user's Triptych project pause) did not stop lane G; an opus/high
            # "lab-test-findings" run on finished DD2 started at 03:05. Game tasks wait in tasks-held/ until restart.
            try:
                (Q / "tasks-held").mkdir(exist_ok=True)
                shutil.move(t, Q / "tasks-held" / t.name)
                log(f"lab/PAUSE: held game task {t.name}")
            except Exception:
                pass
            continue
        cl = task_claims(t.name, body)
        if claims_conflict(cl, lane_kind, active):
            if lane_kind == "S" and "*" in cl:
                return None
            continue
        return t
    return None


def lanes_active(kind=None):
    with LANES_LK:
        return [k for k in LANES if kind is None or k[:1] == kind]


def drain_updates(state):
    """Apply what finished lanes sent back (scheduler thread only). Returns True if a lane finished."""
    fin = False
    while True:
        try:
            d = LANE_UPDATES.get_nowait()
        except queue.Empty:
            return fin
        done = d.pop("_done", None)
        if done:
            fin = True
            state["current_tasks"] = [x for x in state.get("current_tasks", []) if x != done]
        state.update(d)


def _write_lanes_file():
    with LANES_LK:
        snap = {k: {"task": v["task"], "t0": v["t0"], "claims": sorted(v["claims"])} for k, v in LANES.items()}
    try:
        if not ("--selftest" in sys.argv or os.environ.get("RUNNER_SELFTEST_CHILD")):
            (Q / "logs/lanes.json").write_text(json.dumps(snap, indent=1))
        gm = Q / "lab/.lane-g-busy"
        if "G" in snap:
            gm.parent.mkdir(exist_ok=True)
            gm.write_text(json.dumps({"pid": os.getpid(), "task": snap["G"]["task"], "t": snap["G"]["t0"]}))
        else:
            gm.unlink(missing_ok=True)
    except Exception:
        pass


def lane_problems(now=None):
    """Stuck-lane health check: a lane older than the run limit + grace, or a lane record whose thread is gone."""
    now = now or time.time()
    out = []
    with LANES_LK:
        items = list(LANES.items())
    for k, v in items:
        age = now - v["t0"]
        if age > 2 * RUN_TIMEOUT + 30 * 60:  # run + post-run verify run
            out.append(f"lane {k} has run {v['task']} for {age/60:.0f} min (run limit {RUN_TIMEOUT//60} min + post-run work): stuck lane")
        th = v.get("thread")
        if th is not None and not th.is_alive():
            out.append(f"lane {k} ({v['task']}) lost its thread without finishing")
    return out


def _lane_thread(lane, task, run_path, body, cwd, model, effort, oversee, five_before):
    """One task from run to filed report (the former inline block of main(), unchanged in behaviour)."""
    pidfile = str(run_path) + ".pid"
    try:
        text, logf = run_claude(with_digests(body), cwd, model, effort, task.stem[:40], lane=lane, pidfile=pidfile)
        try:  # a logged-out claude -p may print the message as plain output with no result event
            _tail = Path(logf).read_text(errors="ignore")[-1500:] if not (text or "").strip() or text.startswith("[runner") else ""
        except Exception:
            _tail = ""
        authfail = bool(AUTH_FAIL_RE.search((text or "")[:600]) or (_tail and AUTH_FAIL_RE.search(_tail)))
        netfail = not authfail and bool(NET_FAIL_RE.search((text or "")[:300]))
        shutil.move(run_path, (Q / "tasks" if STOPPED_MARK in text or authfail or netfail else Q / "done") / task.name)
        report(task.stem, model, effort, text, logf)
        if netfail:  # the run never reached the API: re-queue it and hold all lanes 10 min instead of burning the queue
            LANE_UPDATES.put({"lanes_off_until": time.time() + 600})
            log(f"lane {lane}: {task.name} could not reach the API (network/DNS); task re-queued, lanes off for 10 min")
        if authfail:  # concurrent claude -p runs can race on the single-use OAuth refresh token (claude-code issues 24317, 98693)
            LANE_UPDATES.put({"lanes_off_until": time.time() + 3600})
            log(f"lane {lane}: {task.name} hit a login failure; task re-queued, system lanes off for 1 h")
        if deferred_final(text) and "-continue" not in task.name and STOPPED_MARK not in text:
            # the run ended its turn waiting on a background job: queue one foreground continuation (never chained)
            (Q / "tasks" / f"{datetime.now():%Y%m%d-%H%M}-{task.stem[:40]}-continue.md").write_text(
                body.rstrip() + f"\n\nRUNNER NOTE: the previous run ended with \"{text.strip()[-200:]}\" and was killed; "
                f"its background job died with it. Read its log {logf} (tail only), then finish the work in the "
                "foreground (no run_in_background; this headless run cannot be woken later).\n")
            log(f"{task.stem} ended waiting on a background job; queued a foreground continuation")
        upd = {"last_task_end": time.time()}
        try:  # 2026-11-20 oversee: a 60 s timeout here (Mac-wide stall) raised, so the verify step was skipped and the lane errored
            refresh_scoreboard()
        except Exception as e:
            log(f"scoreboard refresh skipped after {task.name}: {e}")
        if re.search(r"(?i)\b(installed|deployed|merged|copied to|fixed)\b", text):
            vtext, vlog = run_claude(VERIFY + text[:6000], cwd, "haiku", "low", "verify-" + task.stem[:30], lane=lane)
            report("verify " + task.stem, "haiku", "low", vtext, vlog)
            if "VERDICT: BROKEN" in vtext or ("VERDICT:" not in vtext and "FALSE" in vtext):
                notify("Claude runner: check failed", f"{task.stem}: a claimed fix did not check out. See REPORT.md")
        _lid = task.stem.split('-lab-')[-1]
        _swp = "-lab-" in task.name and "LAB_CONTINUE" in text and lab_sweep_pending(_lid)
        if _swp:
            log(f"lab: {_lid} retry deferred: a sweep is queued or running (maybe_lab re-queues after it)")
        if ("-lab-" in task.name and "LAB_CONTINUE" in text and not _swp and not (Q / "lab" / _lid / "NEEDS-USER").exists()
                and not lab_park_if_capped(task.stem.split('-lab-')[-1])
                and not lab_stop_repeat_nolaunch(task.stem.split('-lab-')[-1])
                and lab_retry_is_new(task.stem.split('-lab-')[-1], text)):
            (Q / "tasks" / f"{datetime.now():%Y%m%d-%H%M%S}-lab-{task.stem.split('-lab-')[-1]}.md").write_text(body)
        if re.search(r"(?im)^\W*needs (the )?user", text):
            notify("Claude runner needs you", f"{task.stem}: see Needs the user in ~/claude-queue/REPORT.md")
        if oversee:
            with LANES_LK:
                overlapped = LANES.get(lane, {}).get("overlapped", True)
            u2 = get_usage(0)
            # other lanes spend in the same 5h window: the delta is only a cost signal for an audit that ran alone
            if u2 and u2["five"][0] >= five_before and not overlapped:
                cost, levels = u2["five"][0] - five_before, ["high", "xhigh", "max"]
                i = levels.index(effort) if effort in levels else 2
                upd["oversee_effort"] = levels[max(0, i - 1)] if cost > 12 else levels[min(2, i + 1)] if cost < 5 else effort
                log(f"oversee: run cost {cost:.0f}% of 5h at {effort}; next run at {upd['oversee_effort']}")
            elif oversee:
                log("oversee: ran alongside other lanes; effort step skipped (its 5h delta is not its own cost)")
        LANE_UPDATES.put(upd)
    except Exception as e:
        log(f"lane {lane} error on {task.name}: {e}")
        try:
            if run_path.exists():
                shutil.move(run_path, Q / "tasks" / task.name)
        except Exception:
            pass
    finally:
        for suf in (".pid", ".claims"):
            Path(str(run_path) + suf).unlink(missing_ok=True)
        with LANES_LK:
            LANES.pop(lane, None)
        LANE_UPDATES.put({"_done": task.name})


def launch_lane(lane, task, state, u, tier):
    """Move the task into running/ and start its lane thread (scheduler thread). False if the task was set aside."""
    oversee = task.name.endswith("-oversee.md")
    model, effort = TIERS[tier]
    five_before = u["five"][0]
    if oversee and "-deep-" not in task.name and time.time() - (state.get("oversee_run_hist") or [0])[-1] < 2 * 3600:
        # hard limit in code (2026-11-06: two opus audits 1.7 h apart): an audit < 2 h after the last one is moved aside
        shutil.move(task, Q / "done" / (task.stem + ".skipped-gap.md"))
        log(f"oversee: {task.name} skipped, the last audit started < 2 h ago")
        return False
    if oversee:
        # Opus, starting at max effort; > 12% of the 5-hour window per run steps down (max -> xhigh -> high), < 5% back up.
        model, effort = "opus", state.get("oversee_effort", "max")
        if state.get("week_burn", 0) > state.get("week_sustainable", 1e9) and effort in ("max", "xhigh"):
            effort = "high"
        state["last_oversee_run"] = time.time()
        if "-deep-" not in task.name:  # per-game lab deep dives are a separate job; the 2 h check is about the audits
            state["oversee_run_hist"] = (state.get("oversee_run_hist", []) + [time.time()])[-6:]
    else:
        model, effort = cap_model(task.name, model, effort)
        # 2026-11-11 oversee: burn > sustainable put the user's -rush- tasks (DD2 FSR3, Vortex, DD2 close-out) and lab
        # game rounds on haiku/low; all three rush tasks stopped half done. They get sonnet/medium while far from stop lines.
        if model == "haiku" and ("-rush-" in task.name or re.search(r"-lab-\d+\.md$|-deep-\d", task.name)) \
                and u["week"][0] < 85 and u["five"][0] < 85:
            model, effort = "sonnet", "medium"
    model, effort = fable_pick(u, model, effort)
    body = task.read_text()
    m = re.match(r"cwd:\s*(.+)\n", body)
    cwd = os.path.expanduser(m.group(1).strip()) if m else str(Path.home())
    if not os.path.isdir(cwd):
        cwd = str(Path.home())
    if lane == "G" and "-lab-" in task.name:
        maybe_local(state, force=True)
    set_status(f"lane {lane}: {task.name} with {model}/{effort} (5h {u['five'][0]:.0f}%, week {u['week'][0]:.0f}%)")
    run_path = Q / "running" / task.name
    try:
        shutil.move(task, run_path)
    except FileNotFoundError:  # 2026-11-15: task moved away (held/merged) between pick and launch crashed the runner
        log(f"lane {lane}: {task.name} vanished before launch; skipped")
        return False
    cl = task_claims(task.name, body)
    Path(str(run_path) + ".claims").write_text("\n".join(sorted(cl)))
    if lane == "G" and "-lab-" not in task.name and "-deep-" not in task.name and "sweep" not in task.name:
        body = body.rstrip() + ("\n\nRUNNER NOTE (lane G): you hold the ONLY game lane; the pinned game's tests and all "
                                "sweeps wait while you run. Do not compile/build/download here (anything over ~10 min "
                                "without a game launch): queue it as ~/claude-queue/tasks/<YYYYMMDD-HHMM>-build-<topic>.md "
                                "(runs in a system lane, cannot launch games) plus a follow-up test task for the launch, "
                                "and end this run.\n")
    state["current_task"] = task.name
    state["current_tasks"] = state.get("current_tasks", []) + [task.name]
    state["last_lane_start"] = time.time()
    with LANES_LK:
        ov = bool(LANES)
        for v in LANES.values():
            v["overlapped"] = True
        th = threading.Thread(target=_lane_thread, args=(lane, task, run_path, body, cwd, model, effort, oversee, five_before),
                              daemon=True, name=f"lane-{lane}")
        LANES[lane] = {"task": task.name, "t0": time.time(), "claims": cl, "overlapped": ov, "thread": th}
    th.start()
    log(f"lane {lane} started {task.name} ({model}/{effort}; claims {sorted(cl) or '-'}; lanes now {sorted(lanes_active())})")
    _write_lanes_file()
    return True


def start_lanes(state, u, tier, wait=0, gate=0):
    """Start whatever the lanes can take now (scheduler thread). Returns the number started."""
    n = 0
    if state.get("lanes_off_until", 0) > time.time():
        return 0  # login failure breaker: no lane at all (G included) until it expires
    s_ok = lane_count(u, state, wait, gate)
    for lane in ["G", "S1", "S2", "S3"]:
        if time.time() - state.get("last_lane_start", 0) < LANE_START_GAP and (n or lanes_active()):
            break
        if lane in LANES:
            continue
        if lane != "G" and len(lanes_active("S")) >= s_ok:
            break
        for _ in range(3):
            t = pick_task(lane[:1])
            if not t:
                break
            if launch_lane(lane, t, state, u, tier):
                n += 1
                break
    return n


_MAIN_LOCK = None


def take_main_lock():
    """One scheduler at a time, enforced: `python3 runner.py --health` (no such flag) ran a 2nd main loop on 2026-11-10
    that started 2 tasks next to the real runner. The flock dies with the process (execv reloads drop it: fds are
    non-inheritable) so a crash never leaves a stale lock."""
    global _MAIN_LOCK
    _MAIN_LOCK = open(Q / "logs/runner.lock", "a")
    try:
        fcntl.flock(_MAIN_LOCK, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        print("another runner main loop holds logs/runner.lock; not starting a second one", file=sys.stderr)
        sys.exit(75)  # start.sh: 75 = not a crash, no rollback


def main():
    import signal
    take_main_lock()
    signal.signal(signal.SIGTERM, _stop_child_and_exit)
    down = runner_downtime()
    log("runner started")
    if down:
        log(f"runner was down {down/60:.0f} min before this start (no clean stop logged); orphaned runs are re-queued below")
        st = load_state()
        st["runner_down_hist"] = (st.get("runner_down_hist", []) + [[time.time(), down]])[-10:]
        save_state(st)
    # A task left in running/ at startup was orphaned by a crash/kill (execv reloads only happen between tasks). The old
    # 6 h age rule left the 04:17 oversee in running/ for 5 h after the runner died at 04:35 on 2026-11-05.
    for f in (Q / "running").glob("*.md"):
        if task_child_alive(f):
            continue
        try:
            if f.name.endswith("-oversee.md") and "-deep-" not in f.name:
                shutil.move(f, Q / "done" / (f.stem + ".orphaned.md"))  # maybe_oversee queues the next audit on its cadence
                log(f"orphaned audit {f.name} moved to done/ (the 3 h cadence queues the next one)")
            else:
                shutil.move(f, Q / "tasks" / f.name)
                log(f"re-queued orphaned task {f.name}")
        except Exception as e:
            log(f"could not re-queue {f.name}: {e}")
    for f in list((Q / "running").glob("*.claims")) + list((Q / "running").glob("*.pid")):
        if not (Path(str(f)[:str(f).rindex(".")])).exists():
            f.unlink(missing_ok=True)  # leftovers of a lane whose task was re-queued above
    (Q / "lab/.lane-g-busy").unlink(missing_ok=True)
    me = Path(__file__).resolve()
    born = me.stat().st_mtime
    next_artifact_check = 0
    while True:
        if (Q / "PAUSE").exists():
            time.sleep(300); continue
        state = load_state()
        fin = drain_updates(state)
        busy = bool(lanes_active())
        nap = lambda secs: time.sleep(min(secs, 60 if busy else 1800))  # lanes run on; keep draining their results
        # A new runner.py waits for every lane to finish: children run in their own sessions, an execv now would orphan them.
        if me.stat().st_mtime != born:
            if fin:
                maybe_upkeep(state)
            save_state(state)
            if not lanes_active():
                log("runner.py changed; reloading")
                os.execv(sys.executable, [sys.executable, str(me)])
            set_status("runner.py changed: waiting for running lanes before reloading")
            _write_lanes_file()  # 2026-11-10: a finished G lane kept lab/.lane-g-busy for the whole wait; sweeps were refused
            time.sleep(20); continue
        if time.monotonic() >= next_artifact_check:
            next_artifact_check = time.monotonic() + 3600
            refresh_runner_artifacts()
        u = get_usage()
        if u is None or (usage_refresh_due() and not busy):  # lanes' own claude runs keep the token fresh; one more racer is a risk
            # The login token expires; any CLI call refreshes it. Try once with a tiny Haiku call, then retry the read once.
            u = usage_refresh_token()
        if u is None:
            set_status("waiting: could not read usage (rate-limited, logged out or offline); retrying in 5 min")
            log("no usage data; retrying in 5 min")
            time.sleep(300 if not busy else 60); continue
        burn_alert(u)
        wait, tier = plan(state, u)
        if wait <= 0:
            state["tier"] = tier  # the tier this cycle uses; the pacing health check reads it before the run
        save_state(state)
        if wait <= 0 and over_limit(u):
            # Same thresholds as the watchdog, so a new run isn't started only to be stopped.
            win = "five" if u["five"][0] >= FIVE_STOP else "week"
            wait = max(300.0, (u[win][1] or time.time() + 3600) - time.time() + 60)
        elif wait <= 0 and limit_risk():
            wait = 300.0  # last reading high and no fresh one: don't start blind, check again in 5 min
        gate = pace_gate(u, state) if wait <= 0 else 0
        g_idle = "G" not in LANES  # scripted lab work (baselines, installs) uses the GPU/Steam: only while lane G is idle
        if gate > 60:
            set_status(f"on pace: ahead of the even line to {PACE_TARGET:.0f}% at reset; next task in {gate/60:.0f} min "
                       f"(5h {u['five'][0]:.0f}%, week {u['week'][0]:.0f}%)")
            if time.time() - state.get("gate_logged", 0) > 3600:
                state["gate_logged"] = time.time()
                log(f"pacing: ahead of the line (5h {u['five'][0]:.0f}%, week {u['week'][0]:.0f}%); next task in {gate/60:.0f} min")
            if g_idle:
                maybe_local(state)
            try:
                if g_idle:
                    maybe_lab(state)  # installs/downloads cost no Claude usage; the slot sat empty 3 h behind the pace gate (Nov 1)
            except Exception as e:
                log(f"lab error: {e}")
            save_state(state)
            nap(gate); continue
        if wait > 0:
            set_status(f"resting {wait/60:.0f} min to stay within limits (5h {u['five'][0]:.0f}%, week {u['week'][0]:.0f}%)")
            log(f"pacing: 5h {u['five'][0]:.0f}%, week {u['week'][0]:.0f}% -> sleeping {wait/60:.0f} min")
            state["paced_until"] = time.time() + wait  # the lab is held on purpose until then; the stall check starts after it
            save_state(state)
            if g_idle:
                maybe_local(state)
            try:
                if g_idle:
                    maybe_lab(state)
            except Exception as e:
                log(f"lab error: {e}")
            save_state(state)
            nap(wait); continue
        try:
            maybe_selffix(state)
            if g_idle:
                maybe_local(state)  # local AI stays off while a game lane runs
        except Exception as e:
            log(f"health check error: {e}")
        try:
            maybe_oversee(state)
        except Exception as e:
            log(f"oversee error: {e}")
        try:
            if g_idle:
                maybe_lab(state)
        except Exception as e:
            log(f"lab error: {e}")
        if fin:
            maybe_upkeep(state)
        save_state(state)  # last_oversee etc. must survive a restart during the next run (Nov 1: duplicate oversee)
        started = start_lanes(state, u, tier, wait, gate)
        if started:
            save_state(state)
            time.sleep(5); continue
        if lanes_active():
            _write_lanes_file()
            set_status("lanes: " + ", ".join(f"{k} {v['task'][:40]}" for k, v in sorted(LANES.items())) +
                       f" (5h {u['five'][0]:.0f}%, week {u['week'][0]:.0f}%)")
            time.sleep(20); continue
        # --- no lane running from here: the former single-task idle / discovery flow ---
        _write_lanes_file()
        pending = next_task()
        if pending:
            held = [t.name for t in (Q / "tasks").glob("*-lab-*.md") if baseline_holds(t.name)]
            set_status(f"waiting: {'scripted baseline run for ' + held[0] + ' (free); its Claude test starts after it' if held else 'queued tasks wait for a claim, hold or start gap'}")
            time.sleep(60); continue
        if state.get("idle_until", 0) > time.time():
            set_status("idle: nothing new found; next research round within 3 h (add-task wakes it sooner)")
            time.sleep(600); continue
        if (state.get("week_burn", 0) > state.get("week_sustainable", 1e9)
                and time.time() - state.get("last_discovery", 0) < DISCOVERY_GAP):
            # 5 discovery rounds in 3 h (Oct 31) each found 1-2 sources; while over the weekly pace, space them out.
            set_status(f"waiting: weekly usage above its sustainable rate; next research round in "
                       f"{(DISCOVERY_GAP - time.time() + state.get('last_discovery', 0)) / 60:.0f} min (tasks run sooner)")
            time.sleep(600); continue
        state["week_reset_soon"] = u["week"][1] - time.time() < 3 * 3600
        dw = discovery_wait(state, time.time(), u["week"][1])
        if dw > 0:
            set_status(f"waiting: last research round queued no task; next round in {dw / 60:.0f} min (tasks run sooner)")
            time.sleep(min(600, dw)); continue
        state["last_discovery"] = time.time()
        model, effort = fable_pick(u, *TIERS[tier])
        set_status(f"working on research for new work with {model}/{effort} (5h {u['five'][0]:.0f}%, week {u['week'][0]:.0f}%)")
        text, logf = run_claude(with_digests(DISCOVERY), str(Path.home()), model, effort, "discovery")
        report("discovery", model, effort, text, logf)
        state["disc_dry"] = not next_task()
        if "NOTHING_LEFT" in text and not next_task():
            state["empty_discoveries"] = state.get("empty_discoveries", 0) + 1
            state["idle_until"] = time.time() + IDLE_SLEEP
            log("nothing new found; idle for 3 h unless a task is added")
        else:
            state["empty_discoveries"] = 0
        state["tier"] = tier
        maybe_upkeep(state)
        save_state(state)
        set_status("between tasks")
        time.sleep(30)


def discovery_wait_selftest():
    n = 1_000_000.0
    assert discovery_wait({}, n, n + 86400) == 0
    assert discovery_wait({"disc_dry": False, "last_discovery": n}, n, n + 86400) == 0
    assert discovery_wait({"disc_dry": True, "last_discovery": n - 60}, n, n + 86400) == DISCOVERY_DRY_GAP - 60
    assert discovery_wait({"disc_dry": True, "last_discovery": n - DISCOVERY_DRY_GAP}, n, n + 86400) == 0
    assert discovery_wait({"disc_dry": True, "last_discovery": n - 60}, n, n + 3600) == 0, "near weekly reset: no wait"


def lanes_selftest():
    """Lanes: pure routing/claims/count checks, then the real scheduler + run_claude against a fake `claude` in a temp queue
    (1 game task + 2 system tasks overlap, never 2 game tasks, claim-sharing tasks run serially), then the S-lane refusal."""
    global Q, CLAUDE, LANE_START_GAP
    assert lab_sweep_pending("no-such-game-x") is False
    assert lane_of("20261108-1-lab-2054970.md") == "G" and lane_of("x-metalsharp-ab.md") == "G" and lane_of("x-eval-foo.md") == "S"
    assert lane_of("x-build-dxmt-pr255.md") == "S" and lane_of("x-build-dxmt.md", "game-lab.py run 5") == "G"
    assert lane_of("20261111-1001-lab-dd2-final-2-fsr3.md") == "G" and lane_of("x-lab-dd2-closeout.md") == "G"
    assert after_holds("after: *-lab-dd2-final-*\nbody", ["a-lab-dd2-final-1.md"]) and not after_holds("after: *-x-*", ["a-lab-1.md"])
    assert not after_holds("no line", ["a.md"])
    assert lane_of("x-oversee.md") == "S" and lane_of("x-deep-9-oversee.md") == "G" and lane_of("x-eval-foo.md", "run game-lab.py run 5") == "G"
    assert task_claims("a-eval.md", "edit ~/claude-queue/runner.lanes.py and tools/llm.py") == {"runner.py", "tools/llm.py"}
    assert "*" in task_claims("a-self-fix.md", "") and "*" not in task_claims("a-deep-1-oversee.md", "")
    assert claims_conflict({"tools/llm.py"}, "S", [("S1", {"tools/llm.py"})]) and not claims_conflict({"tools/a.py"}, "S", [("S1", {"tools/b.py"})])
    assert claims_conflict({"*"}, "S", [("S1", set())]) and not claims_conflict({"*"}, "S", [("G", set())]), "audits wait only for system lanes"
    _u = {"five": (10.0, time.time() + 3600), "week": (20.0, time.time() + 86400)}
    assert lane_count(_u, {"headroom": 40}) == 3 and lane_count(_u, {"headroom": 5}) == 1 and lane_count(_u, {"headroom": 40}, gate=120) == 0
    assert lane_count({"five": (90.0, _u["five"][1]), "week": (20.0, _u["week"][1])}, {"headroom": 40}) == 0, "near a stop line: no system lane"
    assert lane_count(_u, {"headroom": 40, "lanes_off_until": time.time() + 99}) == 0 and AUTH_FAIL_RE.search("Not logged in · Please run /login") and NET_FAIL_RE.search("API Error: Can't reach the API server — check your internet or DNS (ENOTFOUND)") and not NET_FAIL_RE.search("Fixed: ENOTFOUND errors no longer stop the sweep")
    assert lane_problems(time.time() + RUN_TIMEOUT + 3600) == [] and lane_problems() == []
    tmp = Path(f"/tmp/lanes-selftest-{os.getpid()}"); shutil.rmtree(tmp, ignore_errors=True)
    for d in ("tasks", "running", "done", "logs", "tools", "lab"):
        (tmp / d).mkdir(parents=True)
    fake = tmp / "fake-claude.sh"
    fake.write_text("#!/bin/bash\nsleep 2\necho '{\"type\":\"result\",\"result\":\"ok finished\"}'\n")
    fake.chmod(0o755)
    saved = {k: globals()[k] for k in ("Q", "CLAUDE", "LANE_START_GAP", "system_context", "audit_run", "with_digests", "get_usage", "notify", "maybe_local", "refresh_scoreboard")}
    try:
        Q, CLAUDE, LANE_START_GAP = tmp, str(fake), 0
        globals().update(system_context=lambda tag="x": fake, audit_run=lambda *a, **k: None, with_digests=lambda p: p,
                         get_usage=lambda *a, **k: _u, notify=lambda *a, **k: None, maybe_local=lambda *a, **k: None,
                         refresh_scoreboard=lambda: None)
        for n, extra in (("20261109-0001-lab-1.md", ""), ("20261109-0002-lab-2.md", ""), ("20261109-0003-eval-c.md", "edit tools/llm.py"),
                         ("20261109-0004-eval-d.md", "edit tools/llm.py"), ("20261109-0005-eval-e.md", "")):
            (tmp / "tasks" / n).write_text("cwd: /tmp\n" + extra + "\n")
        state, seen_overlap, max_g, serial_ok = {"headroom": 40}, False, 0, True
        end = time.time() + 60
        while time.time() < end:
            drain_updates(state)
            start_lanes(state, _u, 1)
            act = lanes_active()
            max_g = max(max_g, len([k for k in act if k == "G"]))
            names = [LANES[k]["task"] for k in act if k in LANES]
            seen_overlap |= "G" in act and any(k[0] == "S" for k in act)
            serial_ok &= not (any("eval-c" in x for x in names) and any("eval-d" in x for x in names))
            if not act and not list((tmp / "tasks").glob("*.md")):
                break
            time.sleep(0.2)
        drain_updates(state)
        done = sorted(f.name for f in (tmp / "done").glob("*.md"))
        assert len(done) == 5, f"all 5 tasks finish: {done}"
        assert seen_overlap and max_g == 1 and serial_ok, f"overlap {seen_overlap} maxG {max_g} serial {serial_ok}"
        assert not list((tmp / "running").iterdir()), "no leftover running/ files"
        assert state.get("current_tasks") == [], state.get("current_tasks")
    finally:
        globals().update(saved)
        shutil.rmtree(tmp, ignore_errors=True)
    r = subprocess.run([sys.executable, str(saved["Q"] / "tools/game-lab.py"), "run", "1"], capture_output=True, text=True, timeout=60,
                       env={**os.environ, "RUNNER_LANE": "S1"})
    assert r.returncode == 3 and "REFUSED" in r.stderr, f"S lane must not launch a game: {r.returncode} {r.stderr[:200]}"


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        n = time.time()
        u = {"five": (10.0, n + 3600), "week": (20.0, n + 86400)}
        st = {"tier": 1}
        assert plan(st, u)[1] in range(len(TIERS)), "plan failed"
        assert _pct(1.0) == 1.0 and _pct(0.5) == 0.5 and _pct(42) == 42.0, "usage must stay a percentage"
        assert usage_implausible({"five": (100.0, n + 4.9 * 3600), "week": (50.0, n + 86400)}), "implausible check"
        assert not usage_implausible({"five": (95.0, n + 1800), "week": (50.0, n + 86400)}), "implausible check"
        assert isinstance(usage_crosscheck(), str) and isinstance(health_problems({}), list), "health checks"
        # wiped first and removed at exit: 1323 leftover dirs meant a reused pid inherited stale result files and the
        # selftest failed at random under the parallel test suite (2026-11-04/05 "flaky" 149/1, 160/4)
        lt = Path(f"/tmp/lab-defer-selftest-{os.getpid()}/9"); shutil.rmtree(lt.parent, ignore_errors=True); lt.mkdir(parents=True)
        import atexit; atexit.register(shutil.rmtree, str(lt.parent), True)
        (lt / "ingame-clicks").write_text("90 1 1\n"); os.utime(lt / "ingame-clicks", (n - 99, n - 99))
        for i in range(3):
            (lt / f"result-2026110{i}.json").write_text(json.dumps({"ingame_deferred": {"user present": 9}}))
        assert len(lab_click_deferral_problems(lt.parent)) == 1, "deferred ingame clicks flagged"
        (lt / "result-20261109.json").write_text(json.dumps({"ingame_clicks": [{"line": 0}]}))
        assert lab_click_deferral_problems(lt.parent) == [], "a made click clears the flag"
        for i in range(3):
            (lt / f"result-2026111{i}.json").write_text(json.dumps({"ingame_clicks": [{"line": 0}]}))
        os.utime(lt / "ingame-clicks", None)
        assert len(lab_menu_walk_problems(lt.parent, since=0)) == 1, "hand-edited menu path flagged"
        (lt / "result-20261113.json").write_text(json.dumps({"ingame_clicks": [{"line": 1, "live": True}]}))
        assert lab_menu_walk_problems(lt.parent, since=0) == [], "a live click clears the flag"
        (lt.parent / "state.json").write_text(json.dumps({"active": "9"}))
        (lt / "shot-x-00.png").write_text(""); os.utime(lt / "shot-x-00.png", (n - 9000, n - 9000))
        if not _wine_comm_running():
            assert len(shot_caption_problems(lt.parent, since=0)) == 1, "uncaptioned shots flagged"
        (lt / "SHOTS.md").write_text("- shot-x-00.png: menu\n")
        assert shot_caption_problems(lt.parent, since=0) == [], "captioned shot clears the flag"
        assert 0 <= _hid_idle_min() < 1e6, "idle minutes"
        assert lab_slot_problems(lab={"active": None}) == [], "no active game, no idle slot"
        _w = {"active": "a", "games": {"a": {"status": "testing", "waiting_since": "2026-11-01T00:00:00"}, "b": {"status": "retry-unparked"}}}
        assert lab_stagnation_problems(lab=_w, counted=lambda k: True, attempts=30), "counted game hogging the slot flagged"
        _w0 = {"active": "a", "games": {"a": {"status": "testing"}, "b": {"status": "retry-unparked"}}}
        assert not lab_stagnation_problems(lab=_w0, counted=lambda k: True, attempts=30), "rounds before any retry game waited are not counted"
        assert not lab_stagnation_problems(lab=_w, counted=lambda k: False, attempts=30), "broken games keep the slot"
        assert not lab_stagnation_problems(lab=_w, counted=lambda k: True, attempts=5), "short rounds are fine"
        assert lab_counted("1022310") and not lab_counted("no-such-app"), "lab_counted reads result files"
        assert task_not_yet_due("20261111-0900-x.md", now=datetime(2026, 11, 4)) and not task_not_yet_due("20261104-0900-x.md", now=datetime(2026, 11, 5)), "future-dated tasks wait"
        assert not task_not_yet_due("verify-x.md") and not task_not_yet_due("20261199-9999-bad.md"), "undated/bad names run"
        _ord = sorted(["20261105-0615-lab-dx12-fex-lane-guard.md", "20261105-0900-fh5-study.md", "20261105-0616-lab-2054970.md",
                       "20261105-092330-deep-292030-oversee.md"], key=task_rank)
        assert _ord == ["20261105-0616-lab-2054970.md", "20261105-092330-deep-292030-oversee.md",
                        "20261105-0615-lab-dx12-fex-lane-guard.md", "20261105-0900-fh5-study.md"], f"task order {_ord}"
        assert task_rank("20261105-2055-oversee.md", 7 * 3600) < task_rank("20261107-0439-lab-2054970.md"), "overdue audit first"
        assert task_rank("20261105-2055-oversee.md", 600) > task_rank("20261107-0439-lab-2054970.md"), "fresh audit waits"
        assert task_rank("20261106-1243-self-fix.md", 25 * 3600) == 1 and task_rank("x-deep-1-oversee.md", 9 * 3600) == 1, "aging"
        _bl = Q / "lab" / "selftest-bl"
        _bl.mkdir(parents=True, exist_ok=True)
        (_bl / ".baseline.json").write_text(json.dumps({"pid": os.getpid(), "t": time.time()}))
        assert baseline_alive("selftest-bl") and baseline_holds("20261105-0616-lab-selftest-bl.md") is False, "non-numeric id never held"
        (_bl / ".baseline.json").write_text(json.dumps({"pid": os.getpid(), "t": time.time() - BASELINE_MAX - 1}))
        assert not baseline_alive("selftest-bl"), "baseline older than BASELINE_MAX is not alive"
        shutil.rmtree(_bl, ignore_errors=True)
        assert not baseline_holds("20261105-0616-lab-999999999.md"), "no baseline file, no hold"
        import tempfile; _rl = Path(tempfile.mkdtemp()) / "r.log"
        _rl.write_text("2026-11-05 04:23:31 run x\n")
        _t = datetime(2026, 11, 5, 4, 23, 31).timestamp()
        assert runner_downtime(now=_t + 86 * 60, logf=_rl, run_logs=[]) > 0, "86 min silence is downtime"
        assert runner_downtime(now=_t + 20 * 60, logf=_rl, run_logs=[]) == 0, "20 min silence is not"
        _tf = _rl.parent / "t.md"; _tf.write_text("cwd: ~/x\nzz-no-such-prompt-" + str(time.time()))
        assert not task_child_alive(_tf), "no claude process for a random prompt"
        _p = {"active": "a", "games": {"a": {"status": "testing"}, "b": {"status": "retry-unparked"}, "c": {"status": "retry"}}}
        assert lab_uncounted_waiting(_p, counted=lambda k: k == "c") == ["b"], "uncounted retry games listed"
        assert lab_polish_problems(lab=_p, counted=lambda k: k == "a", attempts=7), "counted game polishing too long flagged"
        assert not lab_polish_problems(lab=_p, counted=lambda k: k in "abc", attempts=9), "nothing uncounted waits: polish freely"
        assert not lab_polish_problems(lab=_p, counted=lambda k: k == "a", attempts=3), "short polish is fine"
        assert lab_round_start({"started": "2026-11-04T19:41:20", "round_since": "2026-11-04T17:17:00"}) == "20261104-171700", "re-download does not reset the round"
        assert lab_slot_problems(lab={"active": "x-none", "games": {"x-none": {"status": "launches"}}}), "idle active slot flagged"
        _rl = Path(__import__("tempfile").mkdtemp()) / "runner.log"
        _rl.write_text("2026-11-04 08:10:00 run x-recent-1 in lab\n")
        assert not lab_slot_problems(lab={"active": "x-recent", "games": {"x-recent": {"status": "testing"}}}, now=datetime(2026, 11, 4, 8, 30).timestamp(), log_path=_rl), "a runner.log line within 45 min is not idle"
        assert lab_slot_problems(lab={"active": "x-recent", "games": {"x-recent": {"status": "testing"}}}, now=datetime(2026, 11, 4, 9, 58).timestamp(), log_path=_rl), "no line for 60 min is idle"
        assert "lab/run-blocked.txt" in open(__file__).read(), "can-run refusals are recorded for the slot check"
        # coexistence check: one 1050 ms theft logged as focus-restored and again in its guard-stop is ONE problem (2026-11-04)
        cg = Path(__import__("tempfile").mkdtemp()) / "guard.log"
        cg.write_text("\n".join(json.dumps(x) for x in [
            {"ev": "guard-start", "t": str(time.time() - 300)},
            {"ev": "focus-restored", "by": "labguard", "ms": 1050, "t": str(time.time() - 290)},
            {"ev": "guard-stop", "thefts": 1, "max_theft_ms": 1050, "max_on_main_ms": 719, "t": str(time.time() - 289)}]))
        assert len(coexist_problems(log_path=cg, selfcheck_path=Path("/nonexistent/none.json"), now=time.time())) == 1, "a single theft is counted once"
        cg.write_text("\n".join(json.dumps(x) for x in [
            {"ev": "guard-start", "t": str(time.time() - 300)},
            {"ev": "guard-stop", "thefts": 1, "max_theft_ms": 1500, "max_on_main_ms": 0, "t": str(time.time() - 289)}]))
        assert len(coexist_problems(log_path=cg, selfcheck_path=Path("/nonexistent/none.json"), now=time.time())) == 1, "a theft still open at stop is counted"
        cg.write_text("\n".join(json.dumps(x) for x in [
            {"ev": "guard-start", "probe": True, "t": str(time.time() - 300)},
            {"ev": "focus-restored", "probe": True, "by": "labguard", "ms": 1050, "t": str(time.time() - 290)},
            {"ev": "guard-stop", "probe": True, "thefts": 1, "max_theft_ms": 1050, "max_on_main_ms": 719, "t": str(time.time() - 289)}]))
        assert not coexist_problems(log_path=cg, selfcheck_path=Path("/nonexistent/none.json"), now=time.time()), "probe-window events are not thefts"
        tmp = Path(f"/tmp/la-audit-selftest-{os.getpid()}")
        tmp.mkdir(exist_ok=True)
        big_f = tmp / "big.md"; big_f.write_text("x" * 6000)
        rd = {"type": "assistant", "message": {"content": [{"type": "tool_use", "name": "Bash", "input": {"command": f"sed -n 1,900p {big_f}"}}]}}
        jl = tmp / "run.jsonl"; jl.write_text("\n".join([json.dumps(rd)] * 6) + "\n")
        vl = tmp / "viol.log"
        assert audit_run(jl, str(tmp), "selftest", vl) == (6, 0), "la audit counts"
        assert vl.exists() and "la-skipped selftest" in vl.read_text(), "la audit logs violation"
        jl.write_text(json.dumps(rd) + "\n" + json.dumps({"type": "assistant", "message": {"content": [{"type": "tool_use", "name": "Bash", "input": {"command": "~/.local/bin/la --new --json -C . \"x\""}}]}}) + "\n")
        vl.unlink(); audit_run(jl, str(tmp), "selftest", vl); assert not vl.exists(), "one big read is not a violation"
        nar = {"type": "assistant", "message": {"content": [{"type": "tool_use", "name": "Bash", "input": {"command": f"sed -n 10,50p {big_f}"}}]}}
        jl.write_text("\n".join([json.dumps(nar)] * 6) + "\n"); vl.unlink(missing_ok=True)
        assert audit_run(jl, str(tmp), "selftest", vl) == (0, 0) and not vl.exists(), "narrow windows the guard allows are not big reads"
        jl.write_text("\n".join([json.dumps(rd)] * 6) + "\n"); vl.unlink(missing_ok=True)
        assert audit_run(jl, str(tmp), "selftest", vl, record=False) == (6, 0) and not vl.exists(), "recheck writes nothing"
        import shutil as _sh; _sh.rmtree(tmp)
        _ls = {"lab_blocked_since": time.time() - 2 * 3600, "lab_blocked_why": "x", "_selftest": 1}
        assert any("installs blocked" in p for p in health_problems(_ls)), "long lab block is a health problem"
        st = {"week_hist": [[n - 4 * 3600, 70.0]]}
        assert plan(st, {"five": (10.0, n + 3600), "week": (78.0, n + 60 * 3600)})[1] == 2, "fast week burn -> haiku"
        st = {"week_hist": [[n - 4 * 3600, 77.8]]}
        assert plan(st, {"five": (10.0, n + 3600), "week": (78.0, n + 60 * 3600)})[1] == 1, "slow week burn"
        st = {"week_hist": [[n - 7 * 3600, 80.0], [n - 3.5 * 3600, 80.0]]}
        assert plan(st, {"five": (10.0, n + 3600), "week": (81.0, n + 54 * 3600)})[1] < 2, "one 1% tick in 7 h is not fast"
        st = {}
        plan(st, {"five": (10.0, n + 3600), "week": (77.0, n + 63 * 3600)})
        assert st["week_burn"] > 0.5, "no history: fall back to the week average"
        assert not [p for p in health_problems({}) if "lab health check failed" in p], "lab health check"
        assert isinstance(steam_up(), bool), "steam_up"
        assert any("oversee runs" in p for p in health_problems({"oversee_hist": [n - 3000, n - 600]})), "duplicate oversee check"
        assert not any("oversee runs" in p for p in health_problems({"oversee_hist": [n - 4 * 3600, n - 600]})), "3 h apart is fine"
        assert any("oversee runs" in p for p in health_problems({"oversee_hist": [n - 5 * 3600], "oversee_run_hist": [n - 4000, n - 300]})), "run-time oversee check"
        _st = {"last_oversee": n - 4 * 3600, "last_oversee_run": n - 3600, "headroom": 1}
        _before = set((Q / "tasks").glob("*-oversee.md"))
        if not _before:
            maybe_oversee(_st)
            _new = set((Q / "tasks").glob("*-oversee.md")) - _before
            for _f in _new:
                _f.unlink()
            assert not _new, "oversee gap must count from the last run"
        import importlib.util as _ilu
        _sp = _ilu.spec_from_file_location("game_lab_t", str(LAB_TOOL)); _gl = _ilu.module_from_spec(_sp); _sp.loader.exec_module(_gl)
        _td = Path(f"/tmp/cl-selftest-{os.getpid()}"); (_td / "logs").mkdir(parents=True, exist_ok=True)
        (_td / "logs/content_log.txt").write_text(
            "[2026-11-01 01:27:14] AppID 7 update started : download 1/108405244448, store 0/0\n"
            "[2026-11-01 01:36:47] AppID 7 update canceled : Staged file validation failed (874 missing) (Corrupt update files)\n"
            "[2026-11-01 01:36:47] AppID 7 scheduler finished : removed from schedule (result Corrupt update files, state 0x602)\n"
            "[2026-11-01 01:40:00] AppID 8 update canceled : Priority \n")
        _gl.STEAM = _td
        assert _gl.content_log_activity("7")["failed"] == "Staged file validation failed", "content_log failure parse"
        assert not _gl.content_log_activity("8")["failed"], "Priority pre-emption is not a failure"
        with open(_td / "logs/content_log.txt", "a") as _f:
            _f.write("[2026-11-01 03:00:00] AppID 7 update started : download 5/108405244448, store 0/0\n")
        assert not _gl.content_log_activity("7")["failed"], "a new attempt clears the failure"
        _sh.rmtree(_td)
        bf = Q / "digests" / "selftest-big.md"; bf.write_text("x" * (BIG_FILE + 1))
        try:
            assert big_refs(f"read digests/selftest-big.md, lab/FOCUS") == ["digests/selftest-big.md"], "big_refs picks up only big named files"
            assert big_refs("nothing named here") == [], "big_refs: no names, no digest"
            assert with_digests("no refs") == "no refs", "with_digests passes through without big files"
        finally:
            bf.unlink()
        # a 429 backoff makes get_usage() return None for up to 15 min; that must not block self-updates
        get_usage()  # must not raise; a None reading during backoff is fine (no direct endpoint call here)
        for f in ("RULES.md", "PROJECTS.md", "tools/ghidra-mcp.json", "tools/ghidra-mcp.sh"):
            assert (Q / f).exists(), f
        _t = 1_000_000.0
        assert run_hang_reason(_t, _t - 600, _t - 60) == "", "a talking run is left alone"
        assert run_hang_reason(_t, _t - 3600, _t - SILENCE_TIMEOUT - 60).startswith("no output"), "silent run is killed"
        assert run_hang_reason(_t, _t - RUN_TIMEOUT - 600, _t - 5).startswith("over the"), "run limit holds without output"
        assert run_hang_reason(_t, _t - 600, _t - 200, _t - 200).startswith("no exit"), "result sent but no exit -> kill"
        assert deferred_final("Waiting on the background benchmark; I'll report when it completes."), "deferral seen"
        assert not deferred_final("Done. Benchmark finished: 41 fps."), "a real result is not a deferral"
        _h = Path(f"/tmp/cl-th-{os.getpid()}.log")
        _h.write_text("100 RUN\n101 FAIL a\n101 FAIL hidraw-toggle\n50000 RUN\n50001 FAIL a\n50002 FAIL b\n")
        assert [x.split()[1] for x in stuck_test_problems(_h, 60000)] == ["a"], "only tests failing in every run are flagged"
        _h.write_text("100 RUN\n101 FAIL a\n"); assert stuck_test_problems(_h, 200) == [], "one run is not enough"
        _h.unlink()
        lanes_selftest()
        discovery_wait_selftest()
        print("selftest ok"); sys.exit()
    if "--usage" in sys.argv:
        print(json.dumps(get_usage(), indent=1)); sys.exit()
    if len(sys.argv) > 1:
        sys.exit(f"runner.py: unknown argument(s) {sys.argv[1:]}; known: --selftest, --usage (no args = main loop)")
    main()
