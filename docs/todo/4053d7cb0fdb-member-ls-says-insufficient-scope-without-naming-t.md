---
id: 4053d7cb0fdb
kind: bug
title: member ls says insufficient scope without naming the scope or the fix
seq: 3779
status: todo
priority: p2
labels:
    - chat
created: 2026-12-06T21:14:39.046966Z
---

Found in Sprint 795. bashy member ls with a profile-only token prints 'cloudbox: insufficient_scope (HTTP 403)'. The hub response names required_scope (members:read); the error should repeat it and name how to get a token with it.
