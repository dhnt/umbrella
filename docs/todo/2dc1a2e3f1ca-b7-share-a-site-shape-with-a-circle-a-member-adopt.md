---
id: 2dc1a2e3f1ca
kind: feature
title: 'B7: share a site shape with a circle; a member adopts it'
seq: 4001
status: todo
priority: p2
labels:
    - shapeware
    - yoke
    - extension
    - circle
created: 2026-12-10T17:46:37.574453Z
sprint: 829
sprint_id: a84d72e0-9c8f-5801-999e-0fec260e5e2d
sprint_title: 'Shapeware: the browser extension carries shaping to any site'
---

Problem: a site shape (B3) lives on one person's machine; nothing a browser's own assistant lacks is shown until a shape crosses to other people. Behaviour: the person offers a site shape for an origin to a circle or group and a member adopts it, reusing the existing offer and adopt path (bashy shape offer, bashy shape adopt) and its audience rules; nothing new is built for transport. An adopted shape is a copy the member owns: they can change or remove it, and the offerer's later edits arrive only as a new offer. Only declarative dhnt.site-shape/v1 content crosses (no script, no visit memory, no personal values). bashy shape state --url reports where an adopted shape came from. A refused offer or adopt names the cause and the next command. Verification: two-owner sandbox test: A offers a shape to a circle, B (member) adopts and the fixture site changes in B's browser; C (not a member) cannot see the offer; B removes it. An agent answers for each person. Depends on B3.

Spec: docs/plan-shapeware-facets-surfaces-runtime.md (R7, differentiator 2: the dhnt circle)
