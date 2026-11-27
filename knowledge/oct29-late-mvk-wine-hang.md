# Late Oct 29 finds: MVK temp-buffer leak, foreign-thread fault hang, Steam redist
- MoltenVK: each command pool keeps every temp buffer peak; >256KB = whole MTLBuffer. With vkd3d (one pool per D3D12 allocator) RDR2 grew to 8.5GB in 4 min. metalsharp fix: unpooled path + 512MB shared reserve (MVKMTLBufferAllocation). Unverified in-game. Candidate for our MoltenVK-enshrouded if long sessions slow down (Enshrouded uses Vulkan natively, many pools?).
- Wine macOS: fault on thread Wine did not create (libdispatch Metal/D3DMetal worker) -> no TEB -> save_context faults reading 0x2f0 -> infinite loop (frozen window, never exits). highball-engine patch 0028 restores default signal action. Cosmopolitan detects it externally (pagefaults/s, mach msgs/s). Root cause in GravityMark D3D12 >155k asteroids: Apple AGX residency-set NULL read 0x14.
- Steam games missing VC++2010 etc: run _CommonRedist installscript.vdf (BEER PR#23); skip .NET installers (hang under Wine).
- FH2/FH3/FM5/FM6: all hit gs:[0x20] fiber read -> 0x8ff fault; generic fix scanning PE for the pattern beats per-title tables.
- NotProton bridge ntdll imports ntdll_get_dos_file_name/ntdll_get_unix_file_name; absent in Wine 10 ntdll.so. NotProton now at v1.2.3 (check WATCH).

## Follow-up: our MoltenVK-enshrouded tree vs metalsharp PR #9 (checked by code reading only)
- Same structure: MVKCommandEncodingPool (one per VkCommandPool) owns 3 MVKMTLBufferAllocator; each has a pool per power-of-two size up to maxMTLBufferSize; MVKMTLBufferAllocationPool never frees MTLBuffers (only setPurgeableState Volatile when idle) until the command pool is destroyed. >256KB sizes = one MTLBuffer each. So the growth mechanism exists here.
- Whether it bites Enshrouded (native Vulkan, probably few command pools) is NOT measured. PR diff not retrievable (no gh, WebFetch gives only description) -> would need own implementation: >256KB temp allocs bypass pool, release in cmdbuffer completed handler, 512MB shared reserve.
- Measure: during a 30-min session, `footprint -p <pid>` or `vmmap -summary` every 60s; look for IOAccelerator/Metal growth.
