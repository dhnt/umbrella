---
id: 03719a8ad43b
kind: task
title: 'Share apps part 2a (release prerequisite, blocks the next cloudbox release): list every member who reached a built-in (shell, desktop, clipboard, ssh) only through another app''s grant on the same host, per owner and host, read-only from production; the owner decides per row whether to add an explicit built-in share'
seq: 3490
status: todo
priority: p0
created: 2026-12-03T07:00:17.225926Z
sprint: 779
sprint_id: 0d57f46c-8e6a-5398-85a0-2ca1fdb75012
sprint_title: 'Share apps part 2a: production check of members who reach built-ins only through another app''s grant (release prerequisite)'
---

Split from 88bfcf61 item 1 (owner 2026-12-02). Part 1 (f42da2e5) is on hosted dev d1a4992 and in v0.18.87 candidate; it removes host-wide reach, so a member who used shell/desktop/clipboard/ssh only through another app's grant loses it when part 1 ships.

Acceptance:
1. A read-only query (no writes) over production grants lists each affected (owner, host, member, built-in, granting app). Run with the operator's approval; record how it was run.
2. The list and the owner's per-row decision (add explicit share / let lapse) are recorded in the private release record, never in public docs or this repo.
3. Rows the owner approves get an explicit built-in share before the release that carries part 1.
4. The release train item for part 1 names this story as done.
Owner: sprint manager with the owner; no worker.

## Moved to Sprint 779 (2026-12-03)

Sprint 778 ended with this story open: it waits only on the owner's choice of data access.
Options offered: A) the owner signs in to the console with their personal account (covers the
owner's own hosts); B) also the operator sign-in (cross-owner check for tokens named after another
owner's host, and which other owners have hosts); C) read-only database access (changes production
access; needs explicit approval). Known: the cloud provider app token has no database scope; the
operator console has no grants view. Take `bashy claim chrome-browser` before using the browser.
The related grant-read security fix is on hosted dev and ships with the next cloudbox release.
