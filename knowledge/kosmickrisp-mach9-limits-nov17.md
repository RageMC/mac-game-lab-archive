# KosmicKrisp limits found via athei/mach9 (2026-11-17)
- Metal allows only 32 timestamp MTLCounterHeaps per process (any size, max 4096 entries each); KK created one per query pool, so UE5 on vkd3d-proton hit E_OUTOFMEMORY. Fixed in athei/mesa by sharing heaps (src: https://github.com/athei/mach9/issues/106).
- vkd3d-proton crash with D3D12_HEAP_FLAG_SHARED on KK (src: .../issues/105).
- UE5 Nanite stalls GPU within ~40 frames on KK (v0.4.0); `-dpcvars=r.Nanite=0` runs (70 ms/frame); same exe fine on D3DMetal. Suspect: KK emulates 64-bit image atomics with a spin lock once any pipeline needs non-umax/umin ones (src: .../issues/170, /153; mechanism unproven).
- Hint: for UE5 DX12 games on a KK lane, try Nanite off or D3DMetal.
- Detroit Become Human (MoltenVK-Detroit): after reboot no window while MSL cache keeps growing 96k→134k files; unresolved (src: DiAvisoo/MoltenVK-Detroit issues/1).
