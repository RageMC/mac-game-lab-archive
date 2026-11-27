#!/bin/bash
# Usage: digest.sh <file-in-queue> "<what you need>"
# Summarises a big queue file with the free models (la-cloud = keyless cloud pool; falls back to local la) and prints the digest.
# Saves it to digests/<file>.digest.md so later readers can use the small file instead of the big one.
set -e
Q=~/claude-queue
f="$1"; q="$2"
[ -n "$f" ] && [ -n "$q" ] || { echo 'usage: digest.sh <file> "<question>"' >&2; exit 2; }
[ -f "$Q/$f" ] || { echo "no such file: $Q/$f" >&2; exit 2; }
mkdir -p "$Q/digests"
out="$Q/digests/$(basename "$f").digest.md"
# Keep runner diagnostics available during provider outages and keep the private log local.
if [ "$f" = runner.log ]; then
  set -o pipefail
  tmp=$(mktemp "$out.XXXXXX")
  trap 'if [ -e "$tmp" ]; then rm -f "$tmp"; fi' EXIT
  {
    printf '# Runner log digest\n\n## Recent health, failure and task events\n\n```text\n'
    tail -n 300 "$Q/$f" | awk '/health:|fail|error|timed out|lane .* started|runner started|stopped|reloading/' | tail -n 20 | cut -c 1-500
    printf '```\n\n## Latest log lines\n\n```text\n'
    tail -n 12 "$Q/$f" | cut -c 1-500
    printf '```\n'
  } > "$tmp"
  mv -f "$tmp" "$out"
  cat "$out"
  exit 0
fi
# A 170 KB runner.log timed out every time (digest 18 h stale on 2026-11-04 22:31): files over 60 KB are digested from
# their newest 30 KB, which is what workers need from a log anyway.
# The text is put IN the prompt: when la let the model read the file itself it took 2+ requests and runner.log's
# digest timed out at the runner's 240 s limit (14 timeouts, last 2026-11-06 11:05). One request answers in ~20 s.
src="$f"; what="The file $f follows."
if [ "$(wc -c < "$Q/$f")" -gt 60000 ]; then
  src="digests/$(basename "$f").tail.txt"
  tail -c 30000 "$Q/$f" | sed 1d > "$Q/$src"
  what="The file $f is too big to include whole; below is its newest 30 KB (older parts omitted)."
fi
body=$(cat "$Q/$src")
run() {
  "$1" --new --json -C "$Q" --allow-tool read_file,list_dir,grep,glob --deny-tool bash \
    "$what $q Answer in under 400 words. Quote exact text for any rule or number you report.

=== BEGIN $src ===
$body
=== END $src ===" \
  | /usr/bin/python3 -I -c 'import json,sys
# la prints a tool trace before its JSON line; take the last line that parses
for l in reversed(sys.stdin.read().splitlines()):
    try: print(json.loads(l).get("result","")); break
    except ValueError: pass'
}
# 2026-11-07: la-cloud is an agent loop; it re-read the file with tools (old lines) and took 3-4 min, so 7 digests a day
# hit the runner's 240 s limit. One plain request through tools/llm.py (50 s per model) answers in well under a minute.
res=$(printf '%s Answer in under 400 words. Quote exact text for any rule or number you report.\n\n=== BEGIN %s ===\n%s\n=== END %s ===\n' \
  "$what $q" "$src" "$body" "$src" | /usr/bin/python3 -I -c 'import sys
sys.path.insert(0, sys.argv[1])
import llm
print(llm.cloud(sys.stdin.read(), n=900, timeout=50, budget=140)[0])' "$Q/tools" 2>/dev/null || true)
run_to() { export what q src body Q; perl -e '$t=shift; $p=fork; if(!$p){setpgrp(0,0); exec @ARGV} $SIG{ALRM}=sub{kill 9, -$p; exit 124}; alarm $t; waitpid $p,0; exit $?>>8' "$TO" bash -c "$(declare -f run); run \"\$1\"" _ "$1"; }
# 2026-11-11 oversee: whitespace-only answers counted as success and left 1-byte digests that tasks were told to read
blank() { [ -z "$(printf '%s' "$1" | tr -d '[:space:]')" ]; }
# 2026-11-20: cloud budget 140 s + la-cloud 80 s stays under the runner's 240 s cap; la is skipped under PAUSE-LOCAL
# (it only falls back to la-cloud again).
blank "$res" && res=$(TO=80 run_to ~/.local/bin/la-cloud || true)
blank "$res" && [ ! -e "$Q/PAUSE-LOCAL" ] && res=$(TO=80 run_to ~/.local/bin/la || true)
blank "$res" && { echo "la-cloud and la failed (empty answer)" >&2; exit 1; }
printf '%s\n' "$res" > "$out"
printf '%s\n' "$res"
echo "(saved $out)" >&2
