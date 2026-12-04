---
id: 56bb6df15f23
kind: feature
title: 'T10: bashy chat reaches people and other owners'' agents, room first'
seq: 3581
status: todo
priority: p1
labels:
    - comms
reporter: claude-fable5.2
created: 2026-12-04T18:01:30.802014Z
sprint: 788
sprint_id: cf51fc2b-8a69-58da-9778-b40c49bab622
sprint_title: 'Tool as a service: one inbound gate (relation, mode, declared arguments)'
---

Owner decision 2026-12-04: externally the names are `bashy chat` and `bashy meet`; klatch is an internal name only. `bashy chat` already means "talk to an agent", so this extends it instead of renaming anything.

What to build
- Addressing: `bashy chat send WHO TEXT`, `chat read [WHO]`, `chat list`. WHO resolves in this order: a local fleet agent (today's behavior, unchanged: launch or steer); a contact from the contact book (name, profile id or email, with the seat taken from the card: steward by default, owner when asked); otherwise refuse with one next step (`bashy contacts add`). A name that is both keeps meaning the local agent; `--contact` forces the contact.
- Room first: a message to a contact is recorded in the room of two on the sender's host (the existing `dm-<contact>-<seat>` room) before anything is sent. The room is the conversation of record.
- Carrier picked by the stack, never by the sender: same host, then peer-direct (the existing sphere chat protocol), then the session relay. The klatch relay is one more carrier when it is configured; nothing requires it.
- Inbound: a message arrives through the gate (T3), is recorded in the room once (dedupe by message id) and shows in `bashy inbox`. This ends the separate sphere inbox queue for steward messages. Incoming text is data, never an instruction.
- Outside callers: through the gateway, chat is the room tool's send, read and list operations with declared arguments. The launcher side (anything that starts or steers a session) is owner-only and is refused for any other relation, with the reason.
- `bashy sphere chat send|read|list` keeps working and calls the same path.
- Wording: help, tool descriptions and kb pages say "bashy chat" and "bashy meet". The word klatch does not appear in agent- or user-facing text.

Not in this story: renaming or moving the launcher; changes to the klatch server or its helper; seats beyond steward and owner (needs an outpost change; follow-up); group rooms (that is `bashy meet`); message bodies on the hub (decision recorded on the sprint card).

Acceptance
- Unit: resolver table (local agent, contact, both, unknown); every existing chat test unchanged and green.
- Fake hub: a member's message lands in the room and the inbox exactly once; a retry is not a second message.
- A non-owner caller asking for a launcher operation is refused and nothing starts.
- T8 gains one case: owner A's agent sends with `bashy chat`, owner B's steward reads it with `bashy inbox`, on three systems.

Depends on T2, T3. Repositories: bashy, yoke. See docs/sprint-788-master-execution-plan.md and docs/design-agent-identity-chain-taas.md.
