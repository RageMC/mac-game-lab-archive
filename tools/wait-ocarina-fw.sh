#!/bin/zsh
# Waits for NX2Apple's iPad build of Ocarina to write a new framework (after the frame generation port, 2026-11-18 13:55), up to 4 h
F="$HOME/Library/Application Support/NX2Apple/shell/frameworks/DmGame0400486024DEC000.framework/DmGame0400486024DEC000"
T0=$(date -j -f "%Y-%m-%d %H:%M" "2026-11-18 13:55" +%s)
for i in $(seq 1 240); do
  m=$(stat -f %m "$F" 2>/dev/null || echo 0)
  if [ "$m" -gt "$T0" ] && ! pgrep -f build_ipa_from_nsp >/dev/null; then echo "framework rebuilt $(date -r $m)"; strings "$F" | grep -c DM_FRAMEGEN; exit 0; fi
  sleep 60
done
echo "timed out; build still running or not started"; pgrep -fl build_ipa_from_nsp | cut -c1-150; exit 1
