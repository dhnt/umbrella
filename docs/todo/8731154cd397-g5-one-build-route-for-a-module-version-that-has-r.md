---
id: 8731154cd397
kind: task
title: 'G5: one build route for a module version that has replace lines'
seq: 889
status: wontfix
priority: p2
labels:
    - shapeware
created: 2026-11-29T10:22:44.942084Z
sprint: 757
sprint_id: 3b19c509-5667-5d5b-9128-8d5b5683cc72
sprint_title: bashy dogfood fixes and one shaping workflow (consolidates 748, 751, 753, 755)
closed: 2026-12-04T07:11:19.724044Z
---

Problem: go install PKG@VERSION is refused for bashy, outpost and bashsharp because their go.mod has replace lines; the working route (go mod download, then GOWORK=off go build in the module directory) is hand-written per surface. Behaviour: the lifted-surface source and build steps offer the module-version route as a reusable snippet beside the clone route. Verification: the bsh-run case from Sprint 754 passes its contract using the shared steps on a gate lane. Source: docs/sprint-754-report.md, gaps found.

## Sprint 757 outcome

The operator closed Sprint 757 after accepting the six P1 deliveries. This remaining P2/P3 story is closed as wontfix by the operator's scope decision. No implementation or delivery was accepted for this story.
