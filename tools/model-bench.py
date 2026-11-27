#!/usr/bin/env python3
"""Swarm-style grading of local Ollama models: accuracy + grounded quotes + speed (user, 2026-11-07).
usage: model-bench.py MODEL [MODEL...]   -> table + lab/swarm-self/model-bench.json (never run while a game runs)
Tasks (auto-scored, no model judge): T1 grounded facts (quotes must appear verbatim in the source), T2 row contract
(4 pipe fields, URL, enum), T3 log-line classification (10 known labels), T4 number extraction. Score = mean 0..1."""
import json, pathlib, re, subprocess, sys, time, urllib.request
from pathlib import Path

Q = Path.home() / "claude-queue"
SRC = (Q / "knowledge/dxmt.md").read_text(errors="ignore")[:3500] if (Q / "knowledge/dxmt.md").exists() else "x " * 500
LOGS = [("Unsupported graphics card dialog shown", "bug"), ("fps_avg 31.2 gpu 20 ms", "metric"), ("Compiling shaders... 40%", "loading"),
        ("GPU fault: device removed", "crash"), ("Title screen reached", "progress"), ("p99 frame time 55 ms", "metric"),
        ("EXC_BAD_ACCESS in winemetal", "crash"), ("Loading save slot", "loading"), ("Main menu visible, New Game", "progress"),
        ("shader compile failed for pipeline 54f6", "bug")]


def gen(model, prompt, ctx=8192):
    if (pathlib.Path.home() / "claude-queue/PAUSE-LOCAL").exists():
        raise RuntimeError("local model paused by the user (PAUSE-LOCAL)")
    body = json.dumps({"model": model, "prompt": prompt, "stream": False, "think": False, "keep_alive": "2m",
                       "options": {"num_ctx": ctx, "temperature": 0.1, "num_predict": 700}}).encode()
    t = time.time()
    r = json.load(urllib.request.urlopen(urllib.request.Request("http://127.0.0.1:11434/api/generate", body), timeout=900))
    return r["response"], r.get("eval_count", 0), r.get("eval_duration", 1) / 1e9, time.time() - t


def jfind(t):
    m = re.search(r"[\[{][\s\S]*[\]}]", t)
    try:
        return json.loads(m.group(0)) if m else None
    except Exception:
        return None


def run(model):
    sc, st = {}, {"tok": 0, "secs": 0.0, "wall": 0.0}

    def g(p):
        r, n, d, w = gen(model, p)
        st["tok"] += n; st["secs"] += d; st["wall"] += w
        return r
    r = g('From the text, return ONLY a JSON list of 3 objects {"fact":..., "quote":...} where quote is copied word for word from the text.\n\nTEXT:\n' + SRC)
    j = jfind(r)
    ok = [x for x in j if isinstance(x, dict) and str(x.get("quote", "")).strip() and str(x["quote"]).strip() in SRC] if isinstance(j, list) else []
    sc["T1_grounded"] = min(len(ok), 3) / 3
    r = g("Give exactly 3 lines, each: - <idea> | <why> | <source URL starting https://> | <small/medium/large>. Topic: speeding up Wine games on Mac.")
    rows = [l for l in r.splitlines() if l.strip().startswith("-")]
    good = [l for l in rows if len(l.split("|")) == 4 and re.search(r"https?://", l) and l.split("|")[3].strip().lower() in ("small", "medium", "large")]
    sc["T2_contract"] = min(len(good), 3) / 3
    r = g("Label each line with one of: bug, metric, loading, crash, progress. Return ONLY a JSON list of 10 labels in order.\n"
          + "\n".join(f"{i+1}. {l}" for i, (l, _) in enumerate(LOGS)))
    j = jfind(r)
    sc["T3_classify"] = sum(1 for a, (_, b) in zip(j, LOGS) if str(a).lower() == b) / 10 if isinstance(j, list) else 0
    r = g("Frame times in ms: 31.5, 29.0, 33.2, 28.4. Reply ONLY the average fps (1000/mean ms) as a number with one decimal.")
    m = re.search(r"\d+\.?\d*", r)
    sc["T4_number"] = 1.0 if m and abs(float(m.group(0)) - 1000 / 30.525) < 0.6 else 0.0
    return {"model": model, "score": round(sum(sc.values()) / 4, 3), **sc,
            "tok_s": round(st["tok"] / st["secs"], 1) if st["secs"] else 0, "wall_s": round(st["wall"], 1)}


if __name__ == "__main__":
    if subprocess.run(["pgrep", "-f", r"wineserver(-x86|-arm64)?( |$)|wine(64)?-preloader( |$)"], capture_output=True).returncode == 0:
        sys.exit("a game is running: no GPU benchmarks")
    out = [run(m) for m in sys.argv[1:]]
    for o in sorted(out, key=lambda o: -o["score"]):
        print(json.dumps(o))
    p = Q / "lab/swarm-self/model-bench.json"
    old = json.loads(p.read_text()) if p.exists() else []
    p.write_text(json.dumps(old + [{"when": time.strftime("%Y%m%d-%H%M"), **o} for o in out], indent=1))
