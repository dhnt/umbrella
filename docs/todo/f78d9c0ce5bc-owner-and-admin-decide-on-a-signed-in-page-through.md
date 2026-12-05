---
id: f78d9c0ce5bc
kind: feature
title: 'Owner and admin decide on a signed-in page through the outpost, never at a terminal: delegation, seat confirmation, approvals'
seq: 3703
status: todo
priority: p0
labels:
    - approval
    - showcase
    - onboarding
created: 2026-12-05T17:30:04.297391Z
---

Owner, 2026-12-05: a business owner or an admin must not be expected to run a terminal command. Automate the approval steps with bashy form, through the outpost where needed.

Gap, read at source on 2026-12-05: the human-only guards (approve delegate, steward authorize for a seat claim or takeover, team assign assistant, approve --override) recognise a person only as a command at a terminal that carries no agent identity. bashy form exists and can be published on the paired outpost, but no form answer reaches these guards. This breaks the workspace rule that a human-only guard needs an approval path.

Asked: one decision page per person, served through the outpost and signed in with the person's account. It states in plain words what is asked (who answers on whose behalf, for what, for how long) and offers Approve or Decline. The person is recognised by the signed-in session. The same page serves the delegation, a seat confirmation and any request that reaches the person through the chain. The terminal command stays as the second way in. Every error names the cause and the fix. Tested in a sandbox with a fake signed-in person; an agent with no session must be refused.

Constraints: this is approval and identity code. It depends on the owner's open decision on how a person is recognised (private follow-up on identity), and needs an independent read before any release. Reuse bashy form, the outpost publish path and the approval queue; no new surface.

Related: todo 507ce19c (seat-claim confirmation path), todo d42aa8d5 (the demo video must not show an owner at a terminal; redo only after this lands), Sprint 794 real tests (run with terminal setup, stated as a gap in the evidence), Sprint 795.
