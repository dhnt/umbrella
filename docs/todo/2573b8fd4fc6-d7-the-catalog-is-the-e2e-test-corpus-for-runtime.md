---
id: 2573b8fd4fc6
kind: test
title: 'D7: the catalog is the e2e test corpus for runtime shaping'
seq: 4010
status: todo
priority: p2
labels:
    - shapeware
    - catalog
    - e2e
    - yoke
created: 2026-12-10T17:51:24.483814Z
sprint: 831
sprint_id: a8460ab9-1c73-5161-9b22-e4d5bf7cf4c7
sprint_title: 'Shapeware: a catalog of example shapes for well-known sites'
---

Owner request 2026-12-10: the catalog serves as examples and as the e2e tests.

Behaviour: every catalog entry is also a test case. Each category gets a fixture page we own, built to the same structure as that kind of site (article, search results, product page, form, feed and so on), served locally in the sandbox; the entry's shapes are run against it by the existing extension e2e (yoke dag: chrome-ext-test, browser-regression, TestExtensionE2E). One table-driven test walks the catalog: apply each shape, assert what changed, on each declared surface (desktop width, mobile width, companion view), then remove it and assert the page is back. The same corpus drives the Sprint 829 and 830 checks: shape survives a reload, off switch, circle offer and adopt (B7), preferences (C1), the form sheet on the form fixture (C3, C6). Adding an entry without a fixture case fails the lint (D1).

Two lanes, kept apart:
- Sandbox lane (acceptance, gating): fixtures only, no network, fake accounts, agents answer for each person; finishes in minutes; gate host, Chrome and Edge, never the dev box.
- Live lane (not gating): the D5 freshness check against the real sites. A real site changing never turns the gate red; it files a todo.

No third-party page content is copied into the repository; fixtures are written by us.

Verification: the catalog walk passes on the gate host in both browsers; removing a fixture case makes the lint fail; a deliberately wrong selector in a fixture entry makes the walk fail by entry name. Depends on D1, D3 and Sprint 829.

Spec: docs/plan-shapeware-facets-surfaces-runtime.md (Sprint D)
