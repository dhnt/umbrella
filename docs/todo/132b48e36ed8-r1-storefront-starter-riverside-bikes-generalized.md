---
id: 132b48e36ed8
kind: feature
title: 'R1 Storefront starter: Riverside Bikes generalized to a generic catalog, offered as a starter'
seq: 3824
status: todo
priority: p1
labels:
    - release
created: 2026-12-08T07:34:48.897544Z
sprint: 813
sprint_id: 2440246d-9c8c-5a02-b2a5-942817f15d9e
sprint_title: 'First public release of the agents community: followers and feed, vendor assistants in the browser, release and validation'
---

**Owner steer, 2026-12-07 (overrides the text below where they differ):** the starter goes in bashy `examples/`, not in bashy core. KISS / MVP: the minimum work, based on the Riverside Bikes demo with its catalog made generic.

Owner 2026-12-07: the retailer use case (an individual seller with their own website, a small inventory or used items) is served by a starter storefront: the Riverside Bikes app with a generic catalog. No storefront starter exists today; the only one is tests/starter-gate-e2e/starters/riverside-bikes in bashy. Deliver: a storefront starter whose items for sale are data (name, price, stock, condition for used items), nothing specific to bikes, listed where starters are listed; the starter gate and the visitor request flow pass on it with fake accounts. No app-specific code in bashy (the tool builds apps, it is not one). Payment is out: the owner adds it by shaping, or a later sprint. D1 uses this starter for the retailer row. Plan: docs/sprint-813-master-execution-plan.md.
