---
id: 5284e32e8ed4
kind: feature
title: 'M3 trove: rclone:REMOTE:FOLDER mount kind (S3, OneDrive, Dropbox, WebDAV) over bashy rclone'
seq: 3746
status: todo
priority: p2
labels:
    - trove
    - rclone
created: 2026-12-06T05:19:51.946936Z
sprint: 798
sprint_id: 9442440d-1b21-519c-8c6b-f1605f006202
sprint_title: Trove mounts as generic folders (KISS/MVP)
---

Spec: docs/sprint-798-master-execution-plan.md (M3). trove mount add PATH rclone:REMOTE:FOLDER using the same address grammar as yoke pkg/feed/rclonestore (Sprint 795 story 9e31b467; coordinate on grammar only, no shared code). ls/find/stat via bashy rclone lsjson, cat via bashy rclone cat, put via bashy rclone copyto (overwrite). Credentials stay in rclone's own config; an unknown remote fails with bashy rclone listremotes / bashy rclone config as the fix. Vault projection is a non-goal (Sprint 691). Accept: hermetic tests on rclone::local:/ABS covering every verb; no cloud account.
