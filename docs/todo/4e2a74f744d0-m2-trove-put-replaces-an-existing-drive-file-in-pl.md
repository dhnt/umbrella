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
sprint: 798
sprint_id: 9442440d-1b21-519c-8c6b-f1605f006202
sprint_title: Trove mounts as generic folders (KISS/MVP)
---

Spec: docs/sprint-798-master-execution-plan.md (M2). Today put_drive refuses an existing name. A put onto an existing Drive file replaces its content in place (Drive keeps the old content as a revision), so all writable kinds share the cp overwrite rule. Add one drive-update verb to examples/google (files.update with media, dry-run like drive-upload). A folder or a Google Docs/Sheets/Slides file at the destination stays refused. Owner decision pending at planning: replace by default vs a --force flag; replace is the plan default. Accept: hermetic tests with the fake gws: new name uploads, existing name updates the same file id, Google Doc refused.
