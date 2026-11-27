#!/bin/bash
# Live view of the free-model swarm: worker job, answers arriving per model, scout finds, research. Ctrl-C to quit.
Q=~/claude-queue
while true; do
  clear
  A=$(python3 -c "import json;print(json.load(open('$Q/lab/state.json')).get('active') or '')")
  N=$(python3 -c "import json;s=json.load(open('$Q/lab/state.json'));print(s['games'].get('$A',{}).get('name',''))")
  echo "=== SWARM on $N ($A)   $(date +%H:%M:%S)"
  python3 -c "import json,time;h=json.load(open('$Q/lab/.local-worker.json'));print('worker job:',h['job'],'(%ds ago)'%(time.time()-h['t']))"
  echo; echo "--- busy now:"
  echo "  all-model panels (fanout ask): $(pgrep -f 'fanout.py ask' | wc -l | tr -d ' ')   log splitters (fanout map): $(pgrep -f 'fanout.py map' | wc -l | tr -d ' ')   local web agent: $(pgrep -f agentiloop | wc -l | tr -d ' ')"
  echo; echo "--- speed hunt (zero Claude): agents $(ps -axo command= | grep -c '[a]gentiloop') (local: $(ps -axo command= | grep '[a]gentiloop' | grep -vc 'la-cloud\|8765') ), llama.cpp CPU server: $(curl -s -m 2 localhost:8791/health | grep -o ok || echo down), local GPU model: $(curl -s -m 2 localhost:11434/api/ps | python3 -c "import sys,json;print(','.join(m['name'] for m in json.load(sys.stdin).get('models',[])) or 'none')" 2>/dev/null)"
  echo "  verified/rejected (latest): $(tail -1 $Q/lab/swarm-self/verify.log 2>/dev/null)   total verified lines: $(grep -c '^- ' $Q/inbox/SPEEDUP-VERIFIED.md 2>/dev/null)   raw findings: $(grep -c '^- ' $Q/inbox/SPEEDUP-FINDINGS.md 2>/dev/null)"
  echo "  latest METRICS row: $(grep '^| 20' $Q/lab/METRICS.md 2>/dev/null | head -n 20 | tail -1 | cut -c1-110)"
  echo "  top models: $(sed -n 5,7p $Q/lab/MODEL-SCORE.md 2>/dev/null | tr '\n' ' ' | cut -c1-150)"
  D=$Q/lab/$A/swarm
  echo; echo "--- latest model answers (newest first):"
  ls -t $D/logs/*.json $D/ideas/*.json 2>/dev/null | head -12 | while read f; do
    python3 - "$f" <<'EOF'
import json,sys,os,time
f=sys.argv[1]
try: d=json.load(open(f))
except Exception: sys.exit()
age=int(time.time()-os.path.getmtime(f))
st="ok" if d.get("ok") else ("lost race" if "racer" in str(d.get("error","")) else "fail")
print(f"  {age:>5}s ago  {d.get('model','?')[:45]:45} {st:9} {d.get('secs',0):>5.0f}s  {os.path.basename(os.path.dirname(f))}")
EOF
  done
  echo; echo "--- web research files:"; ls -t $D/research-*.md 2>/dev/null | head -3 | sed 's/^/  /'
  echo; echo "--- scout finds for this game:"; tail -3 $Q/lab/$A/SCOUT.md 2>/dev/null | cut -c1-160 | sed 's/^/  /'
  echo; echo "--- self-improvement ideas found (inbox/SWARM-SELF.md):"; grep -c '^- ' $Q/inbox/SWARM-SELF.md 2>/dev/null | sed 's/^/  /' || echo "  none yet"
  echo; echo "--- SWARM.md:"; ls -la $Q/lab/$A/SWARM.md 2>/dev/null | awk '{print "  "$6" "$7" "$8"  "$5" bytes"}' || echo "  not written yet"
  sleep 5
done
