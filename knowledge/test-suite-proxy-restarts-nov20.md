# Test suite restarted the free-model proxy (2026-11-20 oversee)

- Symptom: proxy local.claude-freellm restarted 6 times in 4 min (18:41-18:44) during tests/run-all.sh; launchd log
  "signaled service: Terminated: 15 ... sent by launchd" (= launchctl kickstart -k). Row proxy-probe-retries then failed rc=7.
- Cause: 5 suite rows (la-audit, health-launcher-stage, lab-steam-restart, ui-target-allowlist,
  needs-user-no-stale-eula-asks) call runner.health_problems({}) without RUNNER_SELFTEST_CHILD, so the live la-cloud
  probe ran, kickstarted the proxy and could fire a 40-target conformance run. --selftest itself was already guarded.
- Fix: tests/run-one.sh exports RUNNER_SELFTEST_CHILD=1; runner.log() mkdirs logs/ for temp Q dirs. Verified: proxy pid
  unchanged across a full suite, 342 pass.
- Also: 6 rows used "python3 -I runner.py --selftest", which skipped the shared cached selftest (lab-park-hud-guard 1 s fail).
- How to find the restarter next time: `log show --start ... --end ... --style compact | grep freellm` ("ran for N ms").
