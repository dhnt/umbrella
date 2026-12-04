---
id: c51f8860df9c
kind: feature
title: 'G4: ship the one-file expander and generic acceptance checker as bashy tooling'
seq: 888
status: wontfix
priority: p2
labels:
    - shapeware
created: 2026-11-29T10:22:44.652268Z
sprint: 757
sprint_id: 3b19c509-5667-5d5b-9128-8d5b5683cc72
sprint_title: bashy dogfood fixes and one shaping workflow (consolidates 748, 751, 753, 755)
closed: 2026-12-04T07:11:55.11863Z
---

Problem: shapeware-expand.bsh and the generic checks/acceptance.bsh are example files. Behaviour: one shipped entry point expands a one-file app, so conform and bashy dag can be pointed at the file. Decide with the operator whether it is a verb, a registered command or stays an example. Verification: the one-file self-test runs through the shipped entry point. Source: docs/sprint-754-report.md, gaps found.

## Sprint 757 outcome

The operator closed Sprint 757 after accepting the six P1 deliveries. This remaining P2/P3 story is closed as wontfix by the operator's scope decision. No implementation or delivery was accepted for this story.
