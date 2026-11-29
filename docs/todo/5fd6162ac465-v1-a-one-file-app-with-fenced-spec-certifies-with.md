---
id: 5fd6162ac465
kind: spike
title: 'V1: a one-file app with fenced spec certifies with the unchanged judge'
seq: 881
status: done
priority: p1
labels:
    - shapeware
created: 2026-11-29T10:12:14.798416Z
assignee: claude-fable5.2
sprint: 754
sprint_id: 3eb18571-f8ea-5e1d-9113-328c469005cf
sprint_title: 'One shaping workflow: one-file apps and module-pinned sources (validation)'
closed: 2026-11-29T10:19:12.911745Z
closed_by: claude-fable5.2
---

Problem: spec §2 keeps the single .bsh as authoring only, so a new app cannot start as one file. Behaviour: a one-file hello (fences: skill as guide, dag as life, features, contract) expands to the §2 folder; expanding twice gives identical bytes. Verification: on the expansion, conform spec check is clean, dag source/build/test/run pass, conform cert --runs 3 has no noisy assertion and verdict PASS, conform mutate kills every mutant. No change to conform or the engine. Code inspected 2026-11-29: bashsharp-tour 08-text-fences, bashy examples shape-feed (--skill cut), spec Appendix A, conform 0.1.1. Plan: docs/sprint-754-master-execution-plan.md.
