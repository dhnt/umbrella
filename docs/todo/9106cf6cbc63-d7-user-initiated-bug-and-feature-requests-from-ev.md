---
id: 9106cf6cbc63
kind: feature
title: 'D7 User-initiated bug and feature requests from every tier, public visitors included: site_request files into the owner''s queue (fenced, rate-limited, opt-in); shape_wish, Genie and bashy feedback request feed the same queue; proof row: a visitor asks Riverside Bikes for Saturday hours'
seq: 3805
status: todo
priority: p1
created: 2026-12-08T06:22:13.180105Z
sprint: 812
sprint_id: a19a788d-766f-5484-a02a-6c3d363a4f5a
sprint_title: 'Auto defect fixing and shaping from real use: dhnt''s own client and hub feed the field loop'
---

Plan: docs/sprint-812-master-execution-plan.md, story D7. Today site_request (bashy internal/agentos/mcp_site.go) only sends one room message to the first admin. Add a request kind (bug or feature) and file it into the D6 queue as fenced, untrusted text, besides the message. Proof with fakes in agent-bench's visitor-aoc row: the visitor's Saturday-hours request is queued, triaged, shaped and verified.

## Redesigned 2026-12-07 (owner: use chain-of-command escalation and delegation)

A visitor bug or feature request becomes a queued item and a chain request to admin:autofix; it no longer only messages the first admin. A plain question keeps today's message. See the plan, D7.
