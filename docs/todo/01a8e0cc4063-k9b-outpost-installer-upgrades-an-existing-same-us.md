---
id: 01a8e0cc4063
kind: task
title: 'K9b (outpost): installer upgrades an existing same-user install in place and names another user''s install; service install from another user explains itself'
seq: 3449
status: todo
priority: p0
created: 2026-12-02T08:45:03.194097Z
sprint: 770
sprint_id: 197a5dd2-41c4-5e21-a619-fb8dc8667075
sprint_title: 'Easy onboarding P0: free first agent and one kb everywhere (ai.dhnt.io/kb = bashy kb = GitHub = local)'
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
