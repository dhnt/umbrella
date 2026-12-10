---
id: 6f9674e2aa8f
kind: feature
title: 'B3: dhnt.site-shape/v1: local store by origin, applied with insertCSS, bashy browser verbs'
seq: 3992
status: todo
priority: p2
labels:
    - shapeware
    - yoke
    - extension
created: 2026-12-10T17:41:33.247542Z
sprint: 829
sprint_id: a84d72e0-9c8f-5801-999e-0fec260e5e2d
sprint_title: 'Shapeware: the browser extension carries shaping to any site'
---

Behaviour: a declarative site shape (CSS, hide, reorder, text size, companion view reference) stored by the hub on the person's machine, keyed by origin, reapplied on each visit after the page settles; verbs to list, show, set and remove with --json; bashy shape state --url reports carrier extension, facet visitor, state personal. Verification: a shape survives a reload and is gone after remove; store and verb tests. Depends on B1, B2.

Spec: docs/plan-shapeware-facets-surfaces-runtime.md
