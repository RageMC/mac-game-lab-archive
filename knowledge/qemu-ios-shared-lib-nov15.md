# QEMU (utmapp v10.0.12-utm) as an iOS shared lib: build + Simulator facts (2026-11-15, Triptych x86pc)
- Static cross deps work: glib 2.83.0 meson --wrap-mode=forcefallback (libffi/pcre2/proxy-libintl/zlib come from wraps, iconv from SDK), pixman 0.38.0 autotools --host=aarch64-apple-darwin --disable-arm-neon, libslirp 4.9.1. QEMU's pkg-config lookup is non-static, so add -lintl -liconv -lpcre2-8 -lffi -lz -lresolv -framework CoreFoundation -framework Foundation to --extra-ldflags.
- CC="xcrun --sdk iphonesimulator clang -target arm64-apple-ios17.0-simulator -isysroot ..." + --cross-prefix="" --cpu=aarch64. libucontext comes in via meson wrap (git clone into subprojects/).
- Shared lib exports qemu_init / qemu_main_loop / qemu_cleanup; there is NO qemu_main (system/main.c not built). Run them on one pthread.
- simctl launch passes a literal "--" into argv: drop it before qemu_init (else QEMU exits and kills the app silently, no crash report).
- TCG JIT works in the iOS Simulator with no extra steps; TCTI (--enable-tcg-threaded-interpreter) build is 320 MB unstripped (79 MB stripped) and 8-23x slower (Alpine boot 232 s vs 29 s).
- Busybox `date` has no %N: time guest benchmarks with /proc/uptime.
Sources: https://github.com/utmapp/UTM/blob/main/scripts/build_dependencies.sh , https://github.com/utmapp/UTM/blob/main/patches/sources , https://github.com/utmapp/qemu (tag v10.0.12-utm), https://www.cairographics.org/releases/
