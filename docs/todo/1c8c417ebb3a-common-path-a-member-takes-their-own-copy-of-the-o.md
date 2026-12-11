---
id: 1c8c417ebb3a
kind: feature
title: 'Common path: a member takes their own copy of the owner''s app, runs it and shapes it for themselves, with the owner''s data, in one step done by their agent (clone and run; pull behind the scenes)'
seq: 4097
status: todo
priority: p1
created: 2026-12-11T17:06:00.237959Z
sprint: 840
sprint_id: 42ec1208-34cc-56ef-b213-4955c13dc4f0
sprint_title: 'Team shaping across vendors: the typical team (A owner, B and C members, one vendor each) group-shapes one starter app, row by row'
---

Owner direction, 2026-12-11 (shapeware plan R9, docs/plan-shapeware-facets-surfaces-runtime.md). Most users of a shared app only take a copy and use it, as most users of a hosted git repository only clone and run. For the initial release, using the owner's app must be frictionless. Behind the scenes the machinery is the pull request process, all done by agents: the person never fetches, merges or resolves anything, and answers only go or no-go.

What ships at Sprint 837 is the other path: a member's wish runs on the owner's host and waits on the owner's approval line. No member has a copy of their own.

## Scope (smallest that works)

1. Take a copy. A member of the owner's group asks their own agent for the owner's app by name. The agent copies the app (source and view, not the data) to the member's outpost and registers it there. One request, no further question to the person. A non-member is refused with the cause and the fix.
2. Run it. The member's copy answers every operation with the owner's shared data, read and written through the owner's app operations over the existing member route. No data is copied.
3. Shape it for yourself. The member shapes their copy with the existing wish, verify, preview, approve and undo. The member approves their own change. The owner's copy, the other members' copies and the shared data are unchanged, and nothing goes to the owner's approval line.
4. Pull, behind the scenes. When the owner's copy has a new version, the member's agent takes it into the member's copy: unchanged copy, it moves to the new version; changed copy, the member's changes are reapplied and verified, and the copy moves only if verification passes. Otherwise the copy stays on its working version and the member is told the cause and the fix. Never a broken copy, never a silent drop of the member's change.
5. A copy can be checked against the owner's data operations: if the owner's new version changes an operation the copy uses, step 4 says so.

Out of scope: promoting a member's change to the owner (the rare case; its own later story, and the existing request route stays as is); a guest with no outpost (request only, already shipped); any hosted change beyond what the directory already answers.

## Reuse first (inspect before building; findings go on this story)

- create an app from a starter, with the owner's app in the starter's place;
- git for source: confirm that the shape store keeps each app's source as a repository a member's outpost can fetch from through the existing member route (stated in R9, checked only lightly);
- the existing verify and slot store for the member's copy;
- the existing group membership check for who may take a copy.
No new verb unless an existing one cannot carry the step. If the inspection shows a step needs a new wire message or a hosted change, that finding goes to the owner before any build.

## Acceptance

Gate host, fakes only, two outposts, owner on one vendor's agent stub and member on another's, the app a shipped starter created by the owner. Named rows in tests/hosted-starters-e2e: take a copy (one request); run it with the owner's data; shape it locally (owner's copy and data unchanged, nothing on the owner's queue); pull into an unchanged copy; pull into a changed copy; pull refused with cause and fix when verification fails; non-member refused. Every operation also answers as JSON over the CLI. Each red row gets a root cause before any fix.

## Owner note, 2026-12-11: automated

The whole flow should be and can be automated. Taking a copy, keeping it current and, later, promotion run with no step by a person: the member's agent pulls when the owner's copy has a new version, without being asked, and a test finishes with no person present. A person is asked only go or no-go, and only where consent is theirs to give. Added row for the acceptance: after the owner's copy gets a new version, the member's copy is current (or refused with the cause and the fix) with no request from the member.

## Owner decision, 2026-12-11: git as is

For now the workflow uses git as is: git manages version changes and upstream sync. No second mechanism.

Inspection finding, same day (yoke pkg/shape, read at source, nothing run): an app's source is already a git repository and a candidate is a commit. The service already has Incoming and Pull (what the upstream has that this copy lacks, and taking it), Outgoing and Push (verified local changes not yet upstream, with an optional pull request), and PullSource and PushPatch for a caller on another host. So this story is mostly wiring and automation: the member's copy gets the owner's copy as its git upstream over the existing member route, and the member's agent runs take, pull and verify without being asked. Still to confirm before any build: that Pull reapplies local changes and re-verifies as step 4 requires; that the member route can serve the owner's repository to a member's outpost; and how the copy's operations reach the owner's data.
