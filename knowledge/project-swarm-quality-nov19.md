# Project swarm output quality (2026-11-19 oversee)

- tools/project_swarm.py kept any line whose QUOTE was verbatim on the page, even when the finding part was the prompt's
  own placeholder: 106 "- <finding> | QUOTE: ..." lines in Triptych docs/research/SWARM.md and 107 in SWARM-CONFIRMED.md
  (peer review confirmed the quote, not the finding). Fix: finding text must be >= 12 chars and not start with "<".
- swarm.project_research (la agent) filed a scuba-gear "Best BCDs for 2026" buying guide for the topic "BCD's extra layer"
  (the project name BCD = bcd-games launcher). Only gate was "has a URL". Fix: swarm.project_relevant() needs >= 3
  distinct project terms (wine, fex, ios, metal, jit, qemu, ...).
- swarm.project_topics used the first 16 words of each STATUS.md "Not done yet" item, so topics read
  "Linux the user requires all of this before the IPA : - Done 2026-11-16, Simulator :". Now: bold title + up to 3 open
  top-level sub-bullets per item (skips Done/Was/Fixed/Progress/...). 6 topics -> 15.
- SWARM-SELF.md rounds repeated rows verbatim (8 of 16 in the 11-19 09:11 round); swarm.py now drops rows whose item text
  is already in the inbox.
- Lesson: "quote verified" proves the page says it, not that the line is a finding or relevant. Check content, not only
  provenance.
- Test: tests/project-swarm-filters-test.sh. Health check in runner.py: placeholder lines in the newest 300 KB of the
  project's SWARM*.md. Backups: tools/*.bak-projtopics, *.bak-placeholder, runner.py.bak-swarmjunk, backups/swarm-md/.
