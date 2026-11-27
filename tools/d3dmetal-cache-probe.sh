#!/bin/bash
# Launch Megabonk (owned, DX11, Unity) twice through CrossOver Preview's wine with D3DMetal.
# Between runs: list new/changed files in bottle, ~/Library/Caches, $TMPDIR; time to CPU settle.
# Does not touch in-game graphics settings.
set -u
W="/Applications/CrossOver Preview.app/Contents/SharedSupport/CrossOver/bin/wine"
BOTTLE="$HOME/Library/Application Support/CrossOver/Bottles/Everything"
EXE='C:\Program Files (x86)\Steam\steamapps\common\Megabonk\Megabonk.exe'
OUT="$HOME/claude-queue/probes/d3dmetal-cache-$(date +%Y%m%d-%H%M)"
mkdir -p "$OUT"
export CX_BOTTLE=Everything WINEPREFIX="$BOTTLE" CX_GRAPHICS_BACKEND=d3dmetal WINEMSYNC=1

if pgrep -f '^[^ ]*wineserver( |$)' >/dev/null; then echo "wineserver running; abort" >&2; exit 1; fi

snap() { # $1 = output file
  { find "$BOTTLE" "$HOME/Library/Caches" "$TMPDIR" -type f -exec stat -f '%m %z %N' {} + 2>/dev/null; } | sort -k3 > "$1"
}

settle() { # sample summed CPU of wine/Megabonk; print seconds until 15 quiet samples in a row after 30s
  local start now quiet=0 i cpu
  start=$(date +%s)
  for i in $(seq 1 300); do
    sleep 2
    now=$(date +%s)
    cpu=$(ps -A -o %cpu=,command= | grep -i -E 'megabonk|wine' | grep -v grep | awk '{s+=$1} END{print s+0}')
    echo "$((now-start)) $cpu" >> "$OUT/cpu$1.txt"
    if [ $((now-start)) -ge 30 ]; then
      if awk -v c="$cpu" 'BEGIN{exit !(c<10)}'; then quiet=$((quiet+1)); else quiet=0; fi
      if [ $quiet -ge 15 ]; then echo $((now-start)); return; fi
    fi
  done
  echo "timeout"
}

run() { # $1 = run number
  local n=$1
  "$W" "$EXE" > "$OUT/run$n.log" 2>&1 &
  local pid=$!
  local t
  t=$(settle "$n")
  echo "run$n settle_seconds=$t" | tee -a "$OUT/times.txt"
  sleep 10
  kill "$pid" 2>/dev/null
  "$W" wineboot -k >/dev/null 2>&1
  pkill -f 'Megabonk.exe' 2>/dev/null
  sleep 20
}

snap "$OUT/pre0.txt"
run 1
snap "$OUT/post1.txt"
run 2
snap "$OUT/post2.txt"

comm -13 <(awk '{print $3}' "$OUT/pre0.txt" | sort) <(awk '{print $3}' "$OUT/post1.txt" | sort) > "$OUT/new_after_run1.txt"
comm -13 <(awk '{print $3}' "$OUT/post1.txt" | sort) <(awk '{print $3}' "$OUT/post2.txt" | sort) > "$OUT/new_after_run2.txt"
diff "$OUT/post1.txt" "$OUT/post2.txt" > "$OUT/changed_run2.diff" 2>/dev/null
echo "done: $OUT"
wc -l "$OUT"/new_after_run*.txt "$OUT/changed_run2.diff" "$OUT/times.txt"
