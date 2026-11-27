#!/opt/homebrew/bin/python3
"""free-lane: the free-model part of the shared project board (added 2026-11-15, user: "try everything").

1. Jobs: ~/claude-queue/tasks-free/*.md -> running/ -> done/<name>.md + done/<name>.out.md
   Headers (first lines, optional): cwd: DIR   files: a.swift b.md (relative to cwd, appended, 60 KB cap)
   mode: wise (second opinion + synthesis; default) | fast
2. Auto-review: every new commit on ~/src/triptych gets a free-model review appended to
   ~/claude-queue/inbox/triptych-autoreview.md (the project chat reads it).
Free models only (freellmpool). Private paths are masked; nothing secret is sent. Pause: touch ~/claude-queue/PAUSE-FREE
"""
import os, re, shutil, subprocess, time, json, traceback
from pathlib import Path
from datetime import datetime

Q = Path.home() / "claude-queue"
T = Q / "tasks-free"
LOG = Q / "logs/free-lane.log"
REPOS = {"triptych": Path.home() / "src/triptych"}
STATE = Q / "logs/free-lane-state.json"
FLP = shutil.which("freellmpool") or str(Path.home() / ".local/bin/freellmpool")
HOME = str(Path.home())


def log(m):
    with open(LOG, "a") as f:
        f.write(f"{datetime.now():%F %H:%M:%S} {m}\n")


def mask(s):
    return s.replace(HOME, "~")


def ask(prompt, system, wise=True, tokens=4096):
    cmd = [FLP, "ask", "-s", system, "--routing", "quality", "--max-tokens", str(tokens), "--timeout", "240"]
    if wise:
        cmd += ["--mode", "wise", "--second-opinion", "--synthesize"]
    out, rc = "", 1
    for attempt in (cmd, [c for c in cmd if c not in ("--mode", "wise", "--second-opinion", "--synthesize")],
                    [FLP, "ask", "-s", system, "--routing", "agent", "--max-tokens", str(tokens), "--timeout", "240"]):
        r = subprocess.run(attempt + [mask(prompt)[:120000]], capture_output=True, text=True, timeout=900)
        out, rc = (r.stdout.strip() or r.stderr.strip()[-2000:]), r.returncode
        if rc == 0 and "(failed)" not in out[:3000] and "AllProvidersExhausted" not in out[:3000]:
            break
    return out, rc


def run_job(p):
    for d in ("running", "done"):
        (T / d).mkdir(parents=True, exist_ok=True)
    run = T / "running" / p.name
    shutil.move(p, run)
    body = run.read_text()
    cwd = Path(os.path.expanduser((re.search(r"^cwd:\s*(.+)$", body, re.M) or [None, HOME])[1].strip()))
    files = (re.search(r"^files:\s*(.+)$", body, re.M) or [None, ""])[1].split()
    wise = not re.search(r"^mode:\s*fast", body, re.M)
    ctx = ""
    for f in files:
        fp = (cwd / f)
        try:
            ctx += f"\n\n--- {f} ---\n" + fp.read_text(errors="replace")[:60000]
        except Exception as e:
            ctx += f"\n\n--- {f}: unreadable ({e}) ---"
        if len(ctx) > 60000:
            ctx = ctx[:60000] + "\n[truncated]"
            break
    sysmsg = ("You are a careful engineering assistant working on a private hobby project. Answer the job exactly. "
              "Quote file lines you rely on; say 'unsure' instead of guessing; no filler.")
    t0 = time.time()
    out, rc = ask(body + ctx, sysmsg, wise)
    (T / "done" / (run.stem + ".out.md")).write_text(f"# {run.stem} ({datetime.now():%F %H:%M}, rc {rc}, "
                                                    f"{time.time() - t0:.0f}s)\n\n{out}\n")
    shutil.move(run, T / "done" / run.name)
    log(f"job {run.name} rc={rc} {time.time() - t0:.0f}s")


def review_commits(state):
    for name, repo in REPOS.items():
        if not (repo / ".git").exists():
            continue
        head = subprocess.run(["git", "-C", repo, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
        last = state.get(name)
        if not last:
            state[name] = head
            continue
        if head == last:
            continue
        revs = subprocess.run(["git", "-C", repo, "rev-list", "--reverse", f"{last}..{head}"],
                              capture_output=True, text=True).stdout.split()[-8:]
        for rev in revs:
            files = subprocess.run(["git", "-C", repo, "show", "--name-only", "--format=", rev],
                                   capture_output=True, text=True).stdout.split()
            code = [f for f in files if not re.search(r"docs/research/SWARM|\.md$|\.png$|\.json$", f)]
            if not code:
                continue
            diff = subprocess.run(["git", "-C", repo, "show", "--stat", "-p", "-U4", rev],
                                  capture_output=True, text=True, errors="replace").stdout[:50000]
            out, rc = ask("Review this commit for real bugs only (logic errors, wrong bounds/sizes, races, leaks, "
                          "missing error handling, emulator spec violations). For each: file:line, the problem, a "
                          "concrete fix. If nothing is wrong, say 'no issues'.\n\n" + diff,
                          "You are a strict senior systems/emulator code reviewer. No style nits.", False, 3000)
            with open(Q / "inbox" / f"{name}-autoreview.md", "a") as f:
                subj = diff.split("\n", 6)[4].strip() if diff.count("\n") > 5 else rev
                f.write(f"\n## {datetime.now():%F %H:%M} {rev[:9]} {subj[:90]}\n\n{out.strip()[:6000]}\n")
            log(f"review {name} {rev[:9]} rc={rc}")
        state[name] = head


def main():
    state = json.loads(STATE.read_text()) if STATE.exists() else {}
    (Q / "inbox").mkdir(exist_ok=True)
    T.mkdir(exist_ok=True)
    for p in (T / "running").glob("*.md") if (T / "running").exists() else []:
        shutil.move(p, T / p.name)  # requeue jobs cut off by a restart
    log("start")
    while True:
        try:
            if not (Q / "PAUSE-FREE").exists():
                jobs = sorted(T.glob("*.md"), key=lambda p: p.stat().st_mtime)
                if jobs:
                    run_job(jobs[0])
                    continue
                review_commits(state)
                STATE.write_text(json.dumps(state))
        except Exception:
            log("error " + traceback.format_exc()[-800:])
        time.sleep(60)


if __name__ == "__main__":
    main()
