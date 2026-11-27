#!/usr/bin/env python3
"""Free-model scoreboard (user, 2026-11-08): per model, how many fact-checked answers survived the code quote check
(lab/swarm-self/model-score.jsonl, written by verify-findings.py) plus how many accepted/rejected speed-up ideas came
from it. Writes lab/swarm-self/model-ranking.json {prefer, drop} that tools/llm.py reads to reorder its cloud routes:
models with >=5 samples and >=50% survival go first; >=8 samples with <10% survival are dropped from the 'quality'
list (never from the fallback 'spread'). Zero Claude usage."""
import json, time
from collections import defaultdict
from pathlib import Path

Q = Path.home() / "claude-queue"
SRC, OUT, MD = Q / "lab/swarm-self/model-score.jsonl", Q / "lab/swarm-self/model-ranking.json", Q / "lab/MODEL-SCORE.md"


def main():
    agg = defaultdict(lambda: [0, 0])
    cutoff = time.time() - 7 * 86400
    if SRC.exists():
        for ln in SRC.read_text(errors="ignore").splitlines():
            try:
                r = json.loads(ln)
            except Exception:
                continue
            if r.get("t", 0) >= cutoff and r.get("model", "?") != "?":
                agg[r["model"]][0 if r["ok"] else 1] += 1
    rows = sorted(((m, a[0], a[1]) for m, a in agg.items()), key=lambda x: (-(x[1] / (x[1] + x[2])), -x[1]))
    prefer = [m for m, ok, bad in rows if ok + bad >= 5 and ok / (ok + bad) >= 0.5]
    drop = [m for m, ok, bad in rows if ok + bad >= 8 and ok / (ok + bad) < 0.1]
    OUT.write_text(json.dumps({"prefer": prefer, "drop": drop, "t": int(time.time())}))
    MD.write_text("# Free-model scoreboard (7 days, tools/model-score.py)\n\n| model | survived | rejected | rate |\n|---|---|---|---|\n" +
                  "".join(f"| {m} | {ok} | {bad} | {ok/(ok+bad):.0%} |\n" for m, ok, bad in rows) +
                  f"\nprefer: {prefer}\ndrop: {drop}\n")
    return len(rows)


if __name__ == "__main__":
    print(main())
