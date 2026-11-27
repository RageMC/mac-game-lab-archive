#!/bin/bash
# Tests for the assist system (free models + local model + Claude). Run after editing any of these tools.
# Hooks run under /usr/bin/python3 (3.9): a newer-only syntax silently disabled the per-message hook on 2026-11-03.
cd "$(dirname "$0")"; fail=0
for f in fanout.py freellm-assist.py llm.py local-digest.py local-worker.py local-scout.py scoreboard.py; do
  /usr/bin/python3 -m py_compile "$f" 2>/dev/null || { echo "FAIL py3.9 compile: $f"; fail=1; }
done
/usr/bin/python3 - <<'PY' || fail=1
import sys; sys.path.insert(0, ".")
import fanout
src = "DXMT is a Metal-based implementation of D3D11. Set DXMT_ENABLE_NVEXT=1 for DLSS. It reached 57 fps on M1 Pro."
kept, ok, bad = fanout.ground('**1. DLSS**\n- a ("Set DXMT_ENABLE_NVEXT=1 for DLSS")\n- b 90 fps ("reached 57 fps on M1 Pro")\n'
                              '- c ("Vulkan backend included")\n- d no quote\nNONE', src)
assert (ok, bad) == (1, 3), (ok, bad, kept)
assert "DLSS" in kept and "Vulkan" not in kept
print("ground ok")
PY
/usr/bin/python3 - <<'PY2' || fail=1
import importlib.util, sys
sp = importlib.util.spec_from_file_location("fa", "freellm-assist.py"); src = open("freellm-assist.py").read()
import re; m = re.search(r"TOOLCALL = (re.compile\(.*\))\n", src); T = eval(m.group(1))
assert len(T.findall("tool: read_file\npath: ~/x\n---\ntool: read_file")) >= 2
assert len(T.findall('<dots_function_call>\n<invoke name="read">')) >= 2
assert len(T.findall("- Read digests first: cat digests/x.md\n- Scoreboard: run it")) < 2
print("toolcall filter ok")
PY2
curl -sf -m 5 http://127.0.0.1:8765/v1/models >/dev/null || { echo "FAIL proxy down"; fail=1; }
echo '{"prompt":"yes"}' | /usr/bin/python3 freellm-assist.py | grep -q . && { echo "FAIL hook did not skip a short reply"; fail=1; }
[ $fail = 0 ] && echo "assist tests: PASS" || { echo "assist tests: FAIL"; exit 1; }
