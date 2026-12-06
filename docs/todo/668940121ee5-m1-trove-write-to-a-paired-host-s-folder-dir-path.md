---
id: 668940121ee5
kind: feature
title: 'M1 trove: write to a paired host''s folder (dir:PATH@host) via outpost ssh sftp put'
seq: 3744
status: todo
priority: p2
labels:
    - trove
    - outpost
created: 2026-12-06T05:19:50.971527Z
sprint: 798
sprint_id: 9442440d-1b21-519c-8c6b-f1605f006202
sprint_title: Trove mounts as generic folders (KISS/MVP)
---

Spec: docs/sprint-798-master-execution-plan.md (M1). trove put and trove add accept a dir:PATH@host destination (refused as read-only today in resolve_writable_dest) and upload with the existing outpost ssh sftp put, with the local rule: create parents, overwrite. Offline or unknown host exits 3 with the existing message plus the fix command. Accept: hermetic test with the fake outpost (TROVE_OUTPOST_BIN) records the sftp put and the written row; offline case exits 3. Venue: GOWORK=off go -C examples/trove test ./... (bashy).
