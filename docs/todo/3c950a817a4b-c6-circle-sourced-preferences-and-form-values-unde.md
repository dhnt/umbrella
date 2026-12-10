---
id: 3c950a817a4b
kind: feature
title: 'C6: circle-sourced preferences and form values under scope rules'
seq: 4002
status: todo
priority: p2
labels:
    - shapeware
    - yoke
    - extension
    - circle
created: 2026-12-10T17:46:38.143891Z
sprint: 830
sprint_id: c49628ac-e12a-5be4-8f0f-4153bb79def4
sprint_title: 'Shapeware: the personal layer (preferences, visit memory, form values)'
---

Problem: the personal layer (C1, C3) draws only on the person's own data; a household address or a team's preferred summary form lives with the circle. Behaviour: (1) a preference set (C1) can be offered to a circle and adopted by a member, same path and copy semantics as Sprint 829 B7; (2) the form sheet (C3) also offers values the person is entitled to through a circle, read from the existing per-circle profile cards (bashy profile card, --circle / --group) and visible only as the card's visibility and the contacts scope rules allow; each value in the sheet names its source (own or which circle). The circle is the hard boundary: a value never flows from one circle to another, and auto-fill (C4) never uses circle-sourced values without its own grant. Passwords, codes and payment details are never offered. Visit memory (C2) is never shared. Verification: two-owner sandbox test: a household circle card supplies an address to a member's sheet with its source shown; a non-member's sheet does not show it; a deny rule hides it; a value from circle X is not offered on a sheet scoped to circle Y. Depends on C1, C3 and Sprint 829 B7.

Spec: docs/plan-shapeware-facets-surfaces-runtime.md (R7, differentiator 2: the dhnt circle)
