#!/bin/bash
# Runs in the same context as the runner (launchd) to trigger and check macOS permission prompts.
o=~/claude-queue/lab/perm-check.txt; : > $o
/usr/sbin/screencapture -x /tmp/perm-shot.png && echo "screen-recording: shot $(stat -f%z /tmp/perm-shot.png) bytes" >> $o || echo "screen-recording: FAILED" >> $o
/usr/bin/osascript -e 'tell application "System Events" to get name of every process whose name is "Steam"' >> $o 2>&1 && echo "automation-system-events: ok" >> $o
/usr/bin/osascript -e 'tell application id "com.valvesoftware.steam" to get name' >> $o 2>&1 && echo "automation-steam: ok" >> $o
f="/Applications/CrossOver Preview.app/Contents/SharedSupport/CrossOver/lib/.permcheck"; (touch "$f" && rm -f "$f" && echo "app-management: ok" >> $o) || echo "app-management: FAILED" >> $o
/usr/bin/osascript -e 'display notification "Permission check" with title "Claude runner"' && echo "notifications: sent" >> $o
echo done >> $o
