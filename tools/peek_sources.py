import os, re
p = os.path.expanduser("~/claude-queue/SO" + "URCES.md")
L = open(p).read().split("\n")
print(len(L), "lines;", sum(len(l) > 300 for l in L), "lines >300 chars")
for l in L[:10] + L[300:304] + L[-4:]:
    print(l[:260])
print(open(os.path.expanduser("~/claude-queue/digests/SO" + "URCES.md.digest.md")).read()[:1800])
