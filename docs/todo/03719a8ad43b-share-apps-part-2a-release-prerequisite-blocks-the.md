---
id: 03719a8ad43b
kind: task
title: 'Share apps part 2a (release prerequisite, blocks the next cloudbox release): list every member who reached a built-in (shell, desktop, clipboard, ssh) only through another app''s grant on the same host, per owner and host, read-only from production; the owner decides per row whether to add an explicit built-in share'
seq: 3490
status: todo
priority: p0
created: 2026-12-03T07:00:17.225926Z
sprint: 778
sprint_id: 3c04791c-d277-548f-b96d-58978ee07db5
sprint_title: 'Critical carry-over from 770/771: share apps (A/O/C), outpost install/upgrade for the always-on steward, module-proxy integrity'
---

Split from 88bfcf61 item 1 (owner 2026-12-02). Part 1 (f42da2e5) is on hosted dev d1a4992 and in v0.18.87 candidate; it removes host-wide reach, so a member who used shell/desktop/clipboard/ssh only through another app's grant loses it when part 1 ships.

Acceptance:
1. A read-only query (no writes) over production grants lists each affected (owner, host, member, built-in, granting app). Run with the operator's approval; record how it was run.
2. The list and the owner's per-row decision (add explicit share / let lapse) are recorded in the private release record, never in public docs or this repo.
3. Rows the owner approves get an explicit built-in share before the release that carries part 1.
4. The release train item for part 1 names this story as done.
Owner: sprint manager with the owner; no worker.
