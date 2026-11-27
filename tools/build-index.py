#!/usr/bin/env python3
"""Rebuild the knowledge index as a hub plus small group indexes.

knowledge/INDEX.md is the hub (Tier 1, must stay tiny): one line per group.
knowledge/index/<group>.md holds one line per topic:
  - [topic](../topic.md) — YYYY-MM-DD — first heading (<= 90 chars)
Last updated = newest YYYY-MM-DD found in the file, else the file mtime.
Usage: build-index.py   (rewrites both; each group file must stay under 8 KB)
"""
import datetime
import pathlib
import re

KB = pathlib.Path(__file__).resolve().parent.parent / "knowledge"
OUT = KB / "index"
DATE_RE = re.compile(r"\b(20\d{2}-\d{2}-\d{2})\b")
# Ordered: first matching group wins. Anything unmatched goes to "games".
GROUPS = [
    ("runner-ops", r"runner|usage|api-|NEEDS|people|macos-automation|game-lab|gamedb|measured|"
                   r"reverse|anticheat|coverage|free-repro|native-ports|game-compat|wrapper|"
                   r"unmaintained|engine-|oct29-|oct30-|layer-bugs|lab|steam-lab|steam-platform"),
    ("graphics", r"dxmt|d3d|mullion|moltenvk|kosmickrisp|metal|upscal|fsr|positron|gptk|"
                 r"unity|apple|m1-|d9mt|vkd3d|shader|pso"),
    ("wine-mac", r"wine|winemac|crossover|notproton|escapp|sikarugir|steam|hadron|cider|"
                 r"sogen|cave|highball|gstreamer|lowalloc|wow64|macos|mf-video|stall|cx"),
    ("emulation", r"fex|rosetta|tso|x87|ffxi|eac-|vm|varmint|macvr|vr-on|ubisoft|madeira"),
]
GROUP_RE = [(name, re.compile(rx, re.I)) for name, rx in GROUPS]


def group_of(stem):
    for name, rx in GROUP_RE:
        if rx.search(stem):
            return name
    return "games"


def summarize(path):
    text = path.read_text(encoding="utf-8", errors="replace")
    heading = next((l.lstrip("#").strip() for l in text.splitlines() if l.startswith("#")), path.stem)
    dates = DATE_RE.findall(text)
    when = max(dates) if dates else datetime.date.fromtimestamp(path.stat().st_mtime).isoformat()
    heading = " ".join(heading.split())
    if len(heading) > 90:
        heading = heading[:89].rstrip() + "…"
    return when, heading


def main():
    OUT.mkdir(exist_ok=True)
    groups = {}
    for path in sorted(KB.glob("*.md")):
        if path.name == "INDEX.md":
            continue
        groups.setdefault(group_of(path.stem), []).append(path)
    hub = ["# Knowledge index (hub)", "One line per group; each group file lists its topics.", ""]
    for name in sorted(groups):
        lines = [f"# Index: {name}", ""]
        for path in groups[name]:
            when, heading = summarize(path)
            lines.append(f"- [{path.stem}](../{path.name}) — {when} — {heading}")
        body = "\n".join(lines) + "\n"
        (OUT / f"{name}.md").write_text(body, encoding="utf-8")
        hub.append(f"- [{name}](index/{name}.md) — {len(groups[name])} topics — "
                   f"newest {max(summarize(p)[0] for p in groups[name])}")
        size = len(body.encode())
        print(f"{name}: {len(groups[name])} topics, {size} bytes" + ("  OVER 8 KB" if size > 8192 else ""))
    (KB / "INDEX.md").write_text("\n".join(hub) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
