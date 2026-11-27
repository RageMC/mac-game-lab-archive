#!/usr/bin/python3 -I
"""Copilot lane (GitHub Copilot Pro quota, separate from Claude; copy of agy-lane.py): runs ~/claude-queue/tasks-copilot/*.md through codex-run (
so it ignores the Claude pacing). Header lines (optional, anywhere in the first 15 lines):
  cwd: <dir>   agy-model: <model>   effort: low|medium|high   requeue: true   max-runs: N
Up to MAX_PAR tasks at once. Output -> tasks-copilot/done/<name>.out.md. Exit 75 from agy-run = quota cooldown (task waits),
77 = not signed in (writes NEEDS-USER.md line, waits). requeue: true puts the task back after success (self-continuing)."""
import os, re, subprocess, sys, threading, time, json
from pathlib import Path
Q = Path.home() / "claude-queue"; T = Q / "tasks-copilot"; RUN = T / "running"; DONE = T / "done"
AGY_RUN = str(Path.home() / ".local/bin/copilot-run"); MAX_PAR = 1; LOG = Q / "logs/copilot-lane.log"
HELD = T / "held"; SHORT_RUN = 120.0; REQUEUE_GAP = 180.0; COOLDOWN_WAIT = 600  # a run under SHORT_RUN s did no real work; requeue gap grows per short run
SELF_MTIME = Path(__file__).stat().st_mtime
for d in (RUN, DONE): d.mkdir(parents=True, exist_ok=True)
def log(m):
    # 2026-11-20 oversee: the start/wait rc=75 pair every 10 min during pacing holds grew this log to 2.3 MB; cap it
    try:
        if LOG.stat().st_size > 2_000_000:
            LOG.write_bytes(LOG.read_bytes()[-500_000:])
    except OSError:
        pass
    LOG.open("a").write(time.strftime("%Y-%m-%d %H:%M:%S ") + m + "\n")
def hdr(body, k, d=None):
    m = re.search(rf"(?im)^\s*{k}:\s*(.+?)\s*$", "\n".join(body.splitlines()[:15])); return m.group(1) if m else d
def git(cwd, *a):
    return subprocess.run(["git", "-C", str(cwd), *a], capture_output=True, text=True)
def worktree_for(cwd, stem):
    """2026-11-15: each agy task works in its own git worktree + branch agy/<stem> so it never dirties the shared tree
    the Claude chains use. The Claude integrate chain merges finished branches (tools/agy-integrate.py)."""
    top = git(cwd, "rev-parse", "--show-toplevel")
    if top.returncode: return cwd, ""
    top = Path(top.stdout.strip()); wt = top.parent / (top.name + "-wt") / stem; br = "agy/" + stem
    if not (wt / ".git").exists():
        wt.parent.mkdir(parents=True, exist_ok=True)
        r = git(top, "worktree", "add", str(wt), "-b", br) if git(top, "rev-parse", "--verify", "-q", br).returncode else git(top, "worktree", "add", str(wt), br)
        if r.returncode: log(f"worktree failed {stem}: {r.stderr.strip()[:200]}"); return cwd, ""
    rel = os.path.relpath(cwd, top)
    return (wt / rel if rel != "." else wt), (f"\n\nISOLATION: you work in the git worktree {wt} on branch {br}, not in {top}. Never edit {top}. "
        f"Commit in the worktree (never push, never checkout main); the Claude integrate chain merges {br} into main. Use paths inside the worktree. "
        f"Uncommitted changes already in {wt} were left by an earlier run of THIS SAME task that ended mid-work: they are yours. Review them, finish or drop them, and commit; never stop because the worktree is dirty.\n")
def run(p):
    body = p.read_text(errors="ignore")
    cwd = os.path.expanduser(hdr(body, "cwd", str(Path.home()))); model = hdr(body, "copilot-model", "")
    note = ""
    if hdr(body, "worktree", "true").lower() != "false": cwd, note = worktree_for(cwd, p.stem)
    cmd = [AGY_RUN, "-C", str(cwd)] + (["--model", model] if model else [])
    if hdr(body, "effort"): cmd += ["--effort", hdr(body, "effort")]
    rules = (Q / "USER-BRIEF.md").read_text(errors="ignore")[:6000] if hdr(body, "brief", "false") == "true" else ""
    # user 2026-11-26: every worker gets the usage-efficiency + project rules
    wr = Q / "WORKER-RULES.md"
    if wr.exists(): rules = wr.read_text(errors="ignore")[:4000] + ("\n\n" + rules if rules else "")
    prompt = (rules + "\n\n---\nTASK (headless, one-shot: run builds/tests in the FOREGROUND and wait for them; never end your turn waiting on a background job, nothing can wake you later; do it fully, verify, commit if in a git repo, end with a short report):\n" + note + body)
    log(f"start {p.name} model={model} cwd={cwd}")
    t0 = time.time()
    r = subprocess.run(cmd + [prompt], capture_output=True, text=True, timeout=7200)
    took = time.time() - t0
    if r.returncode in (75, 77):
        if r.returncode == 77:
            with (Q / "NEEDS-USER.md").open("a") as f: f.write(f"\n- {time.strftime('%F %R')} Copilot not signed in: run `copilot` then /login (copilot lane waiting)\n")
        # 2026-11-20 oversee: the old time.sleep(600) here held only this thread; the task file was already back in
        # the queue and MAX_PAR (3) > queued tasks, so the main loop restarted it every 20 s (3,544 rc=75 lines,
        # stray sleeping threads). Wait via the not-before header instead.
        b = re.sub(r"(?im)^\s*not-before:.*\n?", "", body)
        (T / p.name).write_text(f"not-before: {int(time.time() + COOLDOWN_WAIT)}\n" + b); p.unlink()
        log(f"wait {p.name} rc={r.returncode} (next try in {COOLDOWN_WAIT // 60} min)"); return
    out = DONE / (p.stem + time.strftime("-%Y%m%d-%H%M") + ".out.md")
    out.write_text(f"# {p.name} via copilot {model} rc={r.returncode}\n\n{r.stdout}\n\n{r.stderr[-3000:]}")
    runs = int(hdr(body, "runs", "0")) + 1; mx = int(hdr(body, "max-runs", "50"))
    # 2026-11-16 oversee: a requeued task that ends in seconds (refused a dirty worktree, "nothing to do", ...) looped
    # 23 times in 10 min on Google quota. Count short runs; 3 in a row -> held (tasks-copilot/held/) + REPORT line.
    short = int(hdr(body, "short-runs", "0")) + 1 if took < SHORT_RUN else 0
    body = re.sub(r"(?im)^\s*(runs|short-runs|not-before):.*\n?", "", body)
    if r.returncode in (0, 1) and (hdr(body, "requeue", "false").lower() == "true") and runs < mx and short < 3:  # rc 1 = ended mid-work: continue next run
        nb = int(time.time() + (REQUEUE_GAP * short if short else 0))
        (T / p.name).write_text(f"runs: {runs}\nshort-runs: {short}\nnot-before: {nb}\n" + body); p.unlink()
    elif short >= 3:
        HELD.mkdir(exist_ok=True); (HELD / p.name).write_text(f"runs: {runs}\n" + body); p.unlink()
        log(f"held {p.name}: {short} runs under {SHORT_RUN:.0f}s in a row (see {out.name})")
        with (Q / "REPORT.md").open("a") as f:
            f.write(f"\n- {time.strftime('%F %R')} PROBLEM: agy task {p.name} held after {short} no-op runs in a row (tasks-copilot/held/, last output {out.name}); fix the task or its worktree, then move it back.\n")
    else:
        p.rename(DONE / p.name)
    log(f"done {p.name} rc={r.returncode} -> {out.name}")
def safe(d):
    try: run(d)
    except Exception as e:
        log(f"error {d.name}: {e!r}")
        if d.exists(): d.rename(DONE / d.name)
def main():
    for p in RUN.glob("*.md"): p.rename(T / p.name)  # crashed mid-run last time: retry
    if "--selftest" in sys.argv: print("ok", AGY_RUN, os.access(AGY_RUN, os.X_OK)); return
    busy = {}
    while True:
        busy = {k: v for k, v in busy.items() if v.is_alive()}
        if not (Q / "PAUSE-COPILOT").exists():
            for p in sorted(T.glob("*.md")):
                if len(busy) >= MAX_PAR: break
                try:
                    if int(hdr(p.read_text(errors="ignore"), "not-before", "0")) > time.time(): continue
                except ValueError: pass
                dst = RUN / p.name
                try: p.rename(dst)
                except OSError: continue
                th = threading.Thread(target=safe, args=(dst,), daemon=True); th.start(); busy[p.name] = th
        if not busy and Path(__file__).stat().st_mtime != SELF_MTIME:  # code changed and nothing running: reload
            log("reloading (copilot-lane.py changed)"); os.execv(sys.executable, [sys.executable, "-I", __file__] + sys.argv[1:])
        time.sleep(20)
main()
