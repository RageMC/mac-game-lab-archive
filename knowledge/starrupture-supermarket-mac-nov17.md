# StarRupture and Supermarket Together on Mac (2026-11-17)

## StarRupture (UE5, Windows-only)
- **Current:** No Mac version. Reports point to CrossOver Preview 26 with D3DMetal as the translation path, but no working fix is documented.
- **Known failures (CX forum, M4 Mac mini, CrossOver Preview 26.0.0.39624, macOS Tahoe):** VSCP not detected; UE5 DX12 crash with D3D12RHI assert; DX11 renders at 9-12 fps. (src: https://www.codeweavers.com/compatibility/crossover/forum/starrupture?msg=342791)
- **Second thread:** https://www.codeweavers.com/compatibility/crossover/forum/starrupture?msg=343583 (not read; CodeWeavers blocks automated fetch with a Cloudflare challenge).
- **Vendor claim (unsourced, cloud seller):** CX 3-star "Limited Functionality" from 5 user tests; graphics features Wine struggles with. (src: https://clouddeck.app/blog/starrupture-mac/) Treat as unverified.
- **Open question:** Does the DX12 path work with D3DMetal 3 vs CX Preview's newer D3DMetal, and does DX11 improve with DXMT? Needs a lab run if we own the game.

## Supermarket Together (Unity-style, low requirements)
- **Single report:** CrossOver 26.0, D3D_METAL, M4 Max 48 GB, ULTRA 2560x1440, median 220 fps, rated "VERY GOOD". Page says not reliable (1 report). (src: https://macgamingdb.app/games/supermarket-together)
- **Steam discussion (Aug 2024):** a user reports running it on M1 with CrossOver; steps not in the fetched text. (src: https://steamcommunity.com/app/2709570/discussions/0/6929437446235892101)
- **WineHQ wine-bugs thread (Sept 2025 wine-gitlab mail):** not yet read (fetch returned 404 for one message URL).

## Sources
- https://www.codeweavers.com/compatibility/crossover/forum/starrupture?msg=342791
- https://www.codeweavers.com/compatibility/crossover/forum/starrupture?msg=343583
- https://clouddeck.app/blog/starrupture-mac/
- https://macgamingdb.app/games/supermarket-together
- https://steamcommunity.com/app/2709570/discussions/0/6929437446235892101
- https://list.winehq.org/mailman3/hyperkitty/list/wine-bugs@winehq.org/thread/U73C5VF4SPX76CXNSN7OHY6D4YDRXNKU

## 2026-11-17 ownership check (lab task)
- No local evidence the user owns StarRupture (Steam app 1631270): no appmanifest, no librarycache entry, no sharedconfig/localconfig entry, no license-cache match, no ~/Games folder. Not added to lab; no CrossOver/D3DMetal test run.
- To proceed: user confirms ownership (or Steam library shows it), then queue the test.
