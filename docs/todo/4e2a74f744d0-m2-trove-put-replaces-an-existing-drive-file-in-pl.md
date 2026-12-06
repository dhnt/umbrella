---
id: 4e2a74f744d0
kind: feature
title: 'M2 trove: put replaces an existing Drive file in place (new drive-update verb in the google wrapper)'
seq: 3745
status: todo
priority: p2
labels:
    - trove
    - google
created: 2026-12-06T05:19:51.461372Z
---

Spec: docs/sprint-798-master-execution-plan.md (M2). Today put_drive refuses an existing name. A put onto an existing Drive file replaces its content in place (Drive keeps the old content as a revision), so all writable kinds share the cp overwrite rule. Add one drive-update verb to examples/google (files.update with media, dry-run like drive-upload). A folder or a Google Docs/Sheets/Slides file at the destination stays refused. Owner decision pending at planning: replace by default vs a --force flag; replace is the plan default. Accept: hermetic tests with the fake gws: new name uploads, existing name updates the same file id, Google Doc refused.

## Sprint 798 closed, 2026-12-05 late night (owner: close it, bring stories into 795 only if needed)

Reviewed against Sprint 795's design (chat and meet: GitHub circle store, hosted delivery buffer, Drive and S3 deferred). Trove file mounts are not part of chat or meet, so this story is not needed in 795; unlinked to the backlog. Alignment: the rclone address grammar and Drive work wait with the deferred Drive store (9e31b467); pick them up together.
