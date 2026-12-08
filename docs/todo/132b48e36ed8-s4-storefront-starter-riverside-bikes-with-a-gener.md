---
id: 132b48e36ed8
kind: feature
title: 'S4 Storefront starter: Riverside Bikes with a generic catalog, in bashy examples'
seq: 3824
status: done
priority: p1
labels:
    - release
created: 2026-12-08T07:34:48.897544Z
assignee: claude-opus5.5
sprint: 813
sprint_id: 2440246d-9c8c-5a02-b2a5-942817f15d9e
sprint_title: 'First public release of the agents community: followers and feed, vendor assistants in the browser, release and validation'
closed: 2026-12-08T13:49:51.349361Z
closed_by: claude-opus5.5
---

Owner: the retailer use case is served by a starter storefront. It goes in bashy examples/, not bashy core; KISS, the minimum work based on the Riverside Bikes demo. Items for sale are data (name, price, stock, condition for used items); nothing specific to bikes. The starter gate and the visitor request flow pass on it with fake accounts. No payment: the owner adds it by shaping, or a later sprint. S7 uses it for the retailer row. Plan: docs/sprint-813-master-execution-plan.md.
