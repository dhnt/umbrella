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
---

Spec: docs/sprint-798-master-execution-plan.md (M1). trove put and trove add accept a dir:PATH@host destination (refused as read-only today in resolve_writable_dest) and upload with the existing outpost ssh sftp put, with the local rule: create parents, overwrite. Offline or unknown host exits 3 with the existing message plus the fix command. Accept: hermetic test with the fake outpost (TROVE_OUTPOST_BIN) records the sftp put and the written row; offline case exits 3. Venue: GOWORK=off go -C examples/trove test ./... (bashy).

## Sprint 798 closed, 2026-12-05 late night (owner: close it, bring stories into 795 only if needed)

Reviewed against Sprint 795's design (chat and meet: GitHub circle store, hosted delivery buffer, Drive and S3 deferred). Trove file mounts are not part of chat or meet, so this story is not needed in 795; unlinked to the backlog. Alignment: the rclone address grammar and Drive work wait with the deferred Drive store (9e31b467); pick them up together.
