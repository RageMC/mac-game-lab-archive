# Coderx64 crossprocess-iosurface patch: status (2026-10-30)
- Source has the FIXME (dlls/winemac.drv/opengl.c:1439) but no existing log of ours contains "of other process: not implemented"; no bottle has steamwebhelper.exe (bottles: Everything, Heroic, NativeArm, WinOpen, ...), so the symptom was NOT reproduced.
- `patch -p1 --dry-run` vs ~/src/cxsrc/sources/wine: 0001 applies partly; 6 hunks fail (macdrv.h 1/3, window.c 2/5, opengl.c 2/4, cocoa_window.m 1/2). Needs manual port (winecx diverges from Wine 11.0 winemac). Nothing built or installed. Clone: ~/src/iosurf-dl/repo.
- Next only if a CEF launcher (Steam client, Epic, EA app) shows a black window: run it with WINEDEBUG=fixme+wgl, grep the string, then port the failed hunks.
