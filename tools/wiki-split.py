#!/usr/bin/env python3
"""Lossless split of an oversized wiki page: moves the second half of '## Current' bullets into <slug>-part-N.md
(same frontmatter, new title/alias). Usage: wiki-split.py PAGE.md NEWSLUG   (run inside knowledge/wiki)"""
import re, sys, shutil, datetime
page, new = sys.argv[1], sys.argv[2]
s = open(page).read()
shutil.copy(page, f"../../archive/wiki-compact-{datetime.date.today():%Y%m%d}/{page}.presplit.md")
m = re.search(r'^## Current\n(.*?)(?=^## )', s, re.S | re.M)
body = m.group(1)
bul = re.split(r'\n(?=- )', body.strip("\n"))
half = len(bul) // 2
keep, move = bul[:half], bul[half:]
fm = re.match(r'---\n(.*?)\n---\n', s, re.S).group(1)
slug = page[:-3]
fm2 = re.sub(r'title: (.*)', lambda x: f'title: {x.group(1)} (continued: {new})', fm, 1)
fm2 = re.sub(r'aliases: .*', f'aliases: ["{new}"]', fm2)
srcs = re.search(r'^## Sources\n(.*)', s, re.S | re.M).group(1)
open(new + ".md", "w").write(f"---\n{fm2}\n---\n# {slug} (continued)\nSee [[{slug}]].\n\n## Current\n" + "\n".join(move) + f"\n\n## Superseded\n\n## Sources\n{srcs}")
s = s[:m.start(1)] + "\n".join(keep) + f"\n- Continued in [[{new}]].\n\n" + s[m.end(1):]
open(page, "w").write(s)
print(page, len(keep), "kept", len(move), "moved")
