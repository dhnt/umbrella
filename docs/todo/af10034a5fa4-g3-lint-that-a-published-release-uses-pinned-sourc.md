---
id: af10034a5fa4
kind: feature
title: 'G3: lint that a published release uses pinned sources only'
seq: 887
status: wontfix
priority: p2
labels:
    - shapeware
created: 2026-11-29T10:22:44.362913Z
sprint: 757
sprint_id: 3b19c509-5667-5d5b-9128-8d5b5683cc72
sprint_title: bashy dogfood fixes and one shaping workflow (consolidates 748, 751, 753, 755)
closed: 2026-12-04T07:11:32.996255Z
---

Problem: the pinned-only source rule (spec 2a) has no check. Behaviour: conform spec check reports a replace to a local path, a go.work dependency or a URL without sha256 in a release. Verification: lint cases for each refused source and for the three allowed ones (module version, URL with sha256, fences). Source: docs/sprint-754-report.md, gaps found.

## Sprint 757 outcome

The operator closed Sprint 757 after accepting the six P1 deliveries. This remaining P2/P3 story is closed as wontfix by the operator's scope decision. No implementation or delivery was accepted for this story.
