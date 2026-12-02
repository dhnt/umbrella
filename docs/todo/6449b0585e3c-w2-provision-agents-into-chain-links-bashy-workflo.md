---
id: 6449b0585e3c
kind: task
title: 'W2 Provision agents into chain links: bashy workflow link NAME ROLE AGENT / unlink / chain NAME (thin verbs over bashy agent add/rm and the owner''s workflow copy); the actor default is the admin, else the owner; registering or changing credentials stays the owner''s decision. Unit tests.'
seq: 3468
status: done
priority: p1
created: 2026-12-02T21:03:40.462591Z
assignee: muse-wonder
sprint: 773
sprint_id: e6c1073f-dfbd-51db-a602-da637e7f0b14
sprint_title: 'Chain of command and starter workflows: the unattended loop (runner, link provisioning, default triage and research experts)'
closed: 2026-12-02T22:11:31.163352Z
closed_by: claude-opus5.5-s773
---

## Scope (conductor, 2026-12-02; owner directive #2 on Sprint 773)

Solo to team is an invite, not a new workflow. On the owner's copy (`$BASHY_HOME/workflows/NAME.yaml`; `init` it
first if missing):

- `bashy workflow link NAME ROLE WHO` puts WHO into ROLE's link. WHO is a registered agent (checked with
  `bashy agent show`) or `person:ID` for a person (an admin, a contractor, a co-owner). Several holders per role are
  allowed. Co-owners: any one decides.
- `bashy workflow unlink NAME ROLE WHO` removes WHO. A role left empty falls back to `owner` (solo), so no step is
  ever orphaned.
- `bashy workflow chain NAME` prints role → holders, in link order, plus the point of contact (admin if present,
  else owner).
- A link to an agent removed with `bashy agent rm` reads as missing in `chain`; W1 then escalates instead of
  delegating.
- Registering or changing credentials stays the owner's decision. These verbs never touch secrets.

Edit the YAML through the existing lens round-trip (no new parser dependency). Unit tests: solo `chain` shows owner
everywhere; link admin and contractor; unlink returns to owner; an unknown agent is refused; idempotent re-link.

Rules: examples/ only, no core change. W1 (a693acfb) edits the same file in parallel: keep the change to new `case`
arms plus helpers, and rebase onto W1 if it lands first. Branch from bashy origin/main (public https). Targeted tests
only. Trailers: `Sprint: #773`, `Story: #3468`, `Story-ID: 6449b0585e3c`, `Agent: <you>`.
