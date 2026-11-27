#!/bin/bash
# MCP stdio entry for headless Ghidra (bethington/ghidra-mcp @ vendor/ghidra-mcp/COMMIT).
# Starts the Java headless server on 127.0.0.1:$PORT if absent, then execs the Python bridge.
V="$(cd "$(dirname "$0")" && pwd)/vendor/ghidra-mcp"
PORT="${GHIDRA_MCP_PORT:-8089}"
G=/opt/homebrew/opt/ghidra/libexec
export JAVA_HOME=/opt/homebrew/opt/openjdk@25/libexec/openjdk.jdk/Contents/Home
export GHIDRA_MCP_URL="http://127.0.0.1:$PORT"
if ! nc -z 127.0.0.1 "$PORT" 2>/dev/null; then
  CP="$V/GhidraMCP-7.0.0.jar"
  for j in $G/Ghidra/Framework/*/lib/*.jar $G/Ghidra/Features/*/lib/*.jar $G/Ghidra/Processors/*/lib/*.jar; do CP="$CP:$j"; done
  mkdir -p "$HOME/claude-queue/logs"
  nohup "$JAVA_HOME/bin/java" -Dghidra.home=$G -Dapplication.name=GhidraMCP -cp "$CP" \
    com.xebyte.headless.GhidraMCPHeadlessServer --bind 127.0.0.1 --port "$PORT" \
    >"$HOME/claude-queue/logs/ghidra-mcp-server.log" 2>&1 </dev/null &
  for i in $(seq 60); do nc -z 127.0.0.1 "$PORT" 2>/dev/null && break; sleep 1; done
fi
exec /opt/homebrew/bin/uv run --quiet --project "$V" bridge-mcp-ghidra --transport stdio
