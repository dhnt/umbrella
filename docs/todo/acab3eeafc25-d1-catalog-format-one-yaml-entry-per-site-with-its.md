---
id: acab3eeafc25
kind: feature
title: 'D1: catalog format: one YAML entry per site with its example shapes, facets and surfaces'
seq: 4004
status: todo
priority: p2
labels:
    - shapeware
    - catalog
    - bashy
created: 2026-12-10T17:50:53.738386Z
sprint: 831
sprint_id: a8460ab9-1c73-5161-9b22-e4d5bf7cf4c7
sprint_title: 'Shapeware: a catalog of example shapes for well-known sites'
---

Behaviour: data in YAML, shipped under bashy examples/ (regenerate the embedded mirror in the same commit). An entry names the site by origin globs (the existing browser-match matching in yoke/cmds/browser/siteskills.go), a category, one or more example shapes in dhnt.site-shape/v1 (Sprint 829 B3), the surfaces each shape suits (desktop, mobile, embedded card, companion view), the facet it applies to (visitor, personal), the date and browser it was last checked on, and a one-line statement of what it changes. A lint refuses script, remote references and anything outside the declarative format. The axis is named surface (owner decision 2026-12-10). Verification: lint passes on a sample entry and refuses a script-bearing one. Depends on Sprint 829 B3.

Spec: docs/plan-shapeware-facets-surfaces-runtime.md (Sprint D)
