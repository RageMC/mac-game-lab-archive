# Scout finds, 2026-11-03

Source: inbox/SCOUT.md [2]/[3] entries, checked with the GitHub API (repo metadata) on 2026-11-03.

- Wrappers/launchers (pushed 2026-11-01..03, all 0-2★): Sommelier, WindowsAppRunner, MacProton, MacPlay fork, Crossway, ExeRunner, Plaviox/MagicKettle, Gamify. Most are GUI wrappers around GPTK/CrossOver D3DMetal, DXMT or DXVK. None has a measured fix yet. Verdict: watch, not a source of fixes.
- notproton-fpslimit: Metal FPS limiter (hardware-paced) for NotProton. Only item with a concrete technique. Task queued.
- piwas-21/cs2-apple-silicon (9★): CS2 on Wine + DXMT + MSync, with a CLI for reproducible setup. Task queued.
- mesa-wine-gl: Mesa/Zink and KosmicKrisp for OpenGL in Wine. Experimental; relevant to KK feature gaps.
- ruomox/MetalFXNative: Metal 4 upscaling/frame-gen library, last push 2026-01-15 (stale).
- Neoplayer/allods-macos: patched Wine to get past the Astrum anti-cheat. Not pursued (anti-cheat bypass).

Open: do any of the wrapper repos ship patches to winemac.drv or DXMT that are not upstream? Check their diffs, not their READMEs.
