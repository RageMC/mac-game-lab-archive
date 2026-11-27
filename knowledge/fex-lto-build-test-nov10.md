# FEX -DENABLE_LTO=True scratch build test (2026-11-10)

Result: NOT TESTABLE on this Mac as specified. No runtime change made.

- Source: https://wiki.fex-emu.com/index.php/Development:Setting_up_FEX (fetched 2026-11-10). The build is Linux-only: needs the x86-64 Linux cross toolchain (g++-x86-64-linux-gnu, libgcc cross dev packages), clang + lld (ThinLTO), python3-clang, and builds thunks for Linux. Recommended invocation: `CC=clang CXX=clang++ cmake -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_BUILD_TYPE=Release -DUSE_LINKER=lld -DENABLE_LTO=True -DBUILD_TESTING=False -DENABLE_ASSERTIONS=False -G Ninja ..`
- The Mac runtime's FEX is a prebuilt binary inside CrossOver runner crossover-27.0.0.41073-fex (NotProton 1.2.1 ships FEX only as binaries; source: /private/tmp seed, not a repo). There is no FEX source tree on this Mac and no Linux host (no docker, colima, lima, podman).
- Consequence: a with/without-LTO comparison would need a Linux x86-64 build host and a way to plug the result into the Darwin/Wine path, which is not what the wiki describes. Not pursued.
- To make this testable: obtain a Linux x86-64 build host (VM or remote) and the Darwin FEX source the runner's binary came from. Until then, LTO stays a non-candidate.
