#!/usr/bin/env python3
"""Free local-model digest for the lab's active game (Ollama, no Claude usage). The runner calls this while Claude waits
on pacing. Python gathers the facts (results, first error lines, tried changes, knowledge lines); the local model only
condenses them and proposes untried ideas. Writes lab/<id>/LOCAL-DIGEST.md, which lab attempts read first."""
import json, re, sys, urllib.request
from pathlib import Path

Q = Path.home() / "claude-queue"
appid = sys.argv[1]
d = Q / "lab" / appid
if not d.is_dir() or not any(f.is_file() for f in d.iterdir()):
    # a just-downloaded game has no lab files yet: nothing to digest (FileNotFoundError on write every 30 min, 2026-11-05)
    print(f"skipped {appid}: no lab files yet")
    sys.exit(0)
lab = json.loads((Q / "lab/state.json").read_text())
g = lab["games"].get(appid, {})
name = g.get("name") or appid
facts = [f"Game: {name} (Steam {appid}), status {g.get('status')}: {g.get('why')}",
         "Changes already tried: " + "; ".join(g.get("changes", [])[-30:])]
for f in sorted(d.glob("result-*.json"))[-6:]:
    try:
        r = json.loads(f.read_text())
        facts.append(f"{f.name}: " + ", ".join(f"{k}={r.get(k)}" for k in
                     ("wine_started", "exited_early_at_s", "fps_avg", "fps_min", "frame_ms_p99", "failure_classes", "tool")))
    except Exception:
        pass
for f in sorted(d.glob("*.log"), key=lambda p: p.stat().st_mtime)[-3:]:
    errs = [l.strip()[:200] for l in f.read_text(errors="ignore").splitlines()
            if re.search(r"err|fail|exception|assert|crash|unimplemented|not found", l, re.I)]
    facts.append(f"{f.name} first error lines:\n" + "\n".join(list(dict.fromkeys(errs))[:25]))
for f in (d / "APPROACHES.md", d / "NOTES.md"):
    if f.exists():
        facts.append(f"{f.name}:\n" + f.read_text(errors="ignore")[:2500])
kn = []
key = re.escape(name.split(" - ")[0][:25])
for f in list((Q / "knowledge").glob("*.md")) + [Path.home() / "src/GAME-COMPAT.md"]:
    if f.exists():
        kn += [l.strip()[:250] for l in f.read_text(errors="ignore").splitlines() if re.search(key, l, re.I) or appid in l]
facts.append("Knowledge lines:\n" + "\n".join(kn[:40]))
prompt = ("\n\n".join(facts)[:14000] + "\n\nYou are helping make this Windows game run perfectly on an M1 Max Mac (NotProton/"
          "CrossOver, DXMT/D3DMetal/DXVK). Using ONLY the facts above, write markdown with two sections. '## Digest': at most "
          "12 bullets: what each attempt tried, what happened, the most telling error lines, fps. '## Untried ideas': up to 6 "
          "concrete changes NOT in the tried list (backend, env var, DLL override, Wine/DXMT build, config edit), each with "
          "why. Mark guesses as guesses. No preamble.")
sys.path.insert(0, str(Path(__file__).parent))
import llm
out, model = llm.ask(prompt, 1200)
(d / "LOCAL-DIGEST.md").write_text(f"# Local digest: {name} ({model}, free model, unverified; check before acting)\n\n{out.strip()}\n")
print(f"wrote {d / 'LOCAL-DIGEST.md'}")
