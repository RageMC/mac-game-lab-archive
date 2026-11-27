# JWE3 + D3DMetal 4 heap regression (2026-11-17)
CodeWeavers forum report: D3DMetal 4 (GPTK 4 beta) returns E_NOTIMPL from ID3D12Device::OpenExistingHeapFromAddress; Jurassic World Evolution 3 hangs in its error path. Reporter's workaround: macOS 27.2 beta + CrossOver 26.3. Same API already noted in layer-bugs-oct2026e.md. Idea: a D3D12 shim/hook returning a fallback for OpenExistingHeapFromAddress (copy to committed heap). Unverified on this Mac; we do not own JWE3 as far as known.
Src: https://www.codeweavers.com/compatibility/crossover/forum/jurassic-world-evolution-3?msg=354781
Other searches today (GPTK4 coverage, CX26/27 notes) all already in SOURCES.
