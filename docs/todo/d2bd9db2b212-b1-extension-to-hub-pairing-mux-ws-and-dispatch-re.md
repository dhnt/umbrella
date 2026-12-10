---
id: d2bd9db2b212
kind: feature
title: 'B1: extension to hub pairing; /mux, /ws and /dispatch require it'
seq: 3990
status: todo
priority: p2
labels:
    - shapeware
    - yoke
    - security
    - extension
created: 2026-12-10T17:41:31.93444Z
sprint: 829
sprint_id: a84d72e0-9c8f-5801-999e-0fec260e5e2d
sprint_title: 'Shapeware: the browser extension carries shaping to any site'
---

Problem: the hub's sockets and /dispatch are unauthenticated on loopback; that must close before the hub serves stored shapes or personal data (plan R5). Behaviour: a pairing secret established once between the extension and the local hub, required on /mux, /ws and /dispatch; CLI callers use the existing 0600 token file pattern (gate.go). A refused call names the fix command. Verification: hub tests for accepted and refused dials; an old extension gets an error that says how to update.

Spec: docs/plan-shapeware-facets-surfaces-runtime.md
