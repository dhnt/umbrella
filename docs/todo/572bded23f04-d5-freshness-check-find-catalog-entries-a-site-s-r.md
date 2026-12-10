---
id: 572bded23f04
kind: feature
title: 'D5: freshness check: find catalog entries a site''s redesign has broken'
seq: 4008
status: todo
priority: p2
labels:
    - shapeware
    - catalog
    - bashy
created: 2026-12-10T17:50:56.210721Z
sprint: 831
sprint_id: a8460ab9-1c73-5161-9b22-e4d5bf7cf4c7
sprint_title: 'Shapeware: a catalog of example shapes for well-known sites'
---

Problem: sites change, and a stale selector makes an example do nothing or hide the wrong thing. Behaviour: a Bash# skill-script visits each entry's sample page, checks that the shape's selectors still match and the page still renders, respects the site's rate limits and robots rules, and files a todo per stale entry; a stale entry is marked and no longer offered by the button until fixed. Runs on the gate host. Verification: a fixture entry with a broken selector is reported, marked stale and not offered. Depends on D1, D3.

Spec: docs/plan-shapeware-facets-surfaces-runtime.md (Sprint D)
