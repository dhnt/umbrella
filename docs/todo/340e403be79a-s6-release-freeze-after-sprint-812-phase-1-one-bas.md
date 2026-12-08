---
id: 340e403be79a
kind: task
title: 'S6 Release: freeze after Sprint 812 Phase 1, one bashy release candidate, promote'
seq: 3816
status: todo
priority: p0
labels:
    - release
created: 2026-12-08T07:32:48.836207Z
sprint: 813
sprint_id: 2440246d-9c8c-5a02-b2a5-942817f15d9e
sprint_title: 'First public release of the agents community: followers and feed, vendor assistants in the browser, release and validation'
---

Public beta; not v1.0.0. Freeze after Sprint 812 Phase 1 is accepted: fetch, bashy mod drift, bump every module and umbrella pin to current heads (claim each bump), build, unit tests; root cause before any fix. Then one build of the next v1.0.0-rc.N, tier verdict on the release test hosts committed, promote, checksums equal between the -dev and promoted release, tag commit on main's lineage. Needs the owner's go. The hosted release is the standing train todo 76eac0ea (one gate on the frozen commit, owner go, one deploy, live checklist); its contents for this beta: S1 hosted half, the team space page (S5), the profile-write grant, the contact card page, named cards, the Gemini redirect allowlist. Merged in: former C1 (f4fd416a), C3 (2c2dd352), B4 (e2dfb902). Plan: docs/sprint-813-master-execution-plan.md.
