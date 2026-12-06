---
id: ca2cdb382eb1
kind: enhancement
title: Circle store git calls carry their own credential; no git config touched
seq: 3727
status: wontfix
priority: p2
labels:
    - chat
created: 2026-12-05T21:01:25.960919Z
sprint: 797
sprint_id: 455dfa19-e0e1-5945-8e7b-2457d28f106d
sprint_title: Shape button, decision page and Riverside Bikes live tests (moved out of Sprint 795)
closed: 2026-12-06T01:58:20.117271Z
---

Follow-up (2026-12-05, case 2 setup). Today a member's outpost pushes to the circle owner's store with the host's git credential helpers (yoke pkg/feed/gitstore Run passes the host environment), so a member must change git config (e.g. a URL-scoped helper: git config --global credential.https://github.com/OWNER/REPO.git.helper '!gh auth git-credential' and ...useHttpPath true; undo: git config --global --unset credential.https://github.com/OWNER/REPO.git.helper and --unset ...useHttpPath). Fix: the store's git calls get their own credential for that repository only, via GIT_CONFIG_COUNT/KEY/VALUE or GIT_ASKPASS fed from a bashy secret named per store, touching no git config; a missing credential fails with cause and fix.

## Triage, 2026-12-05 night (owner's go on the revised plan)

Closed as merged into story b3f9da0e74c4 (Sprint 795). Its acceptance carries this item.
