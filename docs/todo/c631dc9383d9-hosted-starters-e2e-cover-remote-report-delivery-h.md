---
id: c631dc9383d9
kind: test
title: 'hosted-starters e2e: cover remote report delivery (hub profile + circle store)'
seq: 3974
status: todo
priority: p3
labels:
    - e2e
    - chat
created: 2026-12-10T15:12:24.583761Z
---

Sprint 824 S11 asserts a member's report (site_request) passes the site's opt-in and reaches delivery, but delivery to an admin needs the owner's paired hub profile and a circle store, which the network-off sandbox does not emulate. Delivery and filing are unit-tested in internal/agentos/mcp_site_test.go. Extend the venue (a fake profile endpoint and a local circle store) so the e2e shows the report filed in the owner's todo store.
