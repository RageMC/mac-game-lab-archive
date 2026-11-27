#!/bin/bash
# One-shot measurements for the self-review: run this first instead of re-reading logs by hand.
# Usage: tools/self-metrics.sh [since-date YYYYMMDD]   (default: 20261028)
Q="$HOME/claude-queue"
SINCE="${1:-20261028}"
cd "$Q" || exit 1

echo "== runs (runner.log, since $SINCE by day)"
grep -E '^[0-9]{4}-[0-9]{2}-[0-9]{2} .* run ' runner.log | cut -c1-10 | sort | uniq -c
echo "== run models (all time)"
grep -oE ' run .* with [a-z]+/[a-z]+' runner.log | awk '{print $NF}' | sort | uniq -c | sort -rn | head -8
echo "== self-reviews / verify runs"
echo "self-review: $(grep -c 'self-review' runner.log)  verify: $(grep -c ' run verify-' runner.log)"
echo "== failures"
echo "usage check failed: $(grep -c 'usage check failed' runner.log)  (429: $(grep -c '429' runner.log))"
grep -iE 'traceback|crash|never started|blocked on the user|removed' runner.log | tail -6 | cut -c1-200
echo "== done/ since $SINCE: $(ls done | awk -v s="$SINCE" -F- '$1>=s' | wc -l) files"
echo "== tasks queued: $(ls tasks 2>/dev/null | wc -l)  inbox: $(ls inbox 2>/dev/null | wc -l)"
echo "== sources (SOURCES.md lines with URL): $(grep -c 'https\?://' SOURCES.md)"
echo "== knowledge files: $(ls knowledge | wc -l)"
echo "== lab game statuses"
python3 -c "
import json,collections
d=json.load(open('lab/state.json'))['games']
print(dict(collections.Counter(v.get('status','?') for v in d.values())))
" 2>/dev/null
echo "== tests: $(grep -c '' tests/tests.list) lines in tests.list"
