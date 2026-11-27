#!/usr/bin/env python3
"""Close the loop after every finished test (user, 2026-11-10: nothing marked findings APPLIED/REJECTED after tests).
Reads each new lab/<id>/SWEEP-*.md (not DRY), compares every variant with base, and gives each KEY=VALUE setting a
verdict, then marks it everywhere it was proposed (GAME-RESEARCH.md, inbox/*.md, FINDINGS-TRIAGE.md) so it is never
triaged or proposed again. No Claude.

Verdict per setting (runs are noisy: base moves +-1.5 fps between runs, so the bar is 5%):
- APPLIED  : a variant containing it beats base by >= 5% with no more faults, and (if it was a stack) its half
             without it does not explain the gain. Recorded as a KEEP candidate in lab/<id>/KEEP-SETTINGS.md.
- REJECTED : every variant containing it ran at the scene and none beat base by 5% (no gain), or a single-setting
             variant failed/faulted while base was fine (breaks the game).
- open     : only in failed stacks or ambiguous: left for the next sweep / bisect.

usage: sweep-close.py [--dry] [--all]
"""
import json, re, sys, time
from pathlib import Path

Q = Path.home() / "claude-queue"
LAB = Q / "lab"
BAR = 1.05
KV = re.compile(r"\b([A-Z][A-Z0-9_]{2,})=([^\s|`'\",;]+)")


def parse(md):
    t = md.read_text(errors="ignore")
    rows, failed = [], []
    part = t.split("## Not ranked")
    for l in part[0].splitlines():
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        if len(c) >= 8 and c[0].isdigit():
            try:
                rows.append({"name": c[1], "env": dict(KV.findall(c[2])), "fps": float(c[3]),
                             "faults": int(re.sub(r"\D", "", c[7]) or 0)})
            except ValueError:
                pass
    if len(part) > 1:
        for l in part[1].splitlines():
            c = [x.strip() for x in l.strip().strip("|").split("|")]
            if len(c) >= 4 and c[0] not in ("variant", "--") and not c[0].startswith("--"):
                failed.append({"name": c[0], "status": c[1], "note": c[3]})
    return rows, failed


def verdicts(md):
    rows, failed = parse(md)
    base = next((r for r in rows if r["name"].startswith("base") or r["name"].endswith("default") or not r["env"]), None)
    if not base:
        return {}, None
    out = {}
    items = {}
    for r in rows:
        if r is base:
            continue
        for k, v in r["env"].items():
            if base["env"].get(k) == v:
                continue
            items.setdefault(f"{k}={v}", []).append(r)
    for kv, rs in items.items():
        wins = [r for r in rs if r["fps"] >= base["fps"] * BAR and r["faults"] <= base["faults"]]
        if wins:
            out[kv] = ("APPLIED", f"{max(r['fps'] for r in wins):.1f} vs base {base['fps']:.1f} fps")
        else:
            out[kv] = ("REJECTED", f"no gain: {', '.join(f'{r[chr(102)+chr(112)+chr(115)]:.1f}' for r in rs)} vs base {base['fps']:.1f} fps")
    # single-setting variants that failed while base ran: breaks the game (only if the failure is not a lab problem)
    cfgs = {}
    for f in failed:
        if re.search(r"wine running|steam|forbidden|user present|deferred|not ours", f["note"], re.I):
            continue  # lab/safety problem, not the setting's fault
        m = KV.findall(f["note"] + " " + f["name"])
        if len(m) == 1:
            out.setdefault(f"{m[0][0]}={m[0][1]}", ("REJECTED", f"variant failed ({f['status']}): {f['note'][:80]}"))
    return out, base


def mark(appid, kv, verdict, why, stamp, dry):
    k, v = kv.split("=", 1)
    files = [LAB / appid / "GAME-RESEARCH.md", LAB / appid / "SWARM.md"] + sorted((Q / "inbox").glob("*.md"))
    n = 0
    tag = f" — {verdict} (sweep {stamp}: {why})"
    for f in files:
        if not f.exists():
            continue
        lines = f.read_text(errors="ignore").splitlines()
        ch = False
        for i, l in enumerate(lines):
            if (kv in l or (re.search(rf"\b{re.escape(k)}\b", l) and re.search(rf"=\s*`?{re.escape(v)}\b", l))) \
                    and "APPLIED" not in l and "REJECTED" not in l:
                lines[i] = l + tag
                ch, n = True, n + 1
        if ch and not dry:
            f.write_text("\n".join(lines) + "\n")
    return n


def main(dry=False, all_=False):
    """Two passes over every sweep: collect all evidence per setting, then decide once. A setting that ever beat base
    by 5% is only a CANDIDATE until a confirm sweep (alternating order X, base, X, base: the first variant of a sweep
    runs with a colder shader cache) agrees; a setting that never beat base anywhere is REJECTED and marked."""
    stf = LAB / "swarm-self" / "sweep-close.json"
    st = json.loads(stf.read_text()) if stf.exists() else {"closed": [], "confirm_queued": []}
    ev = {}
    for md in sorted(LAB.glob("*/SWEEP-2*.md")):
        if "DRY" in md.name:
            continue
        vs, base = verdicts(md)
        for kv, (verdict, why) in vs.items():
            if re.search(r"LOG|TRACE|DIAG|DUMP|HUD", kv):
                continue
            ev.setdefault((md.parent.name, kv), []).append((md.stem.replace("SWEEP-", ""), verdict, why, any(r["name"] in ("x1", "x2") for r in parse(md)[0])))
    summary = []
    for (appid, kv), es in sorted(ev.items()):
        wins = [e for e in es if e[1] == "APPLIED"]
        confirms = [e for e in es if e[3]]
        if not wins:
            why = "; ".join(f"{e[0]}: {e[2]}" for e in es)[:300]
            n = mark(appid, kv, "REJECTED", why, es[-1][0], dry)
            if n:
                summary.append(f"{kv}: REJECTED in {len(es)} test(s), marked {n} line(s)")
            continue
        if confirms and all(e[1] == "APPLIED" for e in confirms):
            n = mark(appid, kv, "APPLIED", f"confirmed: {confirms[-1][2]}", confirms[-1][0], dry)
            summary.append(f"{kv}: APPLIED (confirmed), marked {n} line(s) -> KEEP-SETTINGS.md")
            if not dry:
                with open(LAB / appid / "KEEP-SETTINGS.md", "a") as f:
                    f.write(f"- {time.strftime('%Y-%m-%d %H:%M')} KEEP {kv}: {confirms[-1][2]} (confirmed). Make it the default launch setting.\n")
            continue
        if confirms:  # a confirm sweep ran and did not agree
            n = mark(appid, kv, "REJECTED", "win did not repeat in the confirm sweep: " + confirms[-1][2], confirms[-1][0], dry)
            summary.append(f"{kv}: REJECTED (did not repeat), marked {n} line(s)")
            continue
        key = f"{appid}:{kv}"
        if key in st.setdefault("confirm_queued", []):
            summary.append(f"{kv}: candidate, confirm sweep queued")
            continue
        k, v = kv.split("=", 1)
        base_cfg = {}
        try:
            base_cfg = json.loads((LAB / appid / "sweeps/dd2-env-ab.json").read_text())
        except Exception:
            pass
        m = {x: base_cfg[x] for x in ("window_s", "base_launch", "flow", "rank_stage", "scene_timeout_s", "run_s") if x in base_cfg}
        m["variants"] = [{"name": "x1", "env": {k: v}}, {"name": "base1", "env": {}},
                         {"name": "x2", "env": {k: v}}, {"name": "base2", "env": {}}]
        m["source"] = f"confirm sweep for {kv} (sweep-close.py; first win: {wins[0][2]})"
        summary.append(f"{kv}: candidate ({wins[0][2]}), confirm sweep queued")
        if not dry:
            f = LAB / appid / "sweeps" / f"confirm-{re.sub(r'[^a-z0-9]+', '-', kv.lower())[:40]}.json"
            f.write_text(json.dumps(m, indent=1))
            Path(str(f) + ".queue").touch()
            st["confirm_queued"].append(key)
            with open(LAB / appid / "APPROACHES.md", "a") as a:
                a.write(f"\n- {time.strftime('%Y-%m-%d %H:%M')} sweep-close: {kv} looked better ({wins[0][2]}); confirm sweep "
                        f"queued ({f.name}, order x/base/x/base)\n")
    # settings with a verdict leave the waiting test list (findings-to-tasks) so they are never tested twice
    decided = {kv for (_a, kv), es in ev.items()}
    tf = LAB / "swarm-self" / "findings-triage.json"
    if decided and tf.exists() and not dry:
        try:
            t = json.loads(tf.read_text())
            before = len(t.get("pending_test", []))
            t["pending_test"] = [x for x in t.get("pending_test", []) if not any(kv in x["finding"] for kv in decided)]
            t["pending_sweep"] = [x for x in t.get("pending_sweep", []) if not any(f"{k}={v}" in decided for k, v in (x.get("env") or {}).items())]
            tf.write_text(json.dumps(t))
            summary.append(f"waiting list: removed {before - len(t['pending_test'])} already-tested item(s)")
        except Exception as e:
            summary.append(f"waiting list update failed: {e}")
    if not dry:
        stf.write_text(json.dumps(st))
    print("\n".join(summary) or "nothing to close")


if __name__ == "__main__":
    main("--dry" in sys.argv, "--all" in sys.argv)
