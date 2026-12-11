---
id: 1c8c417ebb3a
kind: feature
title: 'Common path: a member takes their own copy of the owner''s app, runs it and shapes it for themselves, with the owner''s data, in one step done by their agent (clone and run; pull behind the scenes)'
seq: 4097
status: done
priority: p1
created: 2026-12-11T17:06:00.237959Z
assignee: claude-opus5.5-s840
sprint: 840
sprint_id: 42ec1208-34cc-56ef-b213-4955c13dc4f0
sprint_title: 'Team shaping across vendors: the typical team (A owner, B and C members, one vendor each) group-shapes one starter app, row by row'
closed: 2026-12-11T20:46:38.784575Z
closed_by: claude-opus5.5-s840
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

## Inspection findings, Sprint 840 conductor, 2026-12-11 (read at source, nothing run)

a) Pull does not reapply or re-verify. `Service.Pull` (yoke pkg/shape/promotion.go) accepts only `refs/heads/shape-submit/*` and tags, refuses the upstream default branch, and checks the fetched commit out into a temporary directory. The CLI passes that path to `wish --from`, which goes to `Service.Import`. Import copies the whole tree over the active base as one candidate, so a changed copy loses the member's changes. Verify runs only through the normal candidate path. Missing: a three-way reapply of the copy's local commits onto the new upstream version, an automatic verify, and "stay on the working version, with the cause and the fix" when verify fails. All of this is yoke code; no wire change.

b) Partly. The existing `shape_pull` site MCP tool (`PullSource`, transfer.go) is already reachable by a member with shape scope through the owner's outpost app proxy. Membership is checked on the owner's outpost (outpost grants.go, apps.go; mcp_site.go). It returns a snapshot of the active version's files (8 MiB cap), not git history. Lineage is still possible with git as is: the member's copy keeps each fetched snapshot as a commit on an upstream branch (the vendor-branch pattern), and the previous snapshot is the merge base. `bashy app add --source DIR` currently runs a fresh `git init` with unrelated history, so take-a-copy must create that branch itself. The member-side client accepts only `offer-NAME` app URLs (yoke pkg/fleet/satellite_exchange.go, ParseSatelliteAppBase) and needs widening to `/matrix/h/HOST/app/APP`. No new wire message. Hosted side: the route is the same one a member's wish to the owner's site MCP already uses; the hub's handling of it was not read (private).

c) Partly. Every shipped starter declares `"data":"app"` in shaped.json, so the owner's console serves the app from the owner's data directory to every caller (yoke pkg/webconsole/shaped.go, appData). A member's HTTP requests through the owner's app route therefore already reach the shared data. However, each starter's server renders its HTML pages from its local `$DATA` directory (club cmd/server: GET /, /organizer) and also exposes the JSON operations (/api/{kind}, /club.json, /today.json). A copy running on the member's outpost would render from the member's own, empty `$DATA`. Reaching the owner's data from a local copy needs a data contract that does not exist today: either the copy's server reads and writes through the owner's JSON operations (a starter and console change across all six starters), or the copy's view is rendered on the client from the owner's operations. This is a design decision about the starter contract, taken to the owner before any build.

## Owner decision, 2026-12-11 (asked by the Sprint 840 conductor)

Club first. The console starts a copy's server with the owner's app route; the copy reads and writes the shared data through the owner's JSON operations over the member route. Built for club in Sprint 840 (the team scenario's app); the other five starters follow in a later story.

## Owner direction, 2026-12-11: data control per app

Where a copy's data comes from is the app's choice, declared in the app's manifest (shaped.json), not one rule for all apps. A shop always uses the original site's data; a personal finance app keeps the member's own data and pulls only the app; some apps merge both. Modes (shapeware plan R9 item 9):
- `upstream`: every data operation goes to the owner's app over the member route; nothing is copied (club, shop, team board).
- `own`: the copy keeps its own data on the member's outpost; only source and view come from the owner (personal finance, diary).
- `merge`: reads combine the owner's shared data with the member's own; writes to shared records go to the owner, writes to own records stay local.
The owner's data is never copied to a member's outpost. A member's shaping cannot change the mode; a pull that changes it says so (step 5).

Sprint 840 builds the declaration with `upstream` for club and `own` as a mode a copy can declare (it is the local `$DATA`, as today), with a row each. `merge` is declared and refused with its cause and fix until a later story builds it.

## Build and gate record, Sprint 840 (gate host, fakes)

Built: yoke run 93 (take a copy, pull with reapply and verify, automatic; c7d72d96 lineage), run 94 (per-app data control: upstream relay, own, merge refused), bashy run 153 (club upstream data mode), run 155 (`bashy shape pull APP` for a copy; copy rows in tests/hosted-starters-e2e), club declares `copy.data: upstream` with the pin cascade (bashy 7bf57872). Yoke unit tests green on the gate host at each step (pkg/shape/..., pkg/fleet, pkg/webconsole).

Candidate 4 (/srv/s840/cand4): every copy row RED from copy/1-take: B's `bashy app add ... --source http://127.0.0.1:PORT/app/created-club` reached shape_pull as "caller anonymous". Root cause: the outpost honours X-Periscope-User only on hub ingress, recognised by X-Forwarded-Prefix; the loopback (fake-hub) form of the owner-app route sent the identity without the prefix, so the outpost treated it as a local loopback hit and stamped no identity. Product defect in yoke pkg/fleet (test-route path only; the https member-credential path is unaffected). Fixed in yoke 1870a683 (the loopback route sends X-Forwarded-Prefix /app/APP with the identity, as the hub and the e2e stubs do); cascaded (ycode c447a17a, bashy ebf27fd1); candidate 6 gating.

## Closed, Sprint 840 (2026-12-11)

Evidence (one record, frozen candidate): gate host /srv/s840/cand10, fakes only; bashy 7830c0ca, yoke 973e5fbd, ycode 69dd1aaf, outpost 65c2d9d1 (all on origin main). Runner rc=0 'PASS hosted starters across vendors' (1070 s); six-starter table ROW PASS=29, NOT_APPLICABLE=2, other=0; unit lanes green on the same candidate (gateway incl. phone-guest tests, autonomy and preview, club incl. CLI against the candidate binary); yoke pkg/shape/..., pkg/fleet, pkg/webconsole green at 973e5fbd; outpost internal/agent grant and site MCP tests green at 65c2d9d1.
Rows: copy/1-take PASS (one bashy app add by B's codex registers the copy; an outsider is refused with the access cause and the invitation fix, yoke 973e5fbd); copy/2-run-owner-data PASS (owner's event in B's copy, B's RSVP written to A's data through the relay, B's own data empty); copy/3-shape-local PASS (= team/8); copy/4-pull-unchanged PASS (moved); copy/5-pull-reapplied PASS (B's change reapplied on A's new version and verified); copy/6-pull-refused REFUSED as designed (conflict: cause, files and the reconcile fix; B keeps its working version); copy/7-automatic PASS (B's console took A's new version with no request from B). Every operation also answered as JSON over the CLI (bashy shape pull APP --json).
Step 5 (a new upstream version that changes the data mode is reported) is in PullUpstream's data_mode_change, unit-tested; no e2e row changes the mode. Promotion to the owner stays out of scope.
