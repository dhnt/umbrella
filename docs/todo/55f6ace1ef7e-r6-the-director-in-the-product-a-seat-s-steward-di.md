---
id: 55f6ace1ef7e
kind: feature
title: 'R6: The director in the product: a seat''s steward dispatches circle messages to its harness'
seq: 3631
status: todo
priority: p1
labels:
    - showcase
created: 2026-12-05T02:06:22.204844Z
sprint: 794
sprint_id: c6c603c6-6f3e-5660-9443-ccf80abfb72e
sprint_title: 'Riverside Bikes: shaping with three real agents from public specs, and a genie-driven workflow gate'
---

See docs/sprint-794-master-execution-plan.md; read it whole first, the closing sections hold. Owner, 2026-12-04: genie as the director of each seat, inside the chain of command, is the real configuration for how a circle works in production, not a test arrangement. So it is built in the product (yoke, bashy), not in the Riverside Bikes recipe. Survey first, and reuse: the steward seat and its liveness exist (bashy steward); a steward already takes peer-direct messages from a queue and runs an agent on them (bashy internal/agentos steward_sphere.go); Sprint 789 delivers circle chat and shared rooms on an inbox pass; Sprint 791 builds the chain. Build the smallest thing that joins them: the holder of a seat's steward seat (genie by default, any agent by configuration) runs the inbox pass on a schedule that already exists, and for a message from a circle member that asks for work it starts the seat's configured harness with the message as its task, as data and never as an instruction to itself; a blocked harness raises a request that lands on the steward link; the steward's own tools are a declared list (read the inbox, start and stop the harness, answer or forward a request, record) and it cannot edit the app or author the seat's messages. Which harness a seat uses and which model the steward runs on are configuration a person or an agent sets with one verb, also offered as an MCP tool. Every refusal names the cause and the fix. Acceptance: unit tests for dispatch, for the tool list being enforced, and for a message from a non-member being ignored and reported; the R2 gate drives this code, not a test double of it; existing steward, inbox, chat and meet tests unchanged. Depends on Sprint 791 for the chain link; the dispatch itself does not.
