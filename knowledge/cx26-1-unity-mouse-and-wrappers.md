# CrossOver 26.1 Unity mouse fix and Mac Steam wrappers (2026-10-31)
- CodeWeavers changelog: 26.1.0 (2026-04-09) fixes mouse input in many Unity games. Earlier CX26 forum advice was "use a controller" until a Preview shipped it. Source: https://www.codeweavers.com/crossover/changelog
- Older workarounds (pre-26.1, unverified now): switch bottle to WS11Wine10.0 engine, Cmd+Tab refocus, keep DXVK on for Unity.
- Third-party PEAK patch (kiku-jw/peak-crossover-mouse-fix, v2.1.2) targets CX 25.1.1/26.0 user32/win32u. Likely superseded by 26.1; open question.
- Wrappers to know: MetalSharp (TimDarcet), Highball (gauthierpiarrette; gates D3DMetal behind GPTK license), Kegworks/Sikarugir, Varco (VellBlue, Swift, per-game Game Mode). Open question: how each handles the GPTK license.
- Open: does CX 26.1 still need any pointer shim for PEAK? Test on this Mac.
- 2026-10-31 update: patch README has no 26.1+ payload; latest CX is 26.3.0 (2026-07-21). Hands-on test blocked: no CX 26.x release app and no PEAK on this Mac (only CrossOver Preview 20261015). Treat patch as superseded unless a stock 26.x test shows the EnableMouseInPointer error.
