---
id: c96588e353ed
kind: bug
title: outpost satellite attach host_exists conflict does not say how to fix
seq: 3784
status: todo
priority: p2
labels:
    - chat
created: 2026-12-06T21:14:40.858046Z
---

Found in Sprint 795. Attaching a host whose name another account owns returns 409 host_exists with no next step. Name the cause (the name belongs to another account) and the fix (rename this host, or the owning account releases the name).
