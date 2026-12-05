---
id: 4defad9aa29f
kind: feature
title: 'Shapeware apps: every operation over MCP as well as the CLI (rule, judge, reference app)'
seq: 3687
status: todo
priority: p1
labels:
    - shapeware
    - conform
    - mcp
created: 2026-12-05T13:11:56.565026Z
---

Owner rule restated 2026-12-05: all operations must support the CLI and MCP. Facts found the same day: the published shapeware spec asks for CLI first plus a validated page-to-CLI parity map and does not mention MCP as an app requirement; the conform judge has console (CLI) and ui (form inventory) blocks and no MCP assertion kind; the Riverside Bikes reference app (dhnt/riverside-bikes v1.0.0, v1.1.0) has no MCP surface, and its page-to-CLI parity exists by design but not as a checked parity map. To decide before any work, with a short plan since it crosses the spec, the judge and the app: (1) where MCP is met: by each app shipping its own MCP surface, or at the bashy layer, which can already offer a registered CLI to an agent as a tool (check that this works for a shaped app and whether it counts); (2) the rule's wording in the shapeware spec as a new spec version; (3) what the judge needs to check an operation over MCP; (4) the parity map as a checked artifact; (5) the reference app and its contracts brought in line, added as new versions, nothing published rewritten. Not part of Sprint 794 or 795: their contracts check operations through the CLI and record MCP as owed.
