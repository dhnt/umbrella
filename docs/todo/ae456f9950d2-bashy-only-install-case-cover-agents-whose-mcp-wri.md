---
id: ae456f9950d2
kind: test
title: 'Bashy-only install case: cover agents whose MCP writer calls the agent''s own executable (stub executable fixture)'
seq: 3569
status: wontfix
priority: p3
created: 2026-12-04T14:48:34.309306Z
closed: 2026-12-04T19:04:59.376616Z
---

Sprint 785 R4 (bashy efb22efc) logs and does not run agents whose MCP part is registered through the agent's own CLI, or whose shell part changes the login shell; that leaves out the two default pilots. A recording stub on PATH would cover them. The live pilot (R6) covers the terminal agent for real meanwhile.

## Triage, 2026-12-04

Closed as a duplicate, not as fixed: folded into Sprint 787 story G0 (cfe46ce6), part 3.
