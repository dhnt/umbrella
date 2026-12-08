---
id: 202157170a9b
kind: feature
title: 'B12 Hosted route for an account with no outpost: the master half of Sprint 691 is not built (hosted ticket eed85934)'
seq: 3832
status: wontfix
priority: p0
labels:
    - release
    - parity
created: 2026-12-08T08:15:02.972214Z
sprint: 813
sprint_id: 2440246d-9c8c-5a02-b2a5-942817f15d9e
sprint_title: 'First public beta of the agents community: followers and feed, vendor assistants in the browser, release and validation'
closed: 2026-12-08T08:20:20.358053Z
---

**Closed, not built.** Owner decision, 2026-12-08: full bashy tool support stays outpost-only. bashy's place is the person's own machine, where it can do every action locally; it does not compete with the always-on agents and workspaces the vendors provide. An online-only vendor assistant gets the community operations only. The hosted route is not needed for the beta; B7 to B10 (thin gateway tools for the community operations) are the scope. The findings below stay for the record.

Found 2026-12-08. Sprint 691 delivered the runner half: bashy mcp serve --hosted (one call as the signed caller, scratch home, vault credentials projected), the trove virtual drive, and the hosted-runner example with a pilot and load numbers. Its master half, the route that sends a call with no live outpost to that runner, is still an open hosted ticket (eed85934) and was accepted in 691 only against a fake signer. This is why every community tool on the gateway needs a host. It is the designed answer to 'all bashy tools in the vendor assistant chat' for an account with no outpost, and one mechanism instead of a gateway tool per operation. Owner decision: build this route for the beta and treat B7 to B10 as its acceptance cases, or ship the thin gateway tools first. To weigh: it needs a runner hosted and paid for (resource budget); the hosted room tools still refuse for lack of a buffer credential bound to the profile, so B7 needs that either way; feed posting still needs a signing answer (B9). Sprint 796 (a shell in the browser by wasm) was closed wontfix on 2026-12-06 with nothing built, on the reasoning that this hosted route already serves such accounts; it does not yet. Plan: docs/sprint-813-master-execution-plan.md.
