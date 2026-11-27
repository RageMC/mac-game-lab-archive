# Rosetta on macOS 27: game subset policy (2026-10-30)
- Apple docs: after Rosetta end-of-support, "a subset of Rosetta functionality for older unmaintained gaming titles that rely on Intel-based frameworks" stays.
- Apple forum thread 830692 (Jun 2026, Graphics & Games engineer): x86_64 macOS games should keep working as on macOS 26; preview with `game-test-tool` (macOS 27 release notes, Gaming). Does NOT say whether Wine/CrossOver (Intel Wine under Rosetta) is covered. Open question; relevant because CX 26 stable still ships x86 Wine via Rosetta.
- Sources disagree on removal date (macOS 27 vs 28); unverified.
- Rosetta+AVX: `ROSETTA_ADVERTISE_AVX=1` makes Rosetta report AVX/AVX2/F16C/BMI in CPUID (Liondarkz/issn_pc PR #16, M4); not for Linux VMs. Check whether our launchers set it.
- Porting tricks from that PR: allocator confined to low 1 TiB window (mimalloc patch) for 40-bit pointer games; TLS via pthread key at gs:.
- Next: read macOS 27 release notes #Gaming for game-test-tool flags; test CX under game-test-tool when on macOS 27.

## Update 2026-10-30 (game-test-tool + AVX test)
- Release notes (via blakecrosley.com summary; Apple page not read directly): `sudo game-test-tool enable` + restart previews "legacy Intel-based games" mode. It DISABLES Rosetta ("non-game processes might crash"), beta-only. Rosetta is available through macOS 27; macOS 28 keeps only "certain older, unmaintained games that rely on Intel-based frameworks". Nothing says Wine/CrossOver is covered. Thread 830692 only addresses native x86_64 macOS games.
- Can CX/Wine x86 launch under it? UNVERIFIED. Needs enable+reboot (user action); this box: Configured disabled, Active inactive. Test after enabling: `arch -x86_64 /usr/bin/true`, then a CX x86 wine run. Because enabling turns off general Rosetta, expect Wine to fail unless Apple's game subset admits it.
- AVX test (VERIFIED, /tmp/cpuid/c.c, x86_64 build via arch -x86_64): without env: AVX=0 OSXSAVE=0 F16C=0 AVX2=0 BMI1=0; with ROSETTA_ADVERTISE_AVX=1: all =1. Native CPUID, not via wine.
- Launchers: CrossOver 27 `bin/wine` perl wrapper already sets ROSETTA_ADVERTISE_AVX=1 by default under Rosetta (unset/"0" -> removed; "0" means disable). So CX-based launchers need no export; only non-CX x86 launchers (own wine builds, raw x86 binaries) need it. Not changed anything.
