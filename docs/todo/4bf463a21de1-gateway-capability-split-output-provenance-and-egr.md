---
id: 4bf463a21de1
kind: spike
title: Gateway capability split, output provenance and egress policy (design first)
seq: 3966
status: todo
priority: p1
labels:
    - security
    - mcp
created: 2026-12-10T15:12:05.15574Z
---

From the S10 evaluation, section 2: bashy holds local data and secrets, untrusted tool and third-party output, and outbound channels in one process (the lethal trifecta). Design, before any code: a session that read untrusted content gets no egress and no secrets without a person's approval; third-party tool output is marked as untrusted data (provenance/taint) and kept out of the instruction stream; registered commands carry egress allowlists. Sources: CaMeL, Rule of Two, OWASP MCP03/ASI. Needs an owner decision before implementation.
