---
id: 0f5515a680c8
kind: bug
title: 'profile visibility: ''could not open or look up the owner approval'' names no cause or fix'
seq: 3724
status: todo
priority: p2
labels:
    - profile
created: 2026-12-05T20:30:10.673294Z
---

Seen 2026-12-05 on the dev box: bashy profile visibility members fails with 'profile: could not open or look up the owner approval' (yoke pkg/social/write_grant.go openProfileGrant). The hub error from POST /api/v1/tokens {grant: request, scope: profile:write} is dropped, so the caller cannot tell a missing scope from a network or hub refusal, and no next step is named (errors rule: cause and fix). Fix: include the hub status and its error code, and name the next step (approve in the console, or the missing pairing scope).
