---
id: 0d9370722c10
kind: doc
title: 'V4: write the generic spec changes from V1 to V3 into the shapeware spec'
seq: 884
status: done
priority: p2
labels:
    - shapeware
created: 2026-11-29T10:12:15.626694Z
assignee: claude-fable5.2
sprint: 754
sprint_id: 3eb18571-f8ea-5e1d-9113-328c469005cf
sprint_title: 'One shaping workflow: one-file apps and module-pinned sources (validation)'
closed: 2026-11-29T10:19:16.718865Z
closed_by: claude-fable5.2
---

Problem: the spec says projecting the single .bsh is not in the MVP and addresses an implementation only by URL and commit. Behaviour: docs/shapeware-spec-v0.md gains the one-file form, the fence-to-file mapping, the missing-go.mod default, the pinned-only source rule and the module@version address, each tied to a V1, V2 or V3 result; everything else is listed as not in MVP. Verification: every changed paragraph cites the story that exercised it; conform spec check still passes on the V1 expansion. Plan: docs/sprint-754-master-execution-plan.md.
