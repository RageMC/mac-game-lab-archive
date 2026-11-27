#!/usr/bin/env python3
"""Free-model patch attempts for code-level fixes (user, 2026-11-07). Models draft, code gates, Claude reviews survivors.
usage: patch-try.py APPID REPO "problem statement" FILE [FILE...] [--n 4] [--build "cmd run in a scratch copy"] [--test "cmd"]
       patch-try.py --selftest
For each candidate (free cloud models via tools/llm.py, route=spread): extract a unified diff -> `git apply --check` on a
scratch copy of REPO -> apply -> optional build/test commands (exit 0 required). Survivors are saved as
lab/<id>/patches/cand-<stamp>-<k>.diff and listed in patches/index.json with a ready sweep variant (install/restore are
left for Claude to fill). Nothing is applied to REPO itself, to the user's games, or to any installed runner."""
import json, re, shutil, subprocess, sys, tempfile, time
from pathlib import Path

Q = Path.home() / "claude-queue"
sys.path.insert(0, str(Q / "tools"))


def extract_diff(text):
    m = re.search(r"```(?:diff|patch)?\n([\s\S]*?)```", text)
    d = (m.group(1) if m else text).strip("\n")
    return d + "\n" if re.search(r"^--- .*\n\+\+\+ ", d, re.M) else None


def try_one(repo, diff, build=None, test=None):
    """-> (ok, stage, detail). Works on a scratch copy; the repo is never touched."""
    with tempfile.TemporaryDirectory() as td:
        wt = Path(td) / "r"
        shutil.copytree(repo, wt, symlinks=True, ignore=shutil.ignore_patterns("build*", "install", "*.log", "external"))
        pf = Path(td) / "c.diff"
        pf.write_text(diff)
        for stage, cmd in (("check", ["git", "apply", "--check", str(pf)]), ("apply", ["git", "apply", str(pf)])):
            r = subprocess.run(cmd, cwd=wt, capture_output=True, text=True)
            if r.returncode:
                return False, stage, r.stderr[-300:]
        for stage, cmd in (("build", build), ("test", test)):
            if cmd:
                r = subprocess.run(cmd, shell=True, cwd=wt, capture_output=True, text=True, timeout=3600)
                if r.returncode:
                    return False, stage, (r.stdout + r.stderr)[-300:]
    return True, "ok", ""


def run(appid, repo, problem, files, n=4, build=None, test=None, ask=None):
    if ask is None:
        import llm
        ask = lambda p: llm.ask(p, 1500, route="spread")[0]
    src = "\n\n".join(f"### {f}\n{Path(repo, f).read_text(errors='ignore')[:6000]}" for f in files)
    prompt = ("You are patching C/C++ code. Problem: " + problem + "\nReply with ONE unified diff (git format, paths relative to the "
              "repo root, minimal change) in a ```diff block, nothing else.\n\n" + src)
    out = Path(Q, "lab", appid, "patches")
    out.mkdir(parents=True, exist_ok=True)
    stamp, idx, res = time.strftime("%Y%m%d-%H%M"), out / "index.json", []
    for k in range(n):
        try:
            d = extract_diff(ask(prompt))
        except Exception as e:
            res.append({"k": k, "ok": False, "stage": "ask", "detail": str(e)[:100]}); continue
        if not d:
            res.append({"k": k, "ok": False, "stage": "extract", "detail": "no diff in reply"}); continue
        ok, stage, detail = try_one(repo, d, build, test)
        r = {"k": k, "ok": ok, "stage": stage, "detail": detail}
        if ok:
            f = out / f"cand-{stamp}-{k}.diff"
            f.write_text(d)
            r.update(file=str(f), sweep_variant={"name": f"patch-{stamp}-{k}", "env": {}, "install": "FILL", "restore": "FILL",
                                                 "gate": f"{Q}/tests/run-all.sh"})
        res.append(r)
    old = json.loads(idx.read_text()) if idx.exists() else []
    idx.write_text(json.dumps(old + [{"when": stamp, "problem": problem[:200], **r} for r in res], indent=1))
    return res


def selftest():
    with tempfile.TemporaryDirectory() as td:
        repo = Path(td) / "repo"; repo.mkdir()
        subprocess.run(["git", "init", "-q"], cwd=repo)
        (repo / "a.c").write_text("int f(void) {\n    return 1;\n}\n")
        good = "```diff\n--- a/a.c\n+++ b/a.c\n@@ -1,3 +1,3 @@\n int f(void) {\n-    return 1;\n+    return 2;\n }\n```"
        bad = "```diff\n--- a/a.c\n+++ b/a.c\n@@ -1,3 +1,3 @@\n int f(void) {\n-    return 9;\n+    return 2;\n }\n```"
        replies = iter([good, bad, "no diff here"])
        global Q
        Q = Path(td) / "q"
        res = run("x", repo, "f should return 2", ["a.c"], n=3, build="grep -q 'return 2' a.c", ask=lambda p: next(replies))
        assert [r["ok"] for r in res] == [True, False, False], res
        assert res[1]["stage"] == "check" and res[2]["stage"] == "extract"
        assert (repo / "a.c").read_text().count("return 1") == 1   # repo untouched
        assert (Path(td) / "q/lab/x/patches/index.json").exists()
    print("patch-try selftest ok")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--selftest"]:
        selftest()
    elif len(a) >= 4:
        opt = lambda f: a[a.index(f) + 1] if f in a else None
        files = [x for x in a[3:] if not x.startswith("--") and x not in (opt("--n"), opt("--build"), opt("--test"))]
        print(json.dumps(run(a[0], a[1], a[2], files, int(opt("--n") or 4), opt("--build"), opt("--test")), indent=1))
    else:
        print(__doc__)
