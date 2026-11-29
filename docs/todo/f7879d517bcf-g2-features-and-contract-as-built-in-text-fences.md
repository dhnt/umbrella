---
id: f7879d517bcf
kind: feature
title: 'G2: features and contract as built-in text fences'
seq: 886
status: todo
priority: p2
labels:
    - shapeware
created: 2026-11-29T10:22:44.065877Z
sprint: 757
sprint_id: 3b19c509-5667-5d5b-9128-8d5b5683cc72
sprint_title: bashy dogfood fixes and one shaping workflow (consolidates 748, 751, 753, 755)
---

Problem: features and contract are not built-in fence types, so every one-file app carries a three-line text runner. Behaviour: built-in rows for the two spec parts with a show verb. Verification: hello.bsh drops its runner function and the one-file self-test stays green. Source: docs/sprint-754-report.md, gaps found.
