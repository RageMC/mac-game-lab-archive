#!/usr/bin/python3 -I
"""Merge finished Antigravity-lane branches (agy/*) into main of a repo (default ~/src/triptych).
Usage: agy-integrate.py [repo] [--merge]   (no flag = list only). Needs a clean main tree; a conflicting merge is aborted and reported.
The caller (Claude integrate chain) must build/test afterwards and push; branches that merged are listed as MERGED."""
import subprocess, sys
from pathlib import Path
def g(repo, *a): return subprocess.run(["git", "-C", str(repo), *a], capture_output=True, text=True)
args = [a for a in sys.argv[1:] if not a.startswith("--")]
repo = Path(args[0]).expanduser() if args else Path.home() / "src/triptych"
brs = [b.strip().lstrip("*+ ") for b in g(repo, "branch", "--list", "agy/*").stdout.splitlines()]
for b in brs:
    ahead = g(repo, "rev-list", "--count", f"main..{b}").stdout.strip()
    if ahead in ("", "0"): print(f"UPTODATE {b}"); continue
    if "--merge" not in sys.argv: print(f"AHEAD {b} {ahead} commits"); continue
    if g(repo, "status", "--porcelain", "--untracked-files=no").stdout.strip(): print("DIRTY main tree: commit/stash first"); sys.exit(2)
    r = g(repo, "merge", "--no-edit", b)
    if r.returncode: g(repo, "merge", "--abort"); print(f"CONFLICT {b}: {r.stdout.strip()[-200:]}")
    else: print(f"MERGED {b} ({ahead} commits)")
