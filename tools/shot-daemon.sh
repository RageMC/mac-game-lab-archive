#!/bin/bash
# Takes screenshots for the game lab. Runs from launchd as /bin/bash, which has Screen Recording;
# processes started by the claude CLI don't. Request: write the target .png path into lab/shot-req/<name>.req
R=~/claude-queue/lab/shot-req
L=~/claude-queue/lab/shot-daemon.log
C=~/claude-queue/lab/coexist
G=~/claude-queue/tools/coexist/labguard
J=~/claude-queue/tools/coexist/labguard.js
mkdir -p "$C"
gpid=""
while true; do
  # Coexistence guard (tools/coexist/labguard.swift): while lab/coexist/guard.on exists it keeps lab game windows on the
  # BetterDisplay "Lab Screen" and gives focus back to the user's app. It runs as osascript (JXA) from this bash: osascript has
  # Accessibility here, a self-built binary does not (TCC denied tools/coexist/labguard on 2026-11-01).
  if [ -e "$C/guard.on" ] && { [ -z "$gpid" ] || ! kill -0 "$gpid" 2>/dev/null; }; then
    /usr/bin/osascript -l JavaScript "$J" guard "$C/guard.on" "$C/guard-state.json" "$C/guard.log" 7200 >>"$L" 2>&1 &
    gpid=$!
  fi
  # Self-check request: <name>.check -> <name>.check.json (probe window: moved off the main display, focus restored)
  for f in "$R"/*.check; do
    [ -e "$f" ] || continue
    mv "$f" "$f.run"; /usr/bin/osascript -l JavaScript "$J" selfcheck "$f.json.tmp" "$C/guard.log" >/dev/null 2>&1
    # window-only capture of the probe (still alive ~2 s after the check) proves screencapture -l works
    W=$(/usr/bin/python3 -I -c 'import json,sys; print(json.load(open(sys.argv[1])).get("probe_window_id") or "")' "$f.json.tmp" 2>/dev/null)
    if [ -n "$W" ] && timeout 8 screencapture -x -o -l "$W" "$f.probe.png" 2>/dev/null && [ -s "$f.probe.png" ]; then cap=true; else cap=false; fi
    /usr/bin/python3 -I -c 'import json,sys; p=sys.argv[1]; d=json.load(open(p)); d["window_capture"]=sys.argv[2]=="true"
if not d["window_capture"] and d.get("ok"): d["ok"]=False; d.setdefault("problems",[]).append("screencapture -l of the probe window failed")
json.dump(d,open(p,"w"),indent=1)' "$f.json.tmp" "$cap" 2>>"$L"
    mv "$f.json.tmp" "${f}.json" 2>/dev/null; rm -f "$f.run"
  done
  # Window-only / Lab-Screen-only screenshots: <name>.wreq holds "<windowid> <png>" (windowid 0 = whole Lab Screen)
  for f in "$R"/*.wreq; do
    [ -e "$f" ] || continue
    read -r WID OUT < "$f"; rm -f "$f"
    if [ "$WID" != "0" ]; then timeout 12 screencapture -x -o -l "$WID" "$OUT" 2>>"$L"
    else
      D=$("$G" displays | /usr/bin/python3 -I -c 'import json,sys; print(next((s["index"] for s in json.load(sys.stdin) if s["name"]=="Lab Screen" and not s["main"]),""))')
      [ -n "$D" ] && timeout 12 screencapture -x -D "$D" "$OUT" 2>>"$L"
    fi
  done
  # AppleScript requests (UI clicks need Accessibility, which only this launchd bash can be given): <name>.applescript -> <name>.out
  for f in "$R"/*.applescript; do
    [ -e "$f" ] || continue
    # Hard limit: only System Events / Steam already have Automation consent; any other target app pops a
    # macOS "bash wants to control X" prompt that blocks the lab and lands on the user (Finder, 2026-10-31).
    bad=$(grep -oiE 'finder' "$f" | head -1)
    [ -n "$bad" ] || bad=$(grep -oiE '(app(lication)?|tell)( id)?[[:space:]]+"[^"]+"' "$f" | grep -viE '"(System Events|Steam|com\.valvesoftware\.steam|com\.apple\.systemevents)"$' | head -1)
    if [ -n "$bad" ]; then
      echo "refused: $bad (only System Events/Steam allowed; other apps trigger a macOS Automation prompt)" >"${f%.applescript}.out"
      echo "$(date '+%F %T') refused $bad" >> "$L"; rm -f "$f"; continue
    fi
    mv "$f" "$f.run"; osascript "$f.run" >"${f%.applescript}.out" 2>&1; rm -f "$f.run"
  done
  # Real mouse clicks (CGEvent via JXA): Steam's CEF dialogs ignore System Events "click at". <name>.click holds "x y" in points.
  for f in "$R"/*.click; do
    [ -e "$f" ] || continue
    read -r X Y MODE < "$f"; rm -f "$f"
    if [ "$MODE" = "game" ]; then
      # game window (Wine/Unity): bring the window's app in front first (labguard honours lab/coexist/focus-hold), then a
      # slow press with the pointer kept there; the fast Steam click was swallowed as an activation (Underworlds 2026-11-03)
      osascript -l JavaScript -e "ObjC.import('Cocoa');ObjC.import('CoreGraphics');var p=\$.CGPointMake($X,$Y);
        var o=\$.CGEventGetLocation(\$.CGEventCreate(null));
        var ws=ObjC.deepUnwrap(ObjC.castRefToObject(\$.CGWindowListCopyWindowInfo(\$.kCGWindowListOptionOnScreenOnly,0)))||[];
        var pid=0;ws.some(function(w){var b=w.kCGWindowBounds||{};if(w.kCGWindowLayer<=30&&$X>=b.X&&$X<b.X+b.Width&&$Y>=b.Y&&$Y<b.Y+b.Height){pid=w.kCGWindowOwnerPID;return true}return false});
        if(pid){\$.NSRunningApplication.runningApplicationWithProcessIdentifier(pid).activateWithOptions(2);delay(0.5);}
        \$.CGEventPost(\$.kCGHIDEventTap,\$.CGEventCreateMouseEvent(null,\$.kCGEventMouseMoved,p,0));delay(0.3);
        \$.CGEventPost(\$.kCGHIDEventTap,\$.CGEventCreateMouseEvent(null,\$.kCGEventLeftMouseDown,p,0));delay(0.15);
        \$.CGEventPost(\$.kCGHIDEventTap,\$.CGEventCreateMouseEvent(null,\$.kCGEventLeftMouseUp,p,0));delay(0.6);
        \$.CGWarpMouseCursorPosition(o);\$.CGAssociateMouseAndMouseCursorPosition(true);'ok game pid='+pid+' '+o.x+','+o.y" \
        >"${f%.click}.out" 2>&1
      continue
    fi
    # the pointer goes back where it was afterwards (a click on the Lab Screen must not strand it there)
    osascript -l JavaScript -e "ObjC.import('CoreGraphics');var p=\$.CGPointMake($X,$Y);
      var o=\$.CGEventGetLocation(\$.CGEventCreate(null));
      [\$.kCGEventMouseMoved,\$.kCGEventLeftMouseDown,\$.kCGEventLeftMouseUp].forEach(function(t){
      \$.CGEventPost(\$.kCGHIDEventTap,\$.CGEventCreateMouseEvent(null,t,p,\$.kCGMouseButtonLeft));delay(0.08);});
      \$.CGWarpMouseCursorPosition(o);\$.CGAssociateMouseAndMouseCursorPosition(true);'ok '+o.x+','+o.y" \
      >"${f%.click}.out" 2>&1
  done
  # Key presses via tools/post-key.sh (System Events frontmost, then HID tap): <name>.key holds "keycode X Y"; X,Y is a point inside the game window.
  for f in "$R"/*.key; do
    [ -e "$f" ] || continue
    read -r K X Y < "$f"; rm -f "$f"
    case "$K$X$Y" in *[!0-9-]*) continue;; esac
    bash "$(dirname "$0")/post-key.sh" "$K" "$X" "$Y" >"${f%.key}.out" 2>&1
  done
  # (No background/pid-targeted clicks: Steam's CEF drops CGEventPostToPid and SkyLight SLEventPostToPid clicks, 2026-11-01.)
  for f in "$R"/*.req; do
    [ -e "$f" ] || continue
    out=$(cat "$f"); rm -f "$f"
    # screencapture can hang (display asleep/locked); a hang used to stall every later request
    screencapture -x "$out" 2>"$out.err" &
    pid=$!
    for _ in 1 2 3 4 5 6 7 8 9 10 11 12; do kill -0 $pid 2>/dev/null || break; sleep 1; done
    if kill -0 $pid 2>/dev/null; then kill -9 $pid; echo "$(date '+%F %T') timeout $out" >> "$L"
    elif wait $pid; then rm -f "$out.err"
    else echo "$(date '+%F %T') fail $out: $(cat "$out.err" 2>/dev/null)" >> "$L"; fi
  done
  sleep 1
done
