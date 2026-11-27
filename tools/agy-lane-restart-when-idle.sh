#!/bin/bash
# Wait until the agy lane has no running task (max 2 h), then lift PAUSE-AGY and restart the lane so new code loads.
cd ~/claude-queue || exit 1
t=0
while ls tasks-agy/running/*.md >/dev/null 2>&1 && [ $t -lt 7200 ]; do sleep 30; t=$((t+30)); done
[ -e PAUSE-AGY ] && mv PAUSE-AGY logs/PAUSE-AGY.lifted-$(date +%s)
launchctl kickstart -k gui/$(id -u)/local.claude-agylane
echo "$(date '+%F %T') restarted agy lane after wait ${t}s (oversee 1116)" >> logs/agy-lane.log
