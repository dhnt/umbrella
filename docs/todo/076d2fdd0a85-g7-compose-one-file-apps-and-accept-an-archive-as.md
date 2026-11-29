---
id: 076d2fdd0a85
kind: spike
title: 'G7: compose one-file apps and accept an archive as a container'
seq: 891
status: todo
priority: p3
labels:
    - shapeware
created: 2026-11-29T10:22:45.512722Z
---

Problem: spec 2a records composition (an app made of one-file sub-apps) and an archive of the expanded folder as sizes of the same spec; neither was exercised. Behaviour: a spike that composes two one-file apps under one parent and judges an archive pinned by sha256. Verification: each sub-app and the parent pass their own contracts; findings written to the spec. Operator wants one-file apps for composability (2026-11-29). Source: docs/sprint-754-report.md, gaps found.
