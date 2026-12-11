---
id: edf6b8cfc0ca
kind: bug
title: 'Site MCP: an approve-scoped member''s assistant can activate a candidate with no confirmation by a person'
seq: 4065
status: todo
priority: p1
labels:
    - shaping
    - consent
created: 2026-12-11T06:50:34.310789Z
---

Found by the Sprint 837 inspection for b4ca2011, 2026-12-10 (read at source, not run). On an app's site MCP, shape_approve from a member who holds approve scope activates the candidate directly (bashy internal/agentos/mcp_site.go, the approve handler; scope check in allowShape). Nothing shows the change to the person or binds the approval to what was shown. Owner rule: consent stays with the person; approval is shown to and confirmed by a person through the approval chain. Expected: the member's approve returns a gated answer bound to the candidate digest and is settled by that person's confirmation (or by an agent in their chain of command that holds a recorded delegation), the same way owner approval is delegated in the starter gate. Confirm by a test before fixing; the working styles where everyone who shapes also approves (friends, classmates) rely on this path.
