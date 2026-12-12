---
id: 67c658ff67b0
kind: feature
title: 'bashy''s own src trees as shaping targets: shape_wish and the shape_* MCP tools take src/bashy, src/yoke etc.'
seq: 4137
status: todo
priority: p1
labels:
    - shapeware
    - vendor-assistants
created: 2026-12-12T04:34:33.368114Z
sprint: 846
sprint_id: 6d737219-a3f7-577c-9839-959ae3e1f27b
sprint_title: 'Shape bashy from vendor assistants: validate the route from Duet, Dots and Spark and add the missing pieces'
---

Plan gap 1 (docs/plan-shape-bashy-from-vendor-assistants.md). Verify at source first: which targets shape_wish and the other shape_* tools accept today. Then let them address a bashy src tree by name (or register bashy's repos as shapeable targets), reusing the src mechanism (branch, local src pr --test). No new verb. Acceptance on the gate host with a fake vendor client: shape_wish on src/yoke produces a topic branch and a local src pr with the repo's gates.
