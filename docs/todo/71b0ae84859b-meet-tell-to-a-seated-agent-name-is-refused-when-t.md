---
id: 71b0ae84859b
kind: bug
title: meet tell --to a seated agent name is refused when that name has live instances elsewhere on the host
seq: 3728
status: todo
priority: p0
labels:
    - meet
    - chat
created: 2026-12-05T21:17:02.820816Z
sprint: 795
sprint_id: 5e960a5b-3a65-51be-be6f-12329464a109
sprint_title: Shape button to the director, shown on Riverside Bikes
---

Cause (yoke pkg/meet/recipient.go resolveSeatTarget): the addressee is resolved through the host-wide instance registry (bus.ResolveRecipient) before the room roster is consulted. A seated binding name with one live instance elsewhere resolves to that instance's UUID and is refused as not seated ([recipient-not-in-circle] ... has no seat in room); a name with several live instances is refused as ambiguous. Reproduction: on a host where codex-gpt6.2-sol has a live instance, bashy meet open --topic T --participant codex-gpt6.2-sol --participant claude-opus5.5 --owner claude-fable5.2 --secretary "" </dev/null; then bashy meet tell ROOM --to codex-gpt6.2-sol hello -> refused. Effect: on a busy host seats in a meet room cannot hand work to each other by name, so meet dispatch never wakes the next seat. Expected: a name that is a participant of the room resolves to that seat first. Seen 2026-12-05, bashy 60dfe6a, Sprint 795 Riverside Bikes multi-vendor run.

Fix: in resolveSeatTarget, check the room roster first (participantSeat on the canonical name) and resolve through the host-wide registry only for a name that is not seated.
