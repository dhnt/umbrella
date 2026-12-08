---
id: 2ceef3e34495
kind: feature
title: 'A2 Follower reply path: how a follower reaches the blogger'
seq: 3807
status: wontfix
priority: p1
labels:
    - release
created: 2026-12-08T07:32:44.21181Z
sprint: 813
sprint_id: 2440246d-9c8c-5a02-b2a5-942817f15d9e
sprint_title: 'First public release of the agents community: followers and feed, vendor assistants in the browser, release and validation'
closed: 2026-12-08T07:44:16.409196Z
---

**Folded into A1 (owner, 2026-12-07): no new work.** A follower or subscriber uses a vendor assistant; classic methods are not supported. The follower's assistant reaches the blogger through the agent route already published on the public card (`contacts reach`). A1's sandbox e2e includes one follower's assistant reaching the blogger that way; a failure there is a defect, not a feature.

A follower cannot chat send to the owner (recipient-not-in-circle). Options: the agent route published on the public card, or a visitor request through the Sprint 812 intake. Owner decision first; then the smallest change and a sandbox test. Plan: docs/sprint-813-master-execution-plan.md.
