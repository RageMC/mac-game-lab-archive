#!/usr/bin/env python3
"""System scoreboard (user, 2026-11-07: measure whether changes actually make things faster). Per day: Claude tasks,
Claude cost/tokens per task, game runs, best fps per game, speed-hunt findings (raw/verified), applied ideas, free-model
providers. Writes lab/METRICS.md (last 14 days) + lab/metrics.jsonl. Reviews keep a change only if these numbers move
the right way. Zero Claude usage."""
import json, re, time
from collections import defaultdict
from datetime import datetime
from pathlib import Path

Q = Path.home() / "claude-queue"


def day(ts):
    return datetime.fromtimestamp(ts).strftime("%Y-%m-%d")


def task_type(name):
    """Same split as runner.context_role, plus deep dives and lab rounds (a change is judged within its own type)."""
    n = name.lower()
    if "deep-" in n and "oversee" in n:
        return "deep"
    if "oversee" in n:
        return "oversee"
    if "-verify-" in n or re.match(r"\d{8}-\d{6}-verify", n):
        return "verify"
    if re.search(r"lab-\d+|-lab-", n):
        return "lab"
    if any(k in n for k in ("self-fix", "speedup", "knowledge", "wiki", "sweeps", "system-upgrades")):
        return "ops"
    if any(k in n for k in ("self-review", "memory-upkeep", "discovery")):
        return "light"
    return "other"


def per_type():
    """{(day, type): [n, cost, turns, cache_create]} from every finished run log."""
    t = defaultdict(lambda: [0, 0.0, 0, 0])
    for f in (Q / "logs").glob("*.jsonl"):
        try:
            r = json.loads(f.read_text(errors="ignore").strip().splitlines()[-1])
            if r.get("type") != "result":
                continue
        except Exception:
            continue
        a = t[(day(f.stat().st_mtime), task_type(f.name))]
        a[0] += 1
        a[1] += r.get("total_cost_usd") or 0
        a[2] += r.get("num_turns") or 0
        a[3] += (r.get("usage") or {}).get("cache_creation_input_tokens", 0)
    return t


METRIC = {"cost_per_task": lambda a: a[1] / a[0], "turns": lambda a: a[2] / a[0], "cache_create": lambda a: a[3] / a[0]}


def review_changes(t):
    """lab/CHANGES.md lines: - YYYY-MM-DD | what | files | type:<t> metric:<cost_per_task|turns|cache_create> expect:<down|up>.
    Compares the same type 3 days before vs the 2+ days after; REVERT when it moved the wrong way by >15%."""
    p = Q / "lab/CHANGES.md"
    out = ["", "## Change review (same task type, window with no other change of that type, >=5 tasks after; REVERT = worse by more than 15%)", ""]
    if not p.exists():
        return out + ["no lab/CHANGES.md yet"]
    today = datetime.now()
    D = lambda x: datetime.strptime(x, "%Y-%m-%d")
    chg = []
    for ln in p.read_text(errors="ignore").splitlines():
        m = re.match(r"- (\d{4}-\d{2}-\d{2}) \| (.*?) \|.*?type:(\w+) metric:(\w+) expect:(down|up)", ln)
        if m and m.group(4) in METRIC:
            chg.append(m.groups())
    for dt, what, ty, met, exp in chg:
        age = (today - D(dt)).days
        others = [D(c[0]) for c in chg if c[2] == ty and c[:2] != (dt, what)]
        prev = max([d for d in others if d <= D(dt)], default=None)
        nxt = min([d for d in others if d > D(dt)], default=None)
        def avg(lo, hi):
            rows = [a for (k, tt), a in t.items() if tt == ty and lo <= (D(k) - D(dt)).days <= hi]
            n = sum(a[0] for a in rows)
            return n, (METRIC[met]([n, sum(a[1] for a in rows), sum(a[2] for a in rows), sum(a[3] for a in rows)]) if n else None)
        # windows stop at the neighbouring change of the same type (no other change of that type inside either window)
        blo = max(-3, (prev - D(dt)).days + 1) if prev else -3
        ahi = min(5, (nxt - D(dt)).days - 1) if nxt else 5
        if prev == D(dt):
            nb, before, na, after = 0, None, 0, None  # two changes of this type on one day: inseparable
        else:
            nb, before = avg(blo, -1)
            na, after = avg(1, ahi)
        if age < 2:
            v = "WAIT (needs 2 days of runs after the change)"
        elif before is None or after is None or na < 5:
            v = f"insufficient data (need >=5 tasks of type {ty} after, with no other {ty} change in the window; have {na} after, {nb} before)"
        else:
            worse = after > before * 1.15 if exp == "down" else after < before * 0.85
            v = "REVERT" if worse else "KEEP"
        r = lambda x: x if x is None else round(x, 2)
        out.append(f"- {dt} {what[:70]} [{ty}/{met}/{exp}]: before {r(before)} (n={nb}), after {r(after)} (n={na}) -> {v}")
    return out


def main():
    d = defaultdict(lambda: defaultdict(float))
    for f in (Q / "logs").glob("*.jsonl"):
        try:
            last = f.read_text(errors="ignore").strip().splitlines()[-1]
            r = json.loads(last)
            if r.get("type") != "result":
                continue
        except Exception:
            continue
        k = day(f.stat().st_mtime)
        u = r.get("usage", {})
        d[k]["claude_tasks"] += 1
        d[k]["claude_cost_usd"] += r.get("total_cost_usd") or 0
        d[k]["claude_out_tokens"] += u.get("output_tokens", 0)
        d[k]["claude_in_tokens"] += u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0) + u.get("cache_read_input_tokens", 0)
        if re.search(r"lab-\d+|deep-\d+", f.name):
            d[k]["claude_game_tasks"] += 1
    for f in (Q / "lab").glob("*/result-*.json"):
        k = day(f.stat().st_mtime)
        d[k]["game_runs"] += 1
        try:
            fps = json.loads(f.read_text()).get("fps_avg") or 0
            key = f"best_fps_{f.parent.name}"
            d[k][key] = max(d[k][key], fps)
        except Exception:
            pass
    for name, key in (("SPEEDUP-FINDINGS.md", "findings"), ("SPEEDUP-VERIFIED.md", "verified")):
        p = Q / "inbox" / name
        if p.exists():
            for blk in re.split(r"\n## ", p.read_text(errors="ignore")):
                m = re.match(r"(\d{4}-\d{2}-\d{2})", blk)
                if m:
                    d[m.group(1)][key] += sum(1 for l in blk.splitlines() if l.startswith("- "))
    days = sorted(d)[-14:]
    rows = []
    with open(Q / "lab/metrics.jsonl", "w") as f:
        for k in sorted(d):
            f.write(json.dumps({"day": k, **{a: round(b, 3) for a, b in d[k].items()}}) + "\n")
    cols = ["claude_tasks", "claude_cost_usd", "claude_out_tokens", "claude_game_tasks", "game_runs", "findings", "verified"]
    lines = ["# System metrics (tools/metrics.py, zero Claude usage)", "", f"Updated {time.strftime('%Y-%m-%d %H:%M')}. "
             "A change is kept only if these move the right way: more game runs and verified findings per Claude task, "
             "lower cost per task, higher fps.", "", "| day | " + " | ".join(cols) + " | cost/task | best fps |",
             "|" + "---|" * (len(cols) + 3)]
    for k in days:
        r = d[k]
        fps = ", ".join(f"{a[9:]}:{round(b)}" for a, b in r.items() if a.startswith("best_fps_") and b)
        cpt = r["claude_cost_usd"] / r["claude_tasks"] if r["claude_tasks"] else 0
        lines.append(f"| {k} | " + " | ".join(str(round(r[c], 2)) for c in cols) + f" | {cpt:.2f} | {fps} |")
    t = per_type()
    lines += ["", "## Claude cost by task type (last 7 days)", "", "| day | type | tasks | $/task | turns/task | cache_create/task |", "|---|---|---|---|---|---|"]
    for (k, ty), a in sorted(t.items())[-70:]:
        if k in days[-7:]:
            lines.append(f"| {k} | {ty} | {a[0]} | {a[1]/a[0]:.2f} | {a[2]/a[0]:.0f} | {a[3]//a[0]} |")
    lines += review_changes(t)
    (Q / "lab/METRICS.md").write_text("\n".join(lines) + "\n")
    return len(days)


if __name__ == "__main__":
    print(main())
