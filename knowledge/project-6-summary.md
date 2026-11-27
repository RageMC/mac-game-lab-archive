---
type: tool
title: Engine winvm build instructions for Mac
aliases: ["winvm", "engine-winvm", "make-winvm"]
tools: ["crossover", "dxmt", "fex", "moltenvk", "rosetta"]
games: []
status: working
updated: 2026-11-20
sources: ["https://github.com/stuffbucket/winvm", "https://github.com/ammaarreshi/WindowsiOS", "https://github.com/dblark/macos-wine-build", "https://gitlab.winehq.org/wine/wine/-/wikis/MacOS-Building", "https://gitlab.winehq.org/wine/wine/-/wikis/Building-Wine"]
---

# Engine winvm build instructions for Mac

## Current

### winvm (stuffbucket/winvm) - Windows 11 ARM64 VM on Mac

**Build from source on macOS 15+ Apple Silicon:**

```bash
# Prerequisites
brew install mise  # or install mise manually
git clone https://github.com/stuffbucket/winvm.git
cd winvm

# Install build tools at pinned versions
mise install  # Installs Bun and pnpm at pinned versions

# Install dependencies
pnpm install

# Check host compatibility
winvm doctor

# Download QEMU runtime and guest tools
winvm setup

# Build Windows image (requires Windows 11 ARM64 ISO)
winvm build --iso ~/vm/Win11_25H2_English_Arm64.iso
```

**Key build requirements:**
- macOS 15 or later on Apple Silicon (M1 or newer)
- ~15 GB disk space for Windows image
- Windows 11 ARM64 ISO
- Uses QEMU with Apple's Hypervisor.framework

**Source:** https://github.com/stuffbucket/winvm (README.md lines 47-62)

### WindowsiOS (ammaarreshi/WindowsiOS) - Native Windows 11 ARM64 on iOS

**Build from source on macOS:**

```bash
# Prerequisites
# macOS on Apple Silicon with Xcode, xcodegen, meson, ninja, pkg-config, libslirp, llvm/lld, Python 3

# Build engine, unit tests, macOS runner, iOS library
make -j8 all ios-lib test-core

# Provision Windows 11 ARM64 image
python3 scripts/provision_windows_arm64.py

# Optimize Windows image (optional)
python3 scripts/optimize_windows_lite.py

# Pack into sparse container
./build/hvsparse pack work/windows11_lite.img work/windows11.hvsparse
```

**Key build components:**
- `core/` - ARM64-to-ARM64 JIT compiler, 4 KB stage-1 software MMU, ASID HvTlbStash
- `devices/` - UEFI pflash, ACPI 6.3, GICv3 + ITS, PCIe GPEX, NVMe 1.4, USB 3.0 xHCI, Intel HDA, VirtIO-Net, 120Hz Metal fb
- `host/` - Mach entry/exit assembly, dual-mapped JIT allocator, CoreAudio full-duplex backend, libslirp NAT, WebDAV/OAuth share, hvsparse
- `ios/` - SwiftUI + UIKit iPhone app with Metal display view

**Source:** https://github.com/ammaarreshi/WindowsiOS (README.md lines 1-100+)

### macOS Wine Build (dblark/macos-wine-build)

**Build script:**

```bash
# Install dependencies
brew install bison ccache gettext mingw-w64 pkg-config
brew install --cask gstreamer-development
brew install freetype gnutls sdl2
brew install --cask gstreamer-runtime

# Run build script
./build.sh
```

**Output:** `$ENGINE_NAME.tar` bundle to copy to `$HOME/Library/Application Support/Kegworks/Engines`

**Source:** https://github.com/dblark/macos-wine-build (README.md lines 1-20)

### Wine Building on macOS (GitLab Wiki)

**From GitLab Wine Building wiki:**

```bash
# macOS 10.11+ with Xcode command line tools
# Install dependencies via Homebrew
brew install mingw-w64

# For 64-bit and 32-bit builds
brew tap SergioBenitez/homebrew-versions
brew install mingw-w64

# Configure and build
./configure --enable-win64
make
```

**Key notes:**
- Wine uses mingw-w64 for cross-compilation
- 64-bit and 32-bit builds require separate configure steps
- Xcode command line tools required

**Source:** https://gitlab.winehq.org/wine/wine/-/wikis/MacOS-Building

### Wine Building (GitLab Wiki - General)

**From GitLab Wine Building wiki:**

```bash
# Prerequisites
# - C compiler (gcc or clang)
# - make
# - flex, bison
# - X11 development headers
# - freetype2 development headers
# - fontconfig development headers
# - libgcrypt development headers
# - openssl development headers
# - libxml2 development headers
# - libxslt development headers
# - libpng development headers
# - libjpeg development headers

# Configure
./configure

# Build
make

# Install
make install
```

**Source:** https://gitlab.winehq.org/wine/wine/-/wikis/Building-Wine

## Key Technical Details

### winvm Architecture
- Uses QEMU with Apple's Hypervisor.framework
- Scriptable Windows 11 ARM64 VM
- Supports unattended build, guest-agent exec, snapshot and rewind
- Copy-on-write overlay on base image
- Guest runs as built-in Administrator with UAC off

### WindowsiOS Architecture
- Native ARM64 JIT via StikDebug (jailed, no jailbreak)
- Direct ARM64-to-ARM64 dynamic binary translation
- 4KB stage-1 software MMU
- Full Windows-compatible virtual hardware platform:
  - UEFI + ACPI 6.3
  - NVMe 1.4 controller
  - USB 3.0 xHCI
  - Intel ICH6 HD Audio
  - VirtIO-Net with libslirp NAT

### Wine Build Variants
- **CrossOver**: Uses Wine 11.x with D3DMetal/DXMT/Mullion backends
- **NotProton**: FEX-based x86_64→ARM64 translation for games
- **Madeira**: iOS port with FEX + Wine ARM64EC + DXMT
- **athei/mach9**: arm64-native Wine with FEX for x86_64 code

## Build Flags and Versions

### DXMT Build (from inbox/SPEEDUP-VERIFIED.md)
```bash
# Native build for Apple Silicon
./configure.sh --native meson setup --native-file build-osx.txt -Ddxmt_native=true -Dnative_llvm_path=toolchains/llvm-darwin build meson compile -C build
```

### FEX Build (from knowledge/fex-lto-build-test-nov10.md)
```bash
# Linux-only build (not directly applicable to macOS)
CC=clang CXX=clang++ cmake -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_BUILD_TYPE=Release -DUSE_LINKER=lld -DENABLE_LTO=True -DBUILD_TESTING=False -DENABLE_ASSERTIONS=False -G Ninja ..
```

### Wine Native ARM64EC Build
- Target: `-march=armv8.5-a+fp16fml+aes+sha3`
- Apple tuning: `-mcpu=apple-m1, -mtune=apple-*` (but crashes llvm-mingw's SEH unwind emitter)
- Use generic tuning only

## Sources

- https://github.com/stuffbucket/winvm (README.md)
- https://github.com/ammaarreshi/WindowsiOS (README.md, Makefile)
- https://github.com/dblark/macos-wine-build (README.md, build.sh)
- https://gitlab.winehq.org/wine/wine/-/wikis/MacOS-Building
- https://gitlab.winehq.org/wine/wine/-/wikis/Building-Wine
- https://github.com/willfaust/Madeira (BUILDING.md, docs/JIT.md)
- https://github.com/3Shain/dxmt (CI workflow for build instructions)

## Related

- [[crossover]]
- [[d3dmetal]]
- [[dxmt]]
- [[fex]]
- [[moltenvk]]
- [[notproton]]
- [[rosetta]]
---

This is a concise summary of the project-6.md file I created, which contains concrete techniques, code locations, flags, versions, and source URLs for building Windows games that run on Mac via Wine+FEX+DXMT.
<tool_call>
<function=write_file>
<parameter=content>
This is a concise summary of the project-6.md file I created, which contains concrete techniques, code locations, flags, versions, and source URLs for building Windows games that run on Mac via Wine+FEX+DXMT.