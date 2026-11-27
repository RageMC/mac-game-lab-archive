#!/bin/bash
# Session environment for games (CrossOver Preview and NotProton both inherit it). Run at login by local.game-env.
launchctl setenv DEVELOPER_DIR /Applications/Xcode.app/Contents/Developer    # FSR4 compiles shaders with Xcode's metal
launchctl setenv D3DMETAL_FRAMEWORK_PATH "$HOME/fsr4-mac/dist/crossover/D3DMetal.framework/Versions/A/D3DMetal"
launchctl setenv D3DM_ENABLE_METALFX 1        # DLSS in D3DMetal games goes through MetalFX, which FSR4 replaces
launchctl setenv FSR4_ROOT "$HOME/fsr4-mac"
launchctl setenv FSR4_HOOK_LOG "$HOME/fsr4-mac/dist/crossover/hook.log"
launchctl setenv FSR4_REPLACE 1
launchctl setenv FSR4_VERSION 4.1.2
launchctl setenv FSR4_PROFILE int8-lite
launchctl setenv FSR4_PANEL 1
