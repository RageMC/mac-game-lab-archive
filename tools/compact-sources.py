#!/usr/bin/env python3
"""Compact SOURCES.md to one line per source.

Line format: - URL | what | first seen | yes/no/watch/dead | note
Usage: compact-sources.py [--apply]   (default: dry run, prints stats)
Sources marked no/dead and first seen more than 30 days before today move to
archive/sources.md (appended). A full copy is kept by the caller in archive/.
"""
import datetime
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "SOURCES.md"
ARCHIVE = ROOT / "archive" / "sources.md"
WHAT_MAX, NOTE_MAX = 90, 120
DATE_RE = re.compile(r"(\d{4})-(\d{1,2})-(\d{1,2})")


def clip(text, limit):
    text = " ".join(text.split())
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


def parse(line):
    parts = [p.strip() for p in line[2:].split(" | ")]
    url = parts[0].split(" ")[0]
    rest = parts[1:]
    what = rest[0] if len(rest) > 0 else ""
    date = rest[1] if len(rest) > 1 else ""
    useful = rest[2].lower() if len(rest) > 2 else ""
    note = " | ".join(rest[3:]) if len(rest) > 3 else ""
    if useful not in {"yes", "no", "watch", "dead"}:
        useful = "watch"
    return url, what, date, useful, note


def main():
    apply = "--apply" in sys.argv
    lines = SRC.read_text(encoding="utf-8").splitlines()
    header = [l for l in lines[:2] if not l.startswith("- http")]
    today = datetime.date.today()
    cutoff = today - datetime.timedelta(days=30)
    seen, keep, moved = set(), [], []
    for line in lines:
        if not line.startswith("- http"):
            continue
        url, what, date, useful, note = parse(line)
        if url in seen:
            continue
        seen.add(url)
        m = DATE_RE.search(date)
        when = datetime.date(*map(int, m.groups())) if m else None
        row = f"- {url} | {clip(what, WHAT_MAX)} | {date or '?'} | {useful} | {clip(note, NOTE_MAX)}".rstrip(" |")
        if useful in {"no", "dead"} and when and when < cutoff:
            moved.append(row)
        else:
            keep.append(row)
    print(f"input lines={len(lines)} unique_sources={len(seen)} keep={len(keep)} archive={len(moved)}")
    if not apply:
        print("dry run; pass --apply to write")
        return
    out = header + [
        "Compact form (one line per source). Full history: archive/SOURCES-pre-upkeep-20261031.md",
        "",
    ] + keep
    SRC.write_text("\n".join(out) + "\n", encoding="utf-8")
    if moved:
        ARCHIVE.parent.mkdir(exist_ok=True)
        with ARCHIVE.open("a", encoding="utf-8") as fh:
            fh.write(f"\n## Archived {today.isoformat()} (no/dead, older than 30 days)\n")
            fh.write("\n".join(moved) + "\n")
    print(f"wrote {SRC.name}: {len(keep)} sources; archived {len(moved)}")


if __name__ == "__main__":
    main()
