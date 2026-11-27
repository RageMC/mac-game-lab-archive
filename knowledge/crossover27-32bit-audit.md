# CrossOver 27 32-bit audit (2026-11-04)
- CX27 released 2026-06-11: Apple silicon only, macOS Sonoma+, 32-bit bottles unsupported (create new 64-bit bottle; most 32-bit apps run fine in 64-bit bottle via WoW64). CX26 stays for Intel/older macOS. Official post returned HTTP 403 to WebFetch; confirmed via search snippets + macmagazine (which only mentions Intel/Sonoma, not 32-bit).
- Our CrossOver bottles (Everything, Heroic, NativeArm, WinOpen, cso-test, d9mt-scratch, ms-base, mullion-scratch): all WineArch win64 (templates win10_64/win11_64), system.reg #arch=win64 -> none are 32-bit bottles.
- Steam lab games PE scan: only Terraria.exe/TerrariaServer.exe have x86 header (.NET, runs in 64-bit bottle); Steamworks Shared VC_redist.x86 (installer only). Others x64/none.
- Action: none required. Sources: codeweavers.com/blog/mjohnson/2026/06/11/whats-in-and-whats-out-for-crossover-27, windowsnews.ai CX27 article, macmagazine.com.br/post/2026/06/11/...
