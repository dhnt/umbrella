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

Read docs/sprint-794-master-execution-plan.md first, starting with its last section, 'State and handoff'. Where an older section of the plan differs from this story, this story holds.

The gate lane: one deterministic gate in bashy `tests/`, composed from `tests/circle-chat-e2e` (two owners, circle Git storage, fake control plane, native and container targets) and `tests/group-shaping-e2e` (wish, verify, preview, approve). No second harness, no new Python.

- In each seat genie is the director (R6, the product code, configured with its own verb) on a controlled model: the in-process model server pattern of bashy `internal/agentos/genie_apps_e2e_test.go`.
- The seat's harness is a stand-in with fixed edits, as the group-shaping gate uses. This lane tests the director, the conversation, the storage, the approvals and the shaping steps, not an agent's skill.
- Flow: the contractor seat has the app from the R1 specs; the admin asks for the change with `bashy chat`; the contractor's director starts its harness; the change is verified and previewed; the owner approves; a shared `bashy meet` room carries the discussion; conform judges the result.
- Tools are the ones bashy provisions, never a bare name from PATH; native owners share the host's provisioned tool cache (both learned in Sprint 789).

Acceptance: passes natively on Windows, macOS and Linux and in containers on Linux, in minutes, with no account; nothing waits for a person, each question goes through the approval path and is answered by an agent for the owner; the director is shown to use only its allowed tools; one negative case shows the gate fails when a workflow step is broken; the evidence file names the commits and each case. Add when Sprint 791 lands: a blocked harness raises a request and it is answered up the chain. Depends on R1 and R6.

## Manager, 2026-12-04: the reference build exists

R1b built the app from spec v0.1: dhnt/riverside-bikes branch `runs/reference`
(92f0b06), 37/37 PASS, conform mutate 191/191. This is the contractor's
starting app for the gate lane. Run the judge from `spec/` as `dag.md test`
does. Known defect before the Windows lane: `cmd/riverside/server.go`
`serverAlive` uses `proc.Signal(syscall.Signal(0))`, which Windows does not
support, so `riverside start` cannot see a running server there. Reproduce on
the Windows host, record the root cause, fix it on `runs/reference` (a TCP dial
alone is a sufficient liveness check), and rerun the contract.
