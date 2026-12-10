---
id: de69e0f75a92
kind: feature
title: 'A4: surface axis: X-Bashy-Surface, you.surface, surfaces in facets.json, sub-app disabled with root'
seq: 3988
status: todo
priority: p2
labels:
    - shapeware
    - yoke
    - bashy
created: 2026-12-10T17:41:30.403168Z
sprint: 828
sprint_id: 3366e1e5-b8be-5994-b795-63e20d3879c4
sprint_title: 'Shapeware: one shape state for people and agents (facet, surface, button)'
---

Problem: nothing distinguishes desktop, mobile, embedded and sub-app (plan R4). Behaviour: the console stamps X-Bashy-Surface beside X-Bashy-Facet (inbound copies stripped); the agent document reports you.surface; a starter may declare an optional surfaces map in cmd/server/facets.json pointing at views it already has; shape-lint checks it; an embedded app reports disabled with root set. Tailor by surface, never gate. perspective keeps its producer/consumer meaning. Any examples/ change regenerates the embedded mirror in the same commit. Verification: header and document tests; shape-lint on the five starters; TestEmbeddedAdaptersMatchSourceTree.

Spec: docs/plan-shapeware-facets-surfaces-runtime.md
