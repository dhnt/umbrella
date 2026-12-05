---
id: b5ea82f8839d
kind: feature
title: 'K2: Route requests along the chain'
seq: 3598
status: todo
priority: p1
created: 2026-12-04T20:34:27.415215Z
sprint: 791
sprint_id: cf52e05a-7f96-5129-b0b6-75ef7318472f
sprint_title: 'Team: a codified chain of command (bashy team)'
---

bashy approve request takes the chain route: start at the caller's parent, land on the first live link whose decides covers the request, skip vacant or lapsed seats and record the skip, send non-delegable tags to the final stop. Acceptance: a request from a custom role lands on its parent; with the conductor seat lapsed it lands on the steward; a deploy tag reaches the person; the existing single delegation still answers at the steward link; the reply names who has the request and tells the caller to continue or wait. Depends on K1. Section 2 of the design. See docs/design-team-chain-of-command.md.

## Pre-start notes, 2026-12-04

From Sprint 794: a vendor harness started by a seat's steward (the director) is not in a sprint and holds no role, so by the rule above its request starts at the steward. Keep that, and add it to the acceptance: a request raised by a process the steward started lands on the steward link. Built to run unattended (owner, 2026-12-04): in a sandbox with a fake user, an agent holding the assistant seat answers for the person, including a tag only the person answers when the fake user's configuration allows it, and the record says an agent answered for the person; with no such allowance the request reaches the fake user's notify route. The reply to the caller names who has the request and the exact command to wait or continue.
