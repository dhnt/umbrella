---
id: 1493782b6fc0
kind: feature
title: 'G1: gomod fence verbs to download a module and print its directory'
seq: 885
status: todo
priority: p1
labels:
    - shapeware
created: 2026-11-29T10:22:43.771793Z
sprint: 757
sprint_id: 3b19c509-5667-5d5b-9128-8d5b5683cc72
sprint_title: bashy dogfood fixes and one shaping workflow (consolidates 748, 751, 753, 755)
---

Problem: the gomod fence has only tidy, build, vet, test and run, so a script that is not Go cannot reach a dependency pinned in its fenced go.mod. Behaviour: two verbs with declared effects, one that downloads the required modules and one that prints a module's directory. Verification: a one-file app with a gomod fence reads a file from a pinned module; unit test on the verb table; calling them under a read-only guard is denied with 126. Source: docs/sprint-754-report.md, gaps found.
