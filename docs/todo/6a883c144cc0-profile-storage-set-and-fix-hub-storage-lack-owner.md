---
id: 6a883c144cc0
kind: bug
title: profile storage set and fix-hub-storage lack --owner-secret; a profile:write token would have to go on the command line
seq: 3726
status: todo
priority: p1
labels:
    - profile
created: 2026-12-05T20:54:37.222369Z
sprint: 795
sprint_id: 5e960a5b-3a65-51be-be6f-12329464a109
sprint_title: Shape button to the director, shown on Riverside Bikes
---

Found 2026-12-05. Only bashy profile visibility (yoke pkg/social/profile_cmd.go:243) and profile grant (profile_grant_cmd.go:59) take --owner-secret NAME (a bashy secret holding an owner credential). profile storage set / fix-hub-storage take only the global --token (owner Bearer) and --master; an env credential is ignored on a paired host because fleet.ResolveSocialAccount prefers the pairing token when no explicit --token is given. So writing a circle's store link with an owner profile:write token (needed until the hub's profile:write grant route ships with the next train; todo 0f5515a6) would put the token on the command line. Fix: the same --owner-secret option on storage set and fix-hub-storage through the existing ownerProfileClient helper; test that the token reaches no output, log or record; and check every other profile-writing verb the live tests use (profile set, card set/remove/embed, storage set) for the same gap.
