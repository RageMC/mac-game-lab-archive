# Runner health-check false alarms and real faults (2026-11-06)

- Orphan check (task_child_alive): ps prints a prompt's newlines as the literal text `\012`; the task file has real newlines. Matching now accepts both. A live run was reported as an orphan.
- Oversee gap check: oversee_run_hist held a pre-fix deep-dive entry (2026-11-05 06:07). The deep-dive exclusion is in the code; old records stay in state.json until pruned.
- Digest "keeps failing": the digest was not failing. Digests are rebuilt only when a task asks; the check now starts a detached rebuild instead. The real timeout cause was the model reading the file in several requests (240 s limit); the text is now inlined in the prompt (runner.log digest: 137 s).
- Lab churn: uncounted games were ordered ahead of lab/FOCUS pins in maybe_lab, so the pinned game lost the slot every 30 min. Fixed.
- Coexistence: System UI processes (UserNotificationCenter etc.) became the user app; restores then tried to activate them. Excluded now. Separate case (2026-11-04, 217079 ms, user_app Claude): activate() could not bring Claude to the front for 216 s; cause not found (macOS focus rules are a likely reason; not verified).
- Sources: local logs (lab/coexist/guard.log, runner.log, state.json). No web sources used.
