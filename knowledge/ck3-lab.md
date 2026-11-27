# Crusader Kings III (1158310) lab 2026-10-30
- First launch shows Steam's Paradox EULA (Accept/Cancel) in the Steam client; the NotProton helper (iscriptevaluator) exits 0 and the game never starts until it is accepted. Result JSON shows failure_class "no-launch", wine_started=false — a headless run can't tell this from a real launch failure, check the screenshot.
- Needs the user to click Accept once. Marker: lab/1158310/NEEDS-USER.
- Not yet tested: perf/render (Clausewitz, D3D11).
