---
id: b6b4839828ef
kind: question
title: 'G6: candidates across repositories (spec 4.3c pin lines)'
seq: 890
status: todo
priority: p2
labels:
    - shapeware
created: 2026-11-29T10:22:45.230312Z
sprint: 757
sprint_id: 3b19c509-5667-5d5b-9128-8d5b5683cc72
sprint_title: bashy dogfood fixes and one shaping workflow (consolidates 748, 751, 753, 755)
---

Problem: a module copy has no git history, and a change that edits two repositories reaches the surface only as moved pin lines; spec 4.3c is proposed, unimplemented, with four open owner questions. Behaviour: the operator answers the four questions; then candidate.bsh reads candidate-pins. Verification: owner answers recorded in the spec; a pin-only candidate graded on one surface. Do not implement before the answers. Source: docs/sprint-754-report.md, gaps found.
