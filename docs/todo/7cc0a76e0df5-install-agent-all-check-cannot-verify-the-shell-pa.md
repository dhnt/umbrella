---
id: 7cc0a76e0df5
kind: bug
title: 'install-agent --all --check cannot verify the shell part on native Windows: the shim is a POSIX script'
seq: 3568
status: wontfix
priority: p1
created: 2026-12-04T14:48:32.724823Z
closed: 2026-12-04T19:04:59.092766Z
---

Found by Sprint 785 R4 (bashy efb22efc): on Windows the bashy-only case skips the final --check when ~/.bashy/shims/bash exists, because the checker launches the POSIX shim directly. Worker's claim, not yet reproduced on the Windows host. Windows native first: either the shim or the checker must work natively. Until fixed the skip hides it.

## Reproduced, 2026-12-04 (Sprint 785 conductor, native Windows gate host)

bashy main e5a91954, throwaway home. `install-agent agy --all --yes` exits 0
and writes `shims/bash`, `sh` and `zsh` as `#!/bin/sh` scripts. Then
`install-agent agy --all --check` reports `shell: missing` (mcp wired, skill
wired) and exits 1. In the Genie suite on Windows the bashy-only case
therefore skips the final check for agy, antigravity and muse; only opencode,
which has no path shim, is verified end to end.

Cause class: product defect, older than Sprint 785 (the shim writer); R3's
`--all --check` exposed it. Two things are wrong: a POSIX script named `bash`
is not something a native Windows program can launch, and the checker reports
the part as missing after a successful install.

Not decided here: what the right native form is (how each such agent runs a
command on Windows is not established; test that first on the Google pilot,
Sprint 787). Done when the Windows skip in `checkGenieAppsBashyOnlyInstall`
is removed and the case passes.

Practice elsewhere, for whoever fixes it: package managers that put commands
on the Windows path write a native launcher beside the POSIX script. One
family writes a `.cmd` and a PowerShell wrapper; that works only when the
caller starts programs through a shell, because the Windows process call does
not run a `.cmd` by bare name. The other family writes a small `.exe`
launcher with a sidecar file naming the target and its environment; that
works for every caller. Since the agents here start `bash` directly, the
`.exe` form is the safe one, with the AGENT marker in the sidecar. Confirm
first that each such agent looks for `bash` at all on Windows; one that uses
the system shell there needs no shim, and its shell part should be reported
as not applicable instead of missing.

Kept out of Sprint 785: its two pilot vendors do not use the path shim. It
blocks the Windows leg of the Google pilot (Sprint 787).

## Triage, 2026-12-04

Closed as a duplicate, not as fixed: folded into Sprint 787 story G0 (cfe46ce6), part 2. The reproduction and the practice note above are G0's starting point.
