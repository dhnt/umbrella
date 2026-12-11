---
id: f300f9ac48ee
kind: task
title: Signed releases and guarded pulls from a published upstream
seq: 4110
status: todo
created: 2026-12-11T19:15:42.680596Z
sprint: 842
sprint_id: 748b4fe4-c444-5f07-9950-06571759f838
sprint_title: 'Published apps: a developer''s app is the upstream for many owners'
---

R10 item 4. Depends on Sprint 840 G4 (pull from upstream). Publisher signs releases with the card key; a copy refuses a release whose signature fails; a pull that widens declared effects waits for the user's go; option to run an unknown publisher's app in the existing sandbox. Acceptance: tests for bad signature refused, effect-widening pull held, same-effect pull applied behind the scenes. Spec: docs/plan-shapeware-facets-surfaces-runtime.md R10.

Amended 2026-12-11 (owner review): the shared data pack is signed and hosted on a third-party service the developer owns (git host, cloud storage or CDN), never on the developer's outpost or the dhnt hub. Copies fetch it from there and check the signature. A copy accepts releases under a rotated key only after the key change appears in the directory (R10 item 7).
