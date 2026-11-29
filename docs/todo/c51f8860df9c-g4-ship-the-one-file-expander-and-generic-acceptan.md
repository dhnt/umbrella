---
id: c51f8860df9c
kind: feature
title: 'G4: ship the one-file expander and generic acceptance checker as bashy tooling'
seq: 888
status: todo
priority: p2
labels:
    - shapeware
created: 2026-11-29T10:22:44.652268Z
sprint: 755
sprint_id: 4a008321-1ca1-5ce4-b299-0608da5c4da1
sprint_title: 'One shaping workflow: close the seven gaps from Sprint 754'
---

Problem: shapeware-expand.bsh and the generic checks/acceptance.bsh are example files. Behaviour: one shipped entry point expands a one-file app, so conform and bashy dag can be pointed at the file. Decide with the operator whether it is a verb, a registered command or stays an example. Verification: the one-file self-test runs through the shipped entry point. Source: docs/sprint-754-report.md, gaps found.
