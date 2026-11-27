# DD2 env knobs (Mullion, 2026-11-09)
- MULLION_ATOMIC64_UMAX: lock|check(default)|hibit; hibit = no lock table, exact only without bit 31 in stored high halves. Source: mullion-main src/airconv/dxil_converter.cpp:2394.
- MULLION_ATOMIC64_LOCKS: lock-table size. Source: src/d3d12/d3d12_device.cpp:396.
- MULLION_D3D12_METAL4=0 read at src/d3d12/d3d12_device.hpp:811; METAL4=1 gave no gain on DD2 (SWEEP-20261109-0251).
