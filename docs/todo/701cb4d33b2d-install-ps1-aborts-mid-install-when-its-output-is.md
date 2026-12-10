---
id: 701cb4d33b2d
kind: bug
title: 'install.ps1 aborts mid-install when its output is redirected: native stderr from ''bashy self install'' becomes a terminating error under ErrorActionPreference Stop'
seq: 3964
status: done
priority: p1
labels:
    - release
    - windows
    - installer
created: 2026-12-10T11:51:34.195756Z
assignee: claude-opus5.5-s832
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
closed: 2026-12-10T19:20:26.316998Z
closed_by: claude-opus5.5-s832
---

rc.49 QA 2026-12-10, Windows host, upgrade rc.48 -> rc.49-dev: '& ([scriptblock]::Create((irm https://dhnt.io/install.ps1))) -NoService -Version v1.0.0-rc.49-dev *>&1' stopped at outpost/scripts/install.ps1:195 (& bashy.exe @installArgs) with NativeCommandError on the stderr line 'bashy: refreshing the source checkout ... (63b3096199fe -> 92fb232fbf65)'. Root cause: product (installer) defect. Line 16 sets ErrorActionPreference Stop; Windows PowerShell 5.1 turns native stderr into ErrorRecords when the caller redirects (agents' tool runners capture both streams), so any stderr from self install aborts after the binaries are swapped and before self install finishes. Without the redirect the same one-liner completed (exit 0). Fix: set ErrorActionPreference Continue around the native call (as lines 73/103/116/130 already do) and rely on LASTEXITCODE; add a test that runs the installer under *>&1.
