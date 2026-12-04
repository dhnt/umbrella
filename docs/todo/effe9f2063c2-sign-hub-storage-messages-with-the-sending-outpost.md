---
id: effe9f2063c2
kind: feature
title: Sign hub storage messages with the sending outpost's identity and verify on intake
seq: 3615
status: todo
priority: p1
labels:
    - comms
    - security
created: 2026-12-04T23:13:01.769345Z
---

Follow-up to Sprint 789 (security review with the owner, 2026-12-04). Message files in hub storage are unsigned. A member with write access to a store, or a modified client, can post a file that names another member of the same room as sender; the intake check only proves the named sender is seated, not that they wrote it. A forced push can also rewrite or delete history in the store. Wanted: each message carries a signature made with the sending outpost's identity; intake verifies it against the sender's known key and refuses, loudly and with the cause, a file that fails. Decide first which existing key is used (no new key per agent). Also consider refusing non-fast-forward history on pull. Acceptance: a forged file naming another member is refused on intake and reported to the room's owner; a valid message still shows once. See docs/sprint-789-master-execution-plan.md, 'What a modified client can do'.
