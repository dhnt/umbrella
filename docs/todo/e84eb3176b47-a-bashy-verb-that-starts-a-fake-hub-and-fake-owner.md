---
id: e84eb3176b47
kind: feature
title: A bashy verb that starts a fake hub and fake owners for tests
seq: 3678
status: todo
priority: p2
labels:
    - test
created: 2026-12-05T11:30:00.650155Z
---

Sprint 794 R3 finding (2026-12-05): the starter gate's fake hub and owners (cloudboxfake New/AddOwner/SeedProfile) are Go test helpers only, so a recipe or rehearsal driven by bashy verbs cannot create fake accounts. Wanted: a shipped test-only verb (or dag step) that starts the fake hub and seeds owners, for Bash#-driven rehearsals. Public wire contract only.
