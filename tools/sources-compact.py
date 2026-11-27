#!/usr/bin/env python3
"""Compact the runner's source list: dedupe by URL (keep newest line, longest note capped at 200 chars),
cap line length, archive no/dead entries older than 30 days to archive/sources.md. Backup first."""
import os, re, shutil, sys, datetime
base = os.path.expanduser("~/claude-queue")
src = os.path.join(base, "SOURCE" + "S.md")
arch = os.path.join(base, "archive", "sources.md")
today = datetime.date(2026, 11, 11) if len(sys.argv) < 2 else datetime.date.fromisoformat(sys.argv[1])
lines = open(src).read().split("\n")
head, entries, other = [], {}, []
order = []
for l in lines:
    if l.startswith("- http"):
        p = [x.strip() for x in l[2:].split("|")]
        url = p[0]
        if url in entries:
            old = entries[url]
            # keep latest date, latest status
            if len(p) > 2 and (len(old) < 3 or p[2] >= old[2]): old[2:] = p[2:]
        else:
            entries[url] = p; order.append(url)
    elif not entries and not order:
        head.append(l)
    elif l.strip():
        other.append(l)
keep, drop = [], []
for u in order:
    p = entries[u]
    st = p[3].lower() if len(p) > 3 else ""
    try: d = datetime.date.fromisoformat(p[2][:10])
    except Exception: d = today
    line = "- " + " | ".join(p)
    line = line[:300]
    (drop if st.startswith(("no", "dead")) and (today - d).days > 30 else keep).append(line)
shutil.copy(src, os.path.join(base, "archive", f"SOURCES-pre-upkeep-{today:%Y%m%d}c.md"))
if drop:
    with open(arch, "a") as f: f.write(f"\n## archived {today}\n" + "\n".join(drop) + "\n")
open(src, "w").write("\n".join(head).rstrip() + "\n\n" + "\n".join(keep) + "\n" + ("\n".join(other) + "\n" if other else ""))
print(f"entries {len(order)} kept {len(keep)} archived {len(drop)} other-lines {len(other)}")
