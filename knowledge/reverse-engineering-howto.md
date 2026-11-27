# Reverse engineering how-to (tested 2026-10-30 on Wine's version.dll, M1 Max)
Tools: Ghidra 12.2 (brew; `/opt/homebrew/Cellar/ghidra/12.2/libexec/support/analyzeHeadless`), radare2 (`r2`), `objdump -p`, JDK `/opt/homebrew/opt/openjdk@25` (system `java` is 1.8 and too old; wrapper `ghidraRun` sets JAVA_HOME itself, analyzeHeadless does not → export it).
Test DLL: ~/Library/Application Support/CrossOver/Bottles/ms-base/drive_c/windows/system32/version.dll (48 KB). Copy it into a fresh dir; never analyze in place.

## Ghidra headless + decompile script (14 s for version.dll)
```
export JAVA_HOME=/opt/homebrew/opt/openjdk@25/libexec/openjdk.jdk/Contents/Home
mkdir -p /tmp/re/{proj,scripts,in}; cp <dll> /tmp/re/in/
/opt/homebrew/Cellar/ghidra/12.2/libexec/support/analyzeHeadless /tmp/re/proj t1 \
  -import /tmp/re/in/version.dll -scriptPath /tmp/re/scripts \
  -postScript DumpDecomp.java <name-substring> -overwrite -deleteProject
```
DumpDecomp.java (GhidraScript; kept in knowledge/DumpDecomp.java): opens DecompInterface, loops `getFunctionManager().getFunctions(true)`, filters by name substring from `getScriptArgs()` (first 5 if none), prints `getDecompiledFunction().getC()`. Output appears as `INFO DumpDecomp.java>` log lines (pipe through `grep -A30`).
- Drop `-deleteProject` to keep the project; re-open later with `-process version.dll -noanalysis -postScript ...` (skips re-analysis, much faster).
- Large exes: add `-analysisTimeoutPerFile 600`; `-max-cpu N`. Wine PE stubs mostly decompile to forwarders (jmp to kernelbase); real logic lives in kernelbase/ntdll/win32u.
- PDB-less Wine builtins export names, so name filtering works; stripped game exes need address filters (`getFunctionAt(toAddr(0x...))`).

## r2 one-liners
- `r2 -q -c 'iI~arch,bits' f.dll` (x86 64, PE) · `iE~Name` exports · `ii` imports · `iz~text` strings
- `r2 -q -e bin.relocs.apply=true -c 'aa; afl~Name; pdf @ 0xADDR' f.dll` disassembly (resolves import thunks; without relocs you get a warning). Add `-e scr.color=0` to avoid ANSI codes in logs.
- `axt @ sym.imp.X` callers; `pdc @ addr` pseudo-C; `/x 488d` byte search.
- `objdump -p f.dll` PE headers/exports (Apple objdump understands coff-x86-64).
Rules: diagnose compatibility only; fix the layer (Wine patch/shim), not the game binary; no DRM/anti-cheat bypass.

## Agent-driven RE: headless Ghidra MCP (installed 2026-10-30)
Chosen: **bethington/ghidra-mcp** (Apache-2.0, commit in tools/vendor/ghidra-mcp/COMMIT, v7.0.0). Why over LaurieWired/GhidraMCP (11.6k stars, last push 2026-10-10):
- bethington has a real standalone Java `GhidraMCPHeadlessServer` (no GUI, 201 tools) and its `main` builds on Ghidra 12.2 (needs Java 25; CHANGELOG "builds and runs on Ghidra 12.2"). README still says "12.1.4 only", but the 12.2 build + run works here.
- LaurieWired: headless only via PyGhidra (`uvx ... ghidra-mcp --headless --binary X`), README pins Ghidra 12.1.4, Java 21, fewer tools; needs pyghidra + native decompiler build on macOS. Not tried (not needed).
Build (once, ~30 s): `cd <clone> && JAVA_HOME=openjdk@25 GHIDRA_INSTALL_DIR=/opt/homebrew/opt/ghidra/libexec ./gradlew buildExtension -PGHIDRA_INSTALL_DIR=$GHIDRA_INSTALL_DIR --no-daemon` → build/libs/GhidraMCP-7.0.0.jar (copied to tools/vendor/ghidra-mcp/ with the python bridge).
Wiring:
- `tools/ghidra-mcp.sh` = MCP stdio entry: starts the Java headless server on 127.0.0.1:8089 (nohup, log logs/ghidra-mcp-server.log) if the port is closed, then `uv run bridge-mcp-ghidra --transport stdio`. The server keeps running after the claude run (one shared JVM); `pkill -f GhidraMCPHeadlessServer` to stop. Scripts endpoints are off (GHIDRA_MCP_ALLOW_SCRIPTS unset).
- `tools/ghidra-mcp.json` = `{"mcpServers":{"ghidra":{"command":".../tools/ghidra-mcp.sh"}}}`. runner.py passes `--mcp-config tools/ghidra-mcp.json` and `MCP_TIMEOUT=90000` (first start = uv env + JVM > default 30 s, otherwise "0 tools"). Manual: `MCP_TIMEOUT=90000 claude -p "..." --mcp-config ~/claude-queue/tools/ghidra-mcp.json`.
- Bridge runs lazy: ~77 tools visible (`mcp__ghidra__import_file`, `find_functions`, `list_program_items`, `force_decompile` (by address), `rename_function`, `list_strings`, `open_program`, `list_open_programs` …). There is no `decompile_function` name in lazy mode; use `force_decompile`.
Proof: import /tmp/gm/in/wow64win.dll (204 KB, import+analysis 16 s, 1436 functions) → `list_program_items kind=exports` → `force_decompile address=180013400` returned DllMain C. Test: tests/ghidra-mcp-headless.sh (version.dll, GetFileVersionInfoSizeW) PASS.
Gotchas: wow64win.dll is stripped of local names (`wow64_NtUserGetRawInputDeviceList` is not findable by name; only 3 exports: entry, sdwhwin32, Ordinal_1) → reach internals by address/xrefs/strings. Always copy DLLs to a scratch dir and import the copy. Don't run during a game only if you touch Wine files; this reads copies, so it's safe.
