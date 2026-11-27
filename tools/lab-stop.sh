#!/bin/bash
# Keyboard-only emergency stop: pauses the lab/runner and kills every Wine/game process.
touch ~/claude-queue/PAUSE ~/claude-queue/lab/PAUSE; rm -f ~/claude-queue/lab/AWAY
pkill -f 'wineserver|wine64-preloader|wine-preloader|DD2.exe|steam.exe' ; echo "lab stopped (rm ~/claude-queue/PAUSE ~/claude-queue/lab/PAUSE to resume)"
