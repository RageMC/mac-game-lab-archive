#!/bin/bash
# Launch Vortex in the user's CrossOver Preview "Everything" bottle with the flags that make the UI render. Usage: vortex-everything.sh [extra args]
exec "/Applications/CrossOver Preview.app/Contents/SharedSupport/CrossOver/bin/wine" --bottle Everything 'C:\Program Files\Vortex\Vortex.exe' --no-sandbox --disable-gpu --disable-gpu-compositing --in-process-gpu --use-angle=swiftshader --disable-software-rasterizer "$@"
