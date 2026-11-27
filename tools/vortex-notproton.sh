#!/bin/bash
# Launch Vortex in the lab NotProton mods prefix (fex runner). Usage: vortex-notproton.sh [extra args e.g. nxm://...]
R="$HOME/Library/Application Support/notproton/runners/crossover-27.0.0.41073-fex"
export WINEPREFIX="$HOME/Library/Application Support/notproton/mods/prefix-notproton-fex"
export WINESERVER="$R/CrossOver/bin/wineserver-x86" WINEMSYNC=1 WINEDEBUG=-all
exec "$R/CrossOver/lib/wine/x86_64-unix/wine" 'C:\Program Files\Vortex\Vortex.exe' --no-sandbox --disable-gpu --disable-gpu-compositing --in-process-gpu --use-angle=swiftshader --disable-software-rasterizer "$@"
