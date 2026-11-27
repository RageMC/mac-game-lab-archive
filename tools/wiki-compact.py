#!/usr/bin/env python3
"""Deterministic wiki page compaction: in '## Current' drop empty stub bullets ("Symptom: (src: x)") and
merge exact/near-duplicate bullets (normalized text), unioning their (src: ...) links. Removed text goes to
archive/wiki-compact-<date>/<slug>.removed.md (nothing is lost). Usage: wiki-compact.py [--dry] PAGE..."""
import re,sys,os,datetime
R=os.path.expanduser('~/claude-queue')
SRC=re.compile(r'\(src:[^)]*\)')
def norm(t): return re.sub(r'[\W_]+',' ',SRC.sub('',t).lower()).strip()
def run(path,dry):
    s=open(path).read()
    m=re.search(r'^## Current\n(.*?)(?=^## )',s,re.S|re.M)
    if not m: return None
    lines=m.group(1).split('\n'); out=[];removed=[];seen={}
    for l in lines:
        if not l.startswith('- '): out.append(l); continue
        body=norm(l[2:])
        if len(body)<20 and "[[" not in l: removed.append(l); continue
        srcs=SRC.findall(l)
        if body in seen:
            i=seen[body]; removed.append(l)
            for x in srcs:
                if x not in out[i]: out[i]=out[i].rstrip()+' '+x
            continue
        seen[body]=len(out); out.append(l)
    new=s[:m.start(1)]+'\n'.join(out)+s[m.end(1):]
    if not dry and removed:
        d=R+'/archive/wiki-compact-'+datetime.date.today().strftime('%Y%m%d'); os.makedirs(d,exist_ok=True)
        open(d+'/'+os.path.basename(path)[:-3]+'.removed.md','a').write('\n'.join(removed)+'\n')
        open(path,'w').write(new)
    return len(s),len(new),len(removed)
dry='--dry' in sys.argv
for p in [a for a in sys.argv[1:] if a!='--dry']: print(os.path.basename(p),run(p,dry))
