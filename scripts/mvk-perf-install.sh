#!/bin/bash
# Installs the patched MoltenVK (nivogli enshrouded-v19 + local fixes) into every CrossOver copy:
# the CrossOver apps in /Applications and ~/Applications, and every NotProton runner.
#   mvk-perf-install.sh             install where needed (safe to run any time)
#   mvk-perf-install.sh --restore   put every original back
#   mvk-perf-install.sh --quiet     no output unless something changed (used by the login agent)
# A target is skipped while Wine is running, and retried on the next run.
set -uo pipefail

HOME_DIR="$HOME/Library/Application Support/mvk-perf"
SRC="$HOME_DIR/libMoltenVK.dylib"
BACKUPS="$HOME_DIR/backup"
LOG="$HOME_DIR/install.log"
MODE="${1:-}"

mkdir -p "$BACKUPS"
say() { [[ "$MODE" == "--quiet" ]] || echo "$*"; echo "$(date '+%F %T') $*" >> "$LOG"; }

[[ -f "$SRC" ]] || { say "error: $SRC missing"; exit 1; }
if pgrep -qf "[w]ineserver"; then say "Wine is running; skipped (will retry)"; exit 0; fi

targets=()
shopt -s nullglob
for app in /Applications/CrossOver*.app "$HOME/Applications"/CrossOver*.app; do
  targets+=("$app"/Contents/SharedSupport/CrossOver/lib/{x86_64,aarch64}/libMoltenVK.dylib "$app"/Contents/SharedSupport/CrossOver/lib64/libMoltenVK.dylib)
done
targets+=("$HOME/Library/Application Support/notproton/runners"/*/CrossOver/lib/{x86_64,aarch64}/libMoltenVK.dylib)

ours_for_arch() {   # prints the path of our dylib thinned to $1
  local arch="$1" out="$HOME_DIR/libMoltenVK.$1.dylib"
  if [[ ! -f "$out" || "$out" -ot "$SRC" ]]; then
    lipo "$SRC" -thin "$arch" -output "$out.tmp" && codesign --force --sign - "$out.tmp" >/dev/null 2>&1; mv -f "$out.tmp" "$out"
  fi
  echo "$out"
}

for t in "${targets[@]}"; do
  [[ -f "$t" ]] || continue
  key=$(printf '%s' "$t" | shasum | cut -c1-12)
  b="$BACKUPS/$key.dylib"
  if [[ "$MODE" == "--restore" ]]; then
    [[ -f "$b" ]] && { cp -p "$b" "$t" && say "restored $t"; }
    continue
  fi
  arch=$(lipo -archs "$t" 2>/dev/null)
  [[ "$arch" == "x86_64" || "$arch" == "arm64" ]] || { say "skipped (arch '$arch') $t"; continue; }
  ours=$(ours_for_arch "$arch")
  cmp -s "$ours" "$t" && continue                       # already ours
  if ! grep -q "mvk-perf" "$t"; then                     # a new original (first install or a CrossOver update)
    cp -p "$t" "$b" && printf '%s\n' "$t" > "$b.path"
  fi
  if cp "$ours" "$t.mvkperf.new" && mv -f "$t.mvkperf.new" "$t"; then
    say "installed ($arch) $t"
  else
    rm -f "$t.mvkperf.new"; say "FAILED $t (for an app in /Applications, allow App Management for the caller)"
  fi
done

# ---- FSR4 for DXMT (FEX and Rosetta): winemetal.so loads libfsr4hook.dylib placed next to it ----
FSR4="$HOME/fsr4-mac"
if [[ -d "$FSR4/dist/crossover" ]]; then
  dxmt=()
  for app in /Applications/CrossOver*.app "$HOME/Applications"/CrossOver*.app; do
    dxmt+=("$app"/Contents/SharedSupport/CrossOver/lib/dxmt/{x86_64,aarch64}-unix/winemetal.so)
  done
  dxmt+=("$HOME/Library/Application Support/notproton/runners"/*/CrossOver/lib/dxmt/{x86_64,aarch64}-unix/winemetal.so)
  for t in "${dxmt[@]}"; do
    [[ -f "$t" ]] || continue
    case "$t" in *-mullion/*) continue ;; esac  # Mullion runner: its winemetal.so is not DXMT's
    key=$(printf '%s' "$t" | shasum | cut -c1-12); b="$BACKUPS/$key.so"
    if [[ "$MODE" == "--restore" ]]; then
      [[ -f "$b" ]] && { cp -p "$b" "$t"; rm -f "$(dirname "$t")/libfsr4hook.dylib"; say "restored $t"; }
      continue
    fi
    case "$t" in *aarch64-unix*) hook="$FSR4/dist/crossover/arm64/libfsr4hook.dylib" ;; *) hook="$FSR4/dist/crossover/libfsr4hook.dylib" ;; esac
    [[ -f "$hook" ]] || continue
    dest="$(dirname "$t")/libfsr4hook.dylib"
    cmp -s "$hook" "$dest" || { cp "$hook" "$dest" && say "FSR4 hook updated $dest"; }
    grep -q "@loader_path/libfsr4hook.dylib" "$t" && continue
    cp -p "$t" "$b"
    if cp "$t" "$t.fsr4.new" && python3 -I -c 'import importlib.util,sys,pathlib
s=importlib.util.spec_from_file_location("c",sys.argv[1]);c=importlib.util.module_from_spec(s);s.loader.exec_module(c)
c.patch_macho(pathlib.Path(sys.argv[2]))' "$FSR4/tools/crossover/crossover_fsr4.py" "$t.fsr4.new" >/dev/null \
       && codesign -f -s - "$t.fsr4.new" >/dev/null 2>&1 && mv -f "$t.fsr4.new" "$t"; then
      say "FSR4 hooked into DXMT $t"
    else
      rm -f "$t.fsr4.new"; say "FAILED FSR4 DXMT patch $t"
    fi
  done
fi

# ---- FSR4 for D3DMetal: rebuild the patched D3DMetal copy when CrossOver ships a new one ----
if [[ -d "$FSR4/dist/crossover" && "$MODE" != "--restore" ]]; then
  for app in "/Applications/CrossOver Preview.app" "/Applications/CrossOver.app"; do
    src="$app/Contents/SharedSupport/CrossOver/lib/apple_gptk/external/D3DMetal.framework/Versions/A/D3DMetal"
    [[ -f "$src" ]] || continue
    sum=$(shasum "$src" | cut -c1-40); stamp="$FSR4/dist/crossover/.d3dmetal-source"
    [[ "$(cat "$stamp" 2>/dev/null)" == "$sum" ]] && break
    if (cd "$FSR4" && DEVELOPER_DIR=/Applications/Xcode.app/Contents/Developer python3 tools/crossover/crossover_fsr4.py install --panel --no-bottle --crossover "$app" >> "$LOG" 2>&1); then
      echo "$sum" > "$stamp"; say "FSR4 D3DMetal copy rebuilt from $app"
    else
      say "FAILED FSR4 D3DMetal rebuild from $app (see $LOG)"
    fi
    break
  done
fi
