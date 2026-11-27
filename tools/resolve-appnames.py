import json,os,sys,time,urllib.request
cache=os.path.expanduser("~/Library/Application Support/Steam/appcache/librarycache")
out=os.path.expanduser("~/claude-queue/knowledge/data/owned-appnames.json")
ids=sorted(int(x) for x in os.listdir(cache) if x.isdigit())
try: d=json.load(open(out))
except Exception: d={}
for i in ids:
    if str(i) in d: continue
    for t in range(3):
        try:
            r=json.load(urllib.request.urlopen(f"https://store.steampowered.com/api/appdetails?appids={i}&filters=basic",timeout=20))
            v=r[str(i)]; d[str(i)]=v["data"]["name"] if v.get("success") else None; break
        except Exception as e:
            time.sleep(30)
    time.sleep(1.5)
    json.dump(d,open(out,"w"))
print(len(d))
