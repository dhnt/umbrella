---
id: 8731154cd397
kind: task
title: 'G5: one build route for a module version that has replace lines'
seq: 889
status: todo
priority: p2
labels:
    - shapeware
created: 2026-11-29T10:22:44.942084Z
sprint: 755
sprint_id: 4a008321-1ca1-5ce4-b299-0608da5c4da1
sprint_title: 'One shaping workflow: close the seven gaps from Sprint 754'
---

Problem: go install PKG@VERSION is refused for bashy, outpost and bashsharp because their go.mod has replace lines; the working route (go mod download, then GOWORK=off go build in the module directory) is hand-written per surface. Behaviour: the lifted-surface source and build steps offer the module-version route as a reusable snippet beside the clone route. Verification: the bsh-run case from Sprint 754 passes its contract using the shared steps on a gate lane. Source: docs/sprint-754-report.md, gaps found.
