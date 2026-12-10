---
id: "728409455e18"
kind: feature
title: 'C2: visit memory for sites the person turns on'
seq: 3997
status: todo
priority: p2
labels:
    - shapeware
    - yoke
    - extension
created: 2026-12-10T17:41:36.247939Z
sprint: 830
sprint_id: c49628ac-e12a-5be4-8f0f-4153bb79def4
sprint_title: 'Shapeware: the personal layer (preferences, visit memory, form values)'
---

Behaviour: off by default (owner decision 2026-12-10). For a turned-on site, visits (what was seen and done) are written to the existing kb and OTel stores on the person's machine; verbs to read and to forget, with --json. Never on sign-in, consent or payment pages. Verification: memory is empty for a site not turned on; forget removes it; an agent reads the last visit.

Spec: docs/plan-shapeware-facets-surfaces-runtime.md
