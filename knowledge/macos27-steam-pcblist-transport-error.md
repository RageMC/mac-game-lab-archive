# macOS 27: Windows Steam "Transport Error 0x3008/0x3016" (2026-10-31)
- Source: batuhanoymak/steam-wine-macos27 (README). Steam checks which process owns the local UI TCP connection; Wine nsiproxy reads net.inet.tcp.pcblist64 via sysctl.
- macOS 27 changes: (1) sysctlnametomib() returns ENOMEM when *sizep==0 (CX24 nsiproxy does this -> err:nsi:tcp_conns_enumerate_all); (2) pcblist/pcblist64 only return the calling process's sockets, but Wine runs nsiproxy in another process -> owner lookup fails.
- Fix there: dylib via DYLD_INSERT_LIBRARIES interposing sysctlnametomib, sysctl/sysctlbyname (builds table from proc_listpids/proc_pidfdinfo), proc_pidfdinfo (soi_pcb to 32 bit). PCBLIST_FIX_DEBUG=1 logs.
- Same README: CS2 works with D3DMetal 2.0 only (3.0 fails device creation on CX24 winemac); launch opts -fullscreen +fps_max 120; Option+Enter after Cmd+Tab.
- Older (macOS<27) 0x3008 reports are different cause (Steam update; CX25 fixed; CX26.06 on Tahoe 26.2 needs Win8.1 bottle).
- CX27 blog (2026-06-11): Apple-silicon only, 32-bit bottles removed, Rosetta largely gone in macOS 28.
- Answered: not reproduced on CX Preview + macOS 27.2 (see Result below).

## Result (2026-10-31, tested on this Mac, macOS 27.2 / Darwin 27.2.0)
- Runner: CrossOver Preview.app (aarch64 wine.app loader), fresh scratch prefix /tmp/pcb-pfx/pfx (wineboot), Steam files copied from Everything bottle (no steamapps), WINEDEBUG=err+nsi,err+winediag, no dylib.
- Outcome: NOT reproduced. 0 `err:nsi` lines, no 0x3008/0x3016 anywhere in Steam logs; steamwebhelper up, WebUITransport websocket connected from 127.0.0.1 after ~14 s (transport_client.txt).
- pcblist_fix.c read and built OK (`clang -dynamiclib -O2`, /tmp/pcblist_fix.dylib, 51 KB) but NOT needed -> not tested. Wine loader in CX Preview is unsigned ("code object is not signed at all"), so DYLD_INSERT_LIBRARIES would not be stripped here if it were needed.
- Likely why: the CX Preview build's nsiproxy differs from the CX24 engine in the repo's README (probably does not call sysctlnametomib with size 0 / resolves owner differently). Did not test CX 26.3 stable or NotProton separately (NotProton.app has no embedded wine; it uses the CX Preview runner).
- Caveat: Steam login screen not visually inspected (only logs).
