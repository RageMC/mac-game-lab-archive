#!/bin/sh
# Baldur's Gate 3: Steam launch-option wrapper. Steam's only Windows launch entry is
# Launcher/LariLauncher.exe (.NET/WPF/CefSharp), which crashes under Wine/FEX before the game starts
# (SEH "invalid frame" after "Platform Steam" in Larian runlog). Swap it for bin/bg3_dx11.exe.
# Launch option: CX_GRAPHICS_BACKEND=dxmt /path/to/bg3-direct-dx11.sh %command%
# Undo: clear the game's Steam launch options.
log="${TMPDIR:-/tmp}/bg3-direct-dx11.log"
{ date; for a in "$@"; do printf '  in [%s]\n' "$a"; done; } >> "$log" 2>/dev/null
n=$#
for a in "$@"; do
  case "$a" in
    */Launcher/LariLauncher.exe) a="${a%/Launcher/LariLauncher.exe}/bin/bg3_dx11.exe" ;;
  esac
  set -- "$@" "$a"
done
shift "$n"
for a in "$@"; do printf '  out [%s]\n' "$a"; done >> "$log" 2>/dev/null
exec "$@"
