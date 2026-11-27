#!/usr/bin/env python3
"""List hitches (frames over a limit) in a lab notproton-wine log, by wall time, from the metal-HUD lines.
Usage: hud-hitches.py LOG [MS=100]. Prints the first frame (startup, not a hitch), each HUD line with a long frame, and
fps/p99 with frame 1 dropped (the lab's fps_min counts frame 1, which is always the startup frame)."""
import sys
log, lim = sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 100.0
pres, first = [], None
for line in open(log, errors="replace"):
    if "metal-HUD:" not in line or "<private>" in line:
        continue
    ts = line.split()[1] if len(line.split()) > 1 else "?"
    try:
        v = [float(x) for x in line.split("metal-HUD:", 1)[1].strip().split(",")[3:]]
    except ValueError:
        continue
    p = [x for x in v[0::2] if x > 0]
    if not p:
        continue
    if first is None:
        first = (ts, round(p[0]))
        p = p[1:]
    big = [round(x) for x in p if x > lim]
    if big:
        print(ts, "frames_over_limit", big)
    pres += p
if first:
    print("first frame", first[0], first[1], "ms (startup)")
if pres:
    sp = sorted(pres)
    print(f"without frame 1: frames {len(pres)} avg_fps {1000*len(pres)/sum(pres):.1f} min_fps {1000/sp[-1]:.1f} "
          f"p99_ms {sp[int(len(sp)*0.99)]:.1f} over_{lim:.0f}ms {sum(x > lim for x in pres)} hitch_s {sum(x for x in pres if x > lim)/1000:.1f}")
