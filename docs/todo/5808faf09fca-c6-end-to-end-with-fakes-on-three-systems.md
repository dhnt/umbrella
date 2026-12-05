---
id: 5808faf09fca
kind: test
title: 'C6: End to end with fakes on three systems'
seq: 3587
status: done
priority: p1
labels:
    - comms
reporter: claude-fable5.2
created: 2026-12-04T18:04:06.982013Z
assignee: claude-fable5.2
sprint: 789
sprint_id: df772eb5-2f82-5608-92a6-4361f87feaaa
sprint_title: 'bashy chat and meet: one conversation path (room first, one resolver, one inbox)'
closed: 2026-12-05T01:17:48.853471Z
closed_by: claude-fable5.2
---

With a fake hub and two sandbox owners on Windows, macOS and Linux: owner A's agent sends with bashy chat; owner B's steward reads it once in bashy inbox and replies; a non-member is refused; a retry is not a second message; a non-owner asking for a launcher operation is refused. Also the cross-host checks left open on todo 48526f24b3f2: mail to name@host, and a shared-room post seen on the second host. Minutes, no live account. Depends on C1 to C4. Host: the gate host.

## Triage, 2026-12-04

Split with Sprint 788 T8 so nothing is asserted twice. T8 owns access: non-member refused, member read and change, launcher operation refused, using the room tool as its example. This story owns delivery: recorded once in the room, read once in the inbox, reply, retry not a second message, and the cross-host checks from todo 48526f24b3f2. Run with the Sprint 788 gate switch on, after T8.

## Rescope, 2026-12-04 (second)

Owner decisions the same day change the fixture, not what is asserted. The two sandbox owners share one throwaway local Git repository as hub storage; no fake relay is needed for chat and no live account is used. Add one case: with no hub storage configured, a cross-outpost send is refused with one next step and nothing is sent. Depends on C1 to C4 and on Sprint 788 T8.

Owner note, 2026-12-04: assert the loud failures and their repair. An invalid recipient and missing hub storage each exit non-zero with their cause code and nothing sent; the fake user's agent runs the named skill-script and the same send then succeeds.

## Owner decisions, 2026-12-04: two owners are in; three vendors in a sandbox

Read the plan's closing sections first; a circle shares all its messages in this sprint, so drop any "outside the group cannot read" line.
- Two-owner intake is go on today's guards, so the two-owner case is asserted here and does not wait for Sprint 788 T8.
- Fixture: sandboxed hosts each with its own bashy home, a fake hub, fake accounts for two owners in one circle, a bare Git repository as the circle's storage. No real account, no release, nothing installed on a working outpost.
- Cases: owner A's agent sends with `bashy chat`, owner B's agent reads it once in `bashy inbox` and replies; a shared `bashy meet` room post is seen once on each other host; a retry is not a second message; an invalid recipient and missing storage each exit non-zero with the cause code, the agent runs the named repair tool, and the same send then succeeds; a file from a sender not seated in the room is refused.
- Last case, the three-vendor smoke: on three hosts a different vendor's coding agent is the fake user (one each from three vendors); each is told to send, post in one shared room, and read its inbox; the run asserts what the others received. A vendor whose probe fails is reported and replaced by another binding, never skipped silently.
- Not claimed by this story: the real provider's sign-in, invitations and forced-push protection; the real hub handing a circle card to members.

Owner, 2026-12-04: no check against a real provider for now. The whole run is unattended through the chain of command: wherever a tool in this sprint would ask a person (a credential for the storage, a go to invite a contact), an agent in the chain answers on the person's behalf with fake values, and the run asserts that the question was asked through the approval path and answered there. A case that can only finish with a person present is a defect in the story that built it.
