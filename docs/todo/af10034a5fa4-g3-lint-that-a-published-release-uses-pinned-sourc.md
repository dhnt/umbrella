---
id: af10034a5fa4
kind: feature
title: 'G3: lint that a published release uses pinned sources only'
seq: 887
status: todo
priority: p2
labels:
    - shapeware
created: 2026-11-29T10:22:44.362913Z
sprint: 755
sprint_id: 4a008321-1ca1-5ce4-b299-0608da5c4da1
sprint_title: 'One shaping workflow: close the seven gaps from Sprint 754'
---

Problem: the pinned-only source rule (spec 2a) has no check. Behaviour: conform spec check reports a replace to a local path, a go.work dependency or a URL without sha256 in a release. Verification: lint cases for each refused source and for the three allowed ones (module version, URL with sha256, fences). Source: docs/sprint-754-report.md, gaps found.
