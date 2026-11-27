#!/usr/bin/env python3
"""Present rate and drawable waits of a game in a Metal System Trace (game-lab mst-*.trace).

usage: mst-drawable-wait.py TRACE [PROCESS_SUBSTRING]
Prints present fps and interval p50/p90/p99 (table ca-client-present-request), then nextDrawable waits
(ca-client-buffer-wait-interval). Read them together: waits at a 60 fps present rate are a normal vsync cap. Slow presents
with no waits and a low GPU time mean the CPU or thread sync is the limit (Crime Scene Cleaner 2026-11-04 gameplay:
34.7 fps, p50 28.3 ms, 0 waits, GPU 12 ms)."""
import re
import subprocess
import sys


def table(trace, schema):
    x = subprocess.run(["xcrun", "xctrace", "export", "--input", trace, "--xpath",
                        f'/trace-toc/run[@number="1"]/data/table[@schema="{schema}"]'],
                       capture_output=True, text=True, timeout=600).stdout
    return x, dict(re.findall(r'<thread id="(\d+)" fmt="([^"]+)"', x))


def main():
    trace, proc = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else ".exe")
    x, names = table(trace, "ca-client-present-request")
    g = [int(s) for s, t in re.findall(r'<row><start-time[^>]*>(\d+)</start-time>.*?<thread (?:id|ref)="(\d+)"', x)
         if proc in names.get(t, "")]
    if len(g) > 2:
        iv = sorted((b - a) / 1e6 for a, b in zip(g, g[1:]))
        print(f"presents {len(g)} fps {len(g) / ((g[-1] - g[0]) / 1e9):.1f} interval_p50_ms {iv[len(iv) // 2]:.1f} "
              f"p90_ms {iv[int(len(iv) * .9)]:.1f} p99_ms {iv[int(len(iv) * .99)]:.1f}")
    else:
        print(f"no presents for '{proc}'")
    x, names = table(trace, "ca-client-buffer-wait-interval")
    rows = re.findall(r'<row><start-time[^>]*>(\d+)</start-time><duration[^>]*>(\d+)</duration><thread (?:id|ref)="(\d+)"', x)
    d = [(int(s), int(du)) for s, du, t in rows if proc in names.get(t, "")]
    if len(d) < 2:
        print(f"no drawable waits for '{proc}'")
        return 0
    ds = sorted(du for _, du in d)
    span = (d[-1][0] - d[0][0]) / 1e9
    q = lambda f: ds[min(len(ds) - 1, int(len(ds) * f))] / 1e6
    print(f"waits {len(d)} span_s {span:.1f} rate_per_s {len(d) / span:.1f} wait_share {100 * sum(ds) / 1e9 / span:.1f}% "
          f"p50_ms {q(.5):.2f} p90_ms {q(.9):.2f} p99_ms {q(.99):.2f} max_ms {ds[-1] / 1e6:.1f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
