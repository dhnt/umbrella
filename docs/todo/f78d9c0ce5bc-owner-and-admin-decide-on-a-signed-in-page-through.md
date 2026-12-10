---
id: f78d9c0ce5bc
kind: feature
title: 'Owner and admin decide on a signed-in page through the outpost, never at a terminal: delegation, seat confirmation, approvals'
seq: 3703
status: wontfix
priority: p0
labels:
    - approval
    - showcase
    - onboarding
created: 2026-12-05T17:30:04.297391Z
sprint: 797
sprint_id: 455dfa19-e0e1-5945-8e7b-2457d28f106d
sprint_title: Shape button, decision page and Riverside Bikes live tests (moved out of Sprint 795)
closed: 2026-12-10T16:46:47.194874Z
---

Owner, 2026-12-05: a business owner or an admin must not be expected to run a terminal command. Automate the approval steps with bashy form, through the outpost where needed.

Gap, read at source on 2026-12-05: the human-only guards (approve delegate, steward authorize for a seat claim or takeover, team assign assistant, approve --override) recognise a person only as a command at a terminal that carries no agent identity. bashy form exists and can be published on the paired outpost, but no form answer reaches these guards. This breaks the workspace rule that a human-only guard needs an approval path.

Asked: one decision page per person, served through the outpost and signed in with the person's account. It states in plain words what is asked (who answers on whose behalf, for what, for how long) and offers Approve or Decline. The person is recognised by the signed-in session. The same page serves the delegation, a seat confirmation and any request that reaches the person through the chain. The terminal command stays as the second way in. Every error names the cause and the fix. Tested in a sandbox with a fake signed-in person; an agent with no session must be refused.

Constraints: this is approval and identity code. It depends on the owner's open decision on how a person is recognised (private follow-up on identity), and needs an independent read before any release. Reuse bashy form, the outpost publish path and the approval queue; no new surface.

Related: todo 507ce19c (seat-claim confirmation path), todo d42aa8d5 (the demo video must not show an owner at a terminal; redo only after this lands), Sprint 794 real tests (run with terminal setup, stated as a gap in the evidence), Sprint 795.

## Design agreed with the owner, 2026-12-05

Read at source first: the board's "Needs you" section already lets a signed-in owner answer a request with buttons, on the host and through the outpost (yoke `pkg/webconsole`, `handleNeedAnswer`, `boardAnswerer`). A person is recognised as the host owner's signed-in session or as a caller the outpost signed as owner; a paired device and an unsigned loopback call are refused. The gap is only that the setup steps are terminal commands and never become requests.

Design: a setup step becomes a request. An agent proposes; the person presses Approve or Decline on the board; the server applies exactly the stored proposal.

- Delegation: the proposal shows who answers on whose behalf, for what kinds, what it never covers, and when it ends. Approval applies that record. A "Standing permissions" row shows the active delegation with Revoke.
- Seat confirmation and the assistant seat: the same; approval mints a single-use, short-lived confirmation bound to one agent, one seat and one action.

Rules: setup requests have their own kind that no delegate can answer and no risk allowance unlocks; nothing but allow or deny is taken from the browser; every decision is recorded as made by the person on the board with what was shown; at most one open proposal per kind; the terminal commands stay as the second way in.

Stories: (1) the non-delegable setup request kind and apply-on-approve for the delegation; (2) the same for the seat confirmation and the assistant seat; (3) the board card, the standing-permissions row, and a sandbox test where a fake signed-in owner approves and an agent with no session is refused.

Not settled: a notice to the person that a request waits; the first sign-in on a new host without a terminal. Needs an independent read before any release.
