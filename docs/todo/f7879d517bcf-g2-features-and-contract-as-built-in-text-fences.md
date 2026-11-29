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
sprint: 755
sprint_id: 4a008321-1ca1-5ce4-b299-0608da5c4da1
sprint_title: 'One shaping workflow: close the seven gaps from Sprint 754'
---

Problem: features and contract are not built-in fence types, so every one-file app carries a three-line text runner. Behaviour: built-in rows for the two spec parts with a show verb. Verification: hello.bsh drops its runner function and the one-file self-test stays green. Source: docs/sprint-754-report.md, gaps found.
