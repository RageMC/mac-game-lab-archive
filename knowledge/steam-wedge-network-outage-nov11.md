# Steam wedge + network outage, 2026-11-11 (oversee)

- 01:18-~02:55: DNS failed on the Mac ("nodename nor servname provided"). Steam started during it, sat at ~100% CPU and
  refused every steam:// URL ("not allowed yet", steamurlcontroller.cpp:132 in console_log.txt). 7 sweep variants failed
  at 'launch' (~18 min each). The 03:02 self-review added steam_wedged() + SIGKILL fallback (tools/game-lab.py, sweep.py).
- The same outage made 3 claude -p runs end at once with "API Error: Can't reach the API server ... (ENOTFOUND)";
  runner.py filed them to done/ as if finished. Fixed: NET_FAIL_RE re-queues such tasks and holds lanes 10 min.
- Web check: no public reference to the "not allowed yet" message; Steam Community/Mac guides only suggest force-quit and
  restart (src: https://steamcommunity.com/discussions/forum/2/3874842132562525248 ,
  https://www.switchingtomac.com/steam-not-opening-on-mac-13-ways-to-fix/ ,
  https://developer.valvesoftware.com/wiki/Talk:Steam_browser_protocol). So kill + restart is the right handling.
- Open: the cause of the DNS outage was not found (LuLu firewall runs; not checked). If it repeats, look at it.

## Update 03:30: the real blocker was the POSIX semaphore table, not only the network
- After the network came back, the restarted Steam (03:01) still refused steam:// URLs. console_log.txt showed
  "Failed to create BinarySemaphore ... errno: 28" (ENOSPC). Probe: only 9 of kern.posix.sem.max=10000 free; Python
  multiprocessing.Semaphore() also failed with Errno 28. Disk was fine (925 GB free).
- Leaker: Steam's own libraries; names "/BSem/%x", "/BSem/%x.2", "/Evt/%x", "/MTX/%x", "/MTX/%x.2" where %x = CRC32 of
  the long name (verified: crc32("SteamChrome_ClientStream_87423_57999_client_avail.BinSemLock") = e06afe9c, as logged).
  Wine game processes hold ~1500 of them during a run (Steam's overlay library is injected), so every killed run leaks.
- Fix without root: tools/semclean.py tries all 2^32 hashes x 5 forms (~300k hashes/s, ~4 h/pass, one core, paused
  while Wine runs), skipping names lsof shows as open. 307 freed in 6 min; Steam restarted 03:17 and the DD2 sweep
  reached the game at 03:22. Wired: local-worker side job (auto, <1000 free), game-lab sem_ensure() before steam_start,
  steam_quit SIGTERM before SIGKILL, steam_wedged also on errno 28, runner health check (<300 free).
- A reboot would also clear the table at once (not done: unattended).
- Sources: XNU posix_sem.c (ENOSPC above posix_sem_max, default 10000) https://opensource.apple.com/source/xnu/xnu-1228/bsd/kern/posix_sem.c.auto.html ;
  darwin-dev "sem_open() returns ENOSPC" (repeats until reboot; no tool lists POSIX semaphores)
  https://lists.apple.com/archives/darwin-dev/2010/Jul/msg00013.html ; https://lists.apple.com/archives/darwin-dev/2005/Jun/msg00078.html
