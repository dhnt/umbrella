---
id: 0f5515a680c8
kind: bug
title: 'profile visibility: ''could not open or look up the owner approval'' names no cause or fix'
seq: 3724
status: todo
priority: p1
labels:
    - profile
created: 2026-12-05T20:30:10.673294Z
---

Seen 2026-12-05 on the dev box: bashy profile visibility members fails with 'profile: could not open or look up the owner approval' (yoke pkg/social/write_grant.go openProfileGrant). The hub error from POST /api/v1/tokens {grant: request, scope: profile:write} is dropped, so the caller cannot tell a missing scope from a network or hub refusal, and no next step is named (errors rule: cause and fix). Fix: include the hub status and its error code, and name the next step (approve in the console, or the missing pairing scope).

Evidence (2026-12-05, one diagnostic call, not retried): POST <master>/api/v1/tokens {"grant":"request","scope":"profile:write"} with the dev box's pairing token returns HTTP 400 {"error":"name must be 1-64 chars of [a-z0-9._-] and not start with outpost- or oauth-"}: the hub treats it as an ordinary token creation, so the client's grant-request body does not match the hub's current tokens endpoint and no approval is opened. Raised to p1 (errors rule): surface the hub's status and error, name the next step; and settle the contract (client fix or hub route) for profile:write grants.
