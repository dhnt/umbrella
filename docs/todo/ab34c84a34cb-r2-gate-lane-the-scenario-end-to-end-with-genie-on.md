---
id: ab34c84a34cb
kind: test
title: 'R2: Gate lane: the scenario end to end with genie on a controlled model'
seq: 3627
status: todo
priority: p1
labels:
    - showcase
created: 2026-12-05T01:47:50.164625Z
sprint: 794
sprint_id: c6c603c6-6f3e-5660-9443-ccf80abfb72e
sprint_title: 'Riverside Bikes: shaping with three real agents from public specs, and a genie-driven workflow gate'
---

See docs/sprint-794-master-execution-plan.md; read it whole first. One deterministic gate in bashy tests, composed from tests/circle-chat-e2e (two owners, circle Git storage, fake control plane) and tests/group-shaping-e2e (wish, verify, preview, approve) with no second harness. Genie plays all three seats against the in-process controlled model server pattern used by internal/agentos genie_apps_e2e_test.go. Flow: the contractor seat builds the app from the R1 specs; the admin asks for a change with bashy chat; the contractor shapes it; the owner approves; a shared bashy meet room carries the discussion; conform judges the result. Use the tools bashy provisions, never a bare go or git from PATH. Acceptance: passes natively on Windows, macOS and Linux and in containers on Linux, in minutes, with no account; nothing waits for a person, questions are answered through the approval path by an agent for the owner; one negative case shows the gate fails when a workflow step is broken; evidence JSON names the commits and each case. Depends on R1.

## Genie as the director, 2026-12-04

Owner direction, 2026-12-04 (plan, last section): genie is the director. In each seat genie holds the steward seat on the controlled model: it reads the inbox, starts the seat's harness with the message as its task, and is the next link above it in the chain. The seat's harness here is a stand-in with fixed edits, as tests/group-shaping-e2e uses, so this gate tests the director, the chain and the workflow. Assert that the director only uses its allowed tools (read inbox, start and stop the harness, answer or forward a request, record) and never edits the app. Add when Sprint 791 lands: a blocked harness raises a request and it is answered up the chain.
