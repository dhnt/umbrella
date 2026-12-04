---
id: effe9f2063c2
kind: feature
title: Group and room-of-two access by encryption in the circle's one repository, with message signing
seq: 3615
status: todo
priority: p1
labels:
    - comms
    - security
created: 2026-12-04T23:13:01.769345Z
---

Follow-up to Sprint 789 (security review with the owner, 2026-12-04). Message files in hub storage are unsigned. A member with write access to a store, or a modified client, can post a file that names another member of the same room as sender; the intake check only proves the named sender is seated, not that they wrote it. A forced push can also rewrite or delete history in the store. Wanted: each message carries a signature made with the sending outpost's identity; intake verifies it against the sender's known key and refuses, loudly and with the cause, a file that fails. Decide first which existing key is used (no new key per agent). Also consider refusing non-fast-forward history on pull. Acceptance: a forged file naming another member is refused on intake and reported to the room's owner; a valid message still shows once. See docs/sprint-789-master-execution-plan.md, 'What a modified client can do'.

## Widened, 2026-12-04 (owner): access by encryption, with signing, as a follow-up sprint

Owner decision: one repository per circle with per-group encryption, filed as a follow-up; Sprint 789 ships with a circle sharing all its messages. Why not a repository per group: Git hosting grants per repository only, so rooms of two alone would need one repository per contact and every membership change would be a provider call.

Wanted:
- The circle stays the hard boundary by the provider's share list on its one repository. The group, team or room of two is the access scope by who holds its key.
- Each group has a key, wrapped to each member outpost's existing identity key (every outpost already has a persistent ed25519 identity used by the peer-direct mesh; no new key per agent). Granting access is committing a wrapped key; no provider call.
- Messages are encrypted to the group and signed by the sending outpost; intake decrypts, verifies and refuses a file that fails, loudly with the cause.
- A room of two is private by default: a group of two keys.
- Removing a member makes a new key for later messages.
- Room names and member lists are encrypted too; what stays visible to the circle is that a room exists, who posted when, and sizes.
- Standard primitives only.

Check first: that a member's host can look up another member outpost's public key through the public wire today. Also plan: a host that loses its key; refusing rewritten history on pull.

Needs its own sprint and plan.
