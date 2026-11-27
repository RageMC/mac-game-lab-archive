#!/usr/bin/env python3
"""fps from a Metal System Trace: per-process deltas of ca-client-present-request rows.
usage: mst-fps.py TRACE [PID]  -> json {fps_samples,fps_avg,fps_min,frame_ms_p99,pid}"""
import json, re, subprocess, sys
from collections import defaultdict


def stats(ts_ns):
    ts = sorted(ts_ns)
    d = [(b - a) / 1e6 for a, b in zip(ts, ts[1:]) if b > a]
    out = {"fps_samples": len(d), "fps_avg": None, "fps_min": None, "frame_ms_p99": None}
    if d:
        sp = sorted(d)
        out.update(fps_avg=round(1000 * len(d) / sum(d), 1), fps_min=round(1000 / sp[-1], 1),
                   frame_ms_p99=round(sp[min(len(sp) - 1, int(len(sp) * 0.99))], 2))
    return out


def parse_xml(xml):
    import xml.etree.ElementTree as ET
    ids, by = {}, defaultdict(list)
    for row in ET.fromstring(xml).iter("row"):
        for e in row.iter():
            if "id" in e.attrib:
                ids[e.attrib["id"]] = e
        t = row[0]
        t = ids.get(t.get("ref"), t)
        proc = row.find("process")
        if proc is None:
            proc = row.find("thread/process")
        proc = ids.get(proc.get("ref"), proc) if proc is not None else None
        pid = proc.find("pid") if proc is not None else None
        if pid is not None and t.text:
            by[int(pid.text)].append(int(t.text))
    return by


def trace_fps(trace, pid=None):
    xml = subprocess.run(["xctrace", "export", "--input", trace, "--xpath",
                          '/trace-toc/run[1]/data/table[@schema="ca-client-present-request"]'],
                         capture_output=True, text=True, timeout=300).stdout
    by = parse_xml(xml)
    if not by:
        return stats([])
    p = pid if pid in by else max(by, key=lambda k: len(by[k]))
    return {**stats(by[p]), "pid": p}


if __name__ == "__main__":
    print(json.dumps(trace_fps(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else None)))
