# Triptych: Linux desktop in the app (2026-11-15)

Source: own run in ~/src/triptych (commits 97e1120, 4096788 on RageMC/triptych, private).

- Host files into a LinuxRunner/iSH guest: use the engine's `ISH_BIND_MOUNTS="/guest/path=/host/dir:ro"` env var
  (upstreams/linuxrunner main.c `apply_env_bind_mounts`), set before `tp_linux_start`. Files written straight into
  `<rootfs>/data/` have no meta.db inode and the guest gets ENOENT (fs/fake.c `fakefs_open`). Read-only bind files
  show mode 0444, so run scripts with `sh path`.
- Typing a ~6 KB heredoc into the guest console through the host pty did NOT arrive (the shell never saw the
  terminator; files were never created). Don't ship files through the console.
- `git -C <dir> apply x.patch` where <dir> is a non-repo folder INSIDE another git worktree (e.g. build/ in the
  project) silently applies nothing (paths are taken relative to the outer repo). Use `patch -p1 -d <dir>`.
- Xvfb `-fbdir /dev/shm` file: the host canvas must reopen when the inode changes (Xvfb restart recreates it) and
  ignore files born before Start, or it shows a stale frame left in a copied rootfs.
- The guest XTest agent answers every JSON command; the host must read and drop replies or the agent's sendall()
  eventually blocks.
- XCUITest: on the iPad Simulator Henge's tabs are not `app.tabBars` nor plain buttons (TriptychHengeUITests is
  iPhone-only for now).
