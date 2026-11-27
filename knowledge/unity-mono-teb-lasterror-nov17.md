# Unity Mono last-error on macOS Wine (2026-11-17)
- Problem: on macOS %gs is the host pthread TSD, not the TEB; Wine's init_syscall_frame mirrors only Self(0x30), TLS ptr(0x58), Peb(0x60). Unity's Mono reads `mov r32,%gs:0x68` (TEB.LastErrorValue) in mono_marshal_set_last_error (134 sites in mono-2.0-bdwgc.dll), JIT P/Invoke wrappers, and 12 stores. Result: Marshal.GetLastWin32Error() garbage -> .NET file APIs throw; Cities: Skylines II dies at startup (IOException in LongDirectory.EnumerateFileSystemIterator), File.Exists wrongly true. CX 26.3 official and Cyder011 fail the same. (src: https://github.com/dspp779/cyder-wine-engine/pull/17, CyderBits#10)
- Likely affects other Unity Mono (not IL2CPP) games that touch file APIs; candidate for NotProton/CX Preview wine patch.
- Wine 11.17 x86_64 regressions for Assetto Corsa+CSP: d3dx11 stubs, dbghelp PDB public symbols. (src: https://github.com/metalsharp/MetalSharp-Wine/pull/40)

## 2026-11-17 check
- NotProton runners (fex, mullion, mullion-ac4b287) and CrossOver Preview ntdll.so: no CYDER_MONO_GS marker, so the PR #17 mirror is absent. Patch merged upstream 2026-11-16 (9d7927f). No owned Unity Mono game installed (Cities II 949230 absent), so not ported. Overlay entry mono-teb-lasterror-gs68 = watch. (src: https://github.com/dspp779/cyder-wine-engine/pull/17)
