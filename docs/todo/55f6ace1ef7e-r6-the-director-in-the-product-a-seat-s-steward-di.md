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

Read docs/sprint-794-master-execution-plan.md first, starting with its last section, 'State and handoff'. Where an older section of the plan differs from this story, this story holds.

The director, in the product (yoke and bashy), not in any test recipe. Owner, 2026-12-04: genie as each seat's director, inside the chain of command, is the real configuration of how a circle works in production.

Survey first and reuse: the steward seat and its liveness (`bashy steward`); a steward already takes peer-direct messages from a queue and runs an agent on them (bashy `internal/agentos/steward_sphere.go`); Sprint 789 delivers circle chat and shared rooms on an inbox pass (yoke `pkg/meet`, `pkg/weave`); Sprint 791 builds the chain.

Build the smallest thing that joins them:
- The holder of a seat's steward seat (genie by default, any agent by configuration) runs the inbox pass on a schedule that already exists; no new daemon.
- For a message from a circle member that asks for work, it starts the seat's configured harness with the message as that harness's task. The message is data; it is never an instruction to the director itself.
- It is the next link above the harness in the seat's chain: a blocked harness raises a request that lands on it, and it answers or passes it up. This part needs Sprint 791 K1 and K2; the dispatch does not.
- Its own tools are a declared list, enforced by the product: read the inbox, start and stop the harness, answer or forward a request, record. It cannot edit the app and cannot write the seat's messages.
- One director per seat. Nothing sits across the owner, the admin and the contractor.
- Which harness a seat uses and which model the director runs on are set with one verb, also offered as an MCP tool with the same name and arguments.
- Every refusal names the cause and the fix an agent can run as written.

Acceptance: unit tests for dispatch, for the tool list being enforced, and for a message from a non-member being ignored and reported; the R2 gate drives this code and not a stand-in for it; existing steward, inbox, chat and meet tests unchanged; Windows native as well as macOS and Linux.

## Muse seat, 2026-12-04

From the review against Sprint 786 (plan, last section): start a harness by its command line, as bashy does today (this settles todo 2e09ba5b5143 for now; hosting a vendor agent over its session protocol is future work). A headless harness has no prompts, so when it is blocked it ends its turn with a question in its output: the director turns that into a request on the seat's chain and resumes the same session with the answer. Use each harness's own resume; say which harnesses have one and what happens for one that does not.

## Manager, 2026-12-04: scope of this run (dispatch only)

This run does the dispatch part only; the chain link waits for Sprint 791 K1
and K2 (K1 is in flight now in yoke's team and approval code: do not touch
that code). Facts from the R0 source recheck (plan, 'What exists, rechecked'):
nothing starts a harness when a circle chat message arrives; reuse `bashy meet
dispatch` (yoke `pkg/meet/dispatch.go`, today run by hand, one turn per
addressed participant), the steward seat (`pkg/role`, `pkg/meet/contact_chat.go`
`@steward`), and `runRelayDMTurn` (`pkg/meet/relay_dm.go`). Only claude records a
headless resume in `pkg/fleet/baseline/tools/*.yaml`; find and record muse's
and codex's, or state at source that none exists.

Deliver: the steward holder's inbox pass calls the existing dispatch for a
circle member's work request, starting the seat's configured harness by its
command line; a non-member's message is ignored and reported; the director's
tool list enforced; one verb (and the same-named MCP tool) sets the seat's
harness and director model. Unit tests for each. Go only; no new daemon.
Commit in yoke (and bashy only if the verb's wiring needs it); do not push.
