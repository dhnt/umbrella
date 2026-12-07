---
id: d4fdb71103d7
kind: bug
title: contacts sync leaves the book empty without saying why
seq: 3778
status: todo
priority: p1
labels:
    - chat
created: 2026-12-06T21:14:38.698461Z
---

Found in Sprint 795 T1. When the credential cannot list members, or a member has no card for the viewer's circle, contacts sync exits 0 and the book is empty. Expected: a non-zero exit or a warning naming the cause and the fix (which scope is needed; which member has no card and the command that adds one).
