---
id: 507ce19c9df3
kind: task
title: 'Steward seat claim: a confirmation path a person can answer away from the terminal'
seq: 3665
status: todo
priority: p2
created: 2026-12-05T07:22:27.489572Z
---

Follow-up from Sprint 794 (director's ruling 2026-12-05). Seating a steward needs the person's confirmation at a terminal today, which is a step an unattended circle cannot take. Design question (kept with the private design question already with the owner): a confirmation that goes through the approval path so the person can answer it away from the terminal, without letting an agent confirm a seat claim for the person. Not a change for Sprint 794.

## Sprint 794 R3 finding, 2026-12-05: an agent route for steward authorize

Steward authorize (linking a seat to its host) is a human-only command; the
starter gate passes it only through a fake verifier in Go test code. A test
or rehearsal driven by bashy verbs has no agent route, against the rule that a
test never waits for a person. Wanted: an authorize decision an agent in the
chain of command can give for the person in tests (and the path a person can
answer away from the terminal, as above). Identity/authorisation surface:
needs the independent read before release.
