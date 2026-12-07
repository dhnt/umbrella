---
id: 26761774128c
kind: enhancement
title: approve a profile-write grant from a signed-in console
seq: 3781
status: todo
priority: p2
labels:
    - chat
created: 2026-12-06T21:14:39.746916Z
---

Found in Sprint 795. A pending profile:write approval can only be decided with an API bearer; a signed-in console session gets 'Bearer token required', and the request expired while waiting. The Needs-you list should decide it with the session.
