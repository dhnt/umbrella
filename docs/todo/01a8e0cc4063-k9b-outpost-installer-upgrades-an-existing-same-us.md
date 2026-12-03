---
id: 01a8e0cc4063
kind: task
title: 'K9b (outpost): installer upgrades an existing same-user install in place and names another user''s install; service install from another user explains itself'
seq: 3449
status: done
priority: p0
created: 2026-12-02T08:45:03.194097Z
assignee: claude-opus5.5-s778
sprint: 778
sprint_id: 3c04791c-d277-548f-b96d-58978ee07db5
sprint_title: 'Critical carry-over from 770/771: share apps (A/O/C), outpost install/upgrade for the always-on steward, module-proxy integrity'
closed: 2026-12-03T08:34:30.66419Z
closed_by: claude-opus5.5-s778
---

## Acceptance (tests must pass; parent K9 f2140f6c)

Outpost repo (installers `scripts/install.sh`, `install.ps1`, and `service install`):
1. An existing same-user install (any older release, running or not) is upgraded in place: stop, replace,
   restart, verify version; never "failed while checking for a running outpost process". Test on Windows
   with a running old outpost.
2. Another OS user's install or running outpost is named in the output (user, version, port) and left
   alone, with the one command to remove it if wanted; exit 0 for this user's install.
3. `outpost service install` registering for a different OS user fails with access denied: the error says
   "run this as USER" (and why). Test with the registration call faked.
Branch off outpost main; tests in scripts/install_test.sh and the Windows installer test.

## Review of run 105 (conductor, 2026-12-02): item 3 done, items 1-2 missing

Item 3 is done and accepted in substance: outpost 8f7863b on branch `s770-k9b-installer`
(`requireWindowsServiceUser`: a different target account is refused with "run this as USER", before any
Task Scheduler call; TestWindowsServiceInstallRequiresTargetUser). Still to do, from that branch:
1. Installers (scripts/install.sh and install.ps1): an existing same-user install (any older release,
   running or not) is upgraded in place (stop, replace, restart, verify the version); never "failed while
   checking for a running outpost process". Tests: scripts/install_test.sh and the Windows installer test,
   with a running old outpost.
2. Another OS user's install or running outpost is named (user, version, port) and left alone, with the one
   command to remove it if wanted; exit 0 for this user's install. Test with a second user's process.
Merge all three together on outpost main.

## Review of run 106 (conductor, 2026-12-02): red on Linux; item 3 missing

Items 1-2 are on outpost branch `s770-k9b-installer` (9e8b5cc, 650c1ba) with installer tests. Two problems:
1. RED on the authoritative Linux lane (gate host, Ubuntu-24.04, fresh clone at 650c1ba, `bash
   scripts/install_test.sh`): "expected one outpost process after the upgrade, found 2". Not the venue: no
   real outpost runs in that lane (pgrep count 0), and the fake `ps` filters by the real uid, so root is
   handled. After the in-place upgrade the old pids are gone but two new fake outpost processes remain
   (a double start, or the supervisord fake leaving a child). Root-cause it on Linux, fix where the cause
   lives (installer or fixture), and run both installer tests on their platforms: the shell test in the
   Linux lane, the PowerShell test on Windows. The dev box (macOS) is not the venue for this.
2. Item 3 is not in the branch (the run started from main). It is commit 8f7863b on branch
   `s770-k9b-item3` (requireWindowsServiceUser + TestWindowsServiceInstallRequiresTargetUser). Include it.
Deliver one branch with all three items; record each test by name and platform.
