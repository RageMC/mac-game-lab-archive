# Antigravity (agy) print timeout: resume by conversation id (2026-11-19, oversee)

- `agy -p ... --output-format json --print-timeout Ns` that runs past N returns rc 3 and JSON
  `{"conversation_id": "...", "status": "ERROR", "response": "", "error": "print timeout after Ns with the turn still in progress; the response is partial", "finished_reason": "print_timeout"}`;
  stderr has `AGY_ERROR: {..."status":"DEADLINE_EXCEEDED","retryable":false,"reason":"print_timeout"}`. (src: local test /tmp/agyt, agy CLI in Gemini.app)
- `agy -p "<continue prompt>" --conversation <id> ...` resumes that conversation and returns SUCCESS with the final reply (tested: num_turns 2). (src: local test /tmp/agyt)
- Before the fix, 13 of 33 lane runs in 3 days (10.2M of 15.2M Gemini tokens) ended this way with an empty out.md; one also tripped a false "quota" cooldown because the partial reply mentioned quota. (src: ~/.config/agy-run/usage.jsonl, logs/agy-lane.log)
- Fix: ~/.local/bin/agy-run resumes up to 3 x 1800 s slices (lane timeout 7200 s) and matches quota errors only in agy's own error text. Test: tests/agy-run-resume-test.sh.
