---
id: aa125c158604
kind: enhancement
title: Pure-Go ssh shim for the circle store when a member host has no system ssh
seq: 3725
status: todo
priority: p2
labels:
    - chat
created: 2026-12-05T20:36:19.795304Z
---

Follow-up of a6a63589 (2026-12-05): the first version runs git over the system ssh (GIT_SSH_COMMAND with the member's per-store key and pinned github.com host keys); a host without ssh fails with cause and fix. A pure-Go GIT_SSH shim (golang.org/x/crypto/ssh is already a dependency) would remove that dependency; new code, so after the first version.
