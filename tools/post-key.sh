#!/bin/bash
# post-key.sh KEYCODE X Y [pid-only] — press a key in the app owning the window at screen point X,Y (CG points).
# Why not just activateWithOptions + CGEventPostToPid (the old gkey): on current macOS activateWithOptions is ignored for
# a background app, so winemac's window never became key and Wine dropped the key (DD2 2026-11-06). System Events'
# "frontmost" really brings it forward; the key then goes through the HID tap (like the working clicks) with a proper
# event source (last pass: a *.exe window at any layer = Wine shielding level on captured displays, KCD2 2026-11-12; target = topmost normal layer-0 window at the point; Dock/overlay windows can sit above), but only once the target is verified frontmost (never types into another app); else CGEventPostToPid.
set -u
K=${1:-}; X=${2:-}; Y=${3:-}; MODE=${4:-}
case "$K$X$Y" in ''|*[!0-9-]*) echo "bad args"; exit 2;; esac
PID=$(osascript -l JavaScript -e "ObjC.import('Cocoa');ObjC.import('CoreGraphics');
  var ws=ObjC.deepUnwrap(ObjC.castRefToObject(\$.CGWindowListCopyWindowInfo(\$.kCGWindowListOptionOnScreenOnly,0)))||[];
  var pid=0;ws.some(function(w){var b=w.kCGWindowBounds||{};var L=w.kCGWindowLayer;if(((L>=0&&L<=30&&w.kCGWindowOwnerName!='Dock')||(L>30&&/\\.exe\$/i.test(w.kCGWindowOwnerName||'')))&&$X>=b.X&&$X<b.X+b.Width&&$Y>=b.Y&&$Y<b.Y+b.Height){pid=w.kCGWindowOwnerPID;return true}return false});pid")
[ -n "$PID" ] && [ "$PID" != 0 ] || { echo "key $K no window at $X,$Y"; exit 1; }
FRONT=0
for _ in 1 2 3; do
  osascript -e "tell application \"System Events\" to set frontmost of (first process whose unix id is $PID) to true" >/dev/null 2>&1
  sleep 0.6
  FRONT=$(osascript -l JavaScript -e "ObjC.import('Cocoa');\$.NSWorkspace.sharedWorkspace.frontmostApplication.processIdentifier")
  [ "$FRONT" = "$PID" ] && break
done
if [ "$FRONT" = "$PID" ] && [ "$MODE" != pid-only ]; then
  VIA=hid
  # kCGSessionEventTap, not kCGHIDEventTap: on macOS 27 (2026-11-10 test) HID-tap keys never reached the frontmost window
  osascript -l JavaScript -e "ObjC.import('CoreGraphics');
    var s=\$.CGEventSourceCreate(\$.kCGEventSourceStateHIDSystemState);
    \$.CGEventPost(\$.kCGSessionEventTap,\$.CGEventCreateKeyboardEvent(s,$K,true));delay(0.12);
    \$.CGEventPost(\$.kCGSessionEventTap,\$.CGEventCreateKeyboardEvent(s,$K,false));delay(0.3);" >/dev/null
else
  VIA=pid
  osascript -l JavaScript -e "ObjC.import('CoreGraphics');
    \$.CGEventPostToPid($PID,\$.CGEventCreateKeyboardEvent(null,$K,true));delay(0.12);
    \$.CGEventPostToPid($PID,\$.CGEventCreateKeyboardEvent(null,$K,false));delay(0.3);" >/dev/null
fi
echo "key $K pid=$PID front=$FRONT via=$VIA"
