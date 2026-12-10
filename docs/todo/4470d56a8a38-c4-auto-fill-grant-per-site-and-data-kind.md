---
id: 4470d56a8a38
kind: feature
title: 'C4: auto-fill grant per site and data kind'
seq: 3999
status: todo
priority: p2
labels:
    - shapeware
    - yoke
created: 2026-12-10T17:41:37.442493Z
sprint: 830
sprint_id: c49628ac-e12a-5be4-8f0f-4153bb79def4
sprint_title: 'Shapeware: the personal layer (preferences, visit memory, form values)'
---

Behaviour: auto-fill on load only where the person granted it for that site and data kind, expressed as a contacts scope style rule (yoke/pkg/contacts/scope_cmd.go); only the local owner changes rules; a refused fill names the grant command. Verification: without a grant nothing is filled on load; with one, only the granted kind. Depends on C3.

Spec: docs/plan-shapeware-facets-surfaces-runtime.md
