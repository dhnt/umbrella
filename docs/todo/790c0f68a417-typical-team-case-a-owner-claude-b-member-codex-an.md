---
id: 790c0f68a417
kind: test
title: 'Typical team case: A (owner, Claude), B (member, Codex and dots), C (member, agy and Gemini), each on a laptop and a phone, group-shape one starter app from A''s team space'
seq: 4058
status: assigned
priority: p0
labels:
    - shaping
    - release
    - starters
    - team-space
created: 2026-12-11T06:21:47.846204Z
assignee: muse-wonder
sprint: 840
sprint_id: 42ec1208-34cc-56ef-b213-4955c13dc4f0
sprint_title: 'Team shaping across vendors: the typical team (A owner, B and C members, one vendor each) group-shapes one starter app, row by row'
---

Owner scenario, 2026-12-10: the typical team, three people, one vendor each. Each has one laptop with bashy and a paired outpost, and a phone with the same vendor's assistant. A owns the team space (niwota.info/teamspace/A/GROUP); B and C are members of A's group. Can they group-shape the same app?

| Person | Role | Laptop agent | Phone assistant |
|---|---|---|---|
| A | owner: hosts the app, owns the member list, approves | Claude Code | Claude Duet |
| B | member of A's group, shape scope | Codex | dots |
| C | member of A's group, shape scope | agy | Gemini minis |

Owner, same day: Google's Gemini agent and minis with Workspace cover much the same ground inside one vendor; cross-vendor support is bashy's differentiator. So the mixed-vendor rows are the point of this story: a pass with one vendor's stub in every seat does not count.

## State when filed (from records, no fresh run)

- Laptop route: proven with fakes. tests/group-shaping-e2e passes a member's wish through the outpost and the app's site MCP to a candidate the owner approves; Sprint 803 T3 ran three accounts in one room. One member agent stub (Codex) only.
- Phone assistant route: the gateway seat carries chat, room and room card tools. Shaping from the phone assistant needs the app's site MCP URL as a remote connector; no test covers it, and vendor plans differ. The phone browser's wish box (member with edit scope) is the other route.
- Stories filed for the gaps (owner, same day): ee5e0fc3 parallel wishes, b4ca2011 shaping from a phone assistant, and the minis catalog entry.
- Not built or not proven: two people on two outposts shaping one item (b1ad7a71, X2); rebase and re-verify of parallel candidates on approve; a common live view (only the wisher's tab reloads); the hosted /teamspace route on the live site (release-train item of Sprint 803).
- A starter as the shared app also meets d98c51b2 and a6a64fe1 (this sprint, G1).

## Acceptance

One evidence record on the gate host, fakes only, three accounts A, B and C as in the table (vendor stubs named for each tool), the app a shipped starter created by A and linked from A's team space:

1. Setup by the form-a-team-space runbook as written, by an agent, no person present.
2. B files a wish from the laptop through Codex and C through agy; A, through Claude Code, sees each candidate and approves; A, B and C each read the new version. A also shapes the app directly as owner.
3. B and C wish on the same base at the same time: the second is rebased and re-verified, or refused with the cause and the fix. Never a silent overwrite.
4. From the phones: B (dots) and C (minis) each file a wish, and A (Duet) approves one, on the gateway seat: each passes, or is refused with the cause and the fix (the route that works). The record says which, per person.
5. A fourth account outside A's group is refused; with C's scope lowered to edit, C gets the request route.
6. A's laptop offline: B and C get a stated cause, nothing lost.

Each red row gets a root cause before any fix. Rows that stay red are named in the release notes and in the form-a-team-space page as known limits. Reuse tests/group-shaping-e2e and tests/hosted-starters-e2e; no new verifier. Real accounts and live vendor apps are post go-live.

## Owner notes, 2026-12-10 (later)

a) Full shaping needs an outpost: a member (on an outpost) shapes fully; a guest (on a phone) gets limited shaping. That is intended and is what story b4ca2011 delivered (a guest's wish may become a request; a guest's approve is a request on the owner's queue). The phone rows record this as the designed result, not as a known limit.

b) Data and view are separate, or separable: only data travels across vendors, team members and outposts, and each member shapes their own view. Rows added for it:

7. Data without a view: for the shared app, every operation A, B and C use is answered as JSON over the CLI and so over MCP, with no HTML involved, through each person's own vendor stub.
8. Same data, own view: B shapes B's own view of the shared app (a personal shape). C's view and A's view are unchanged, the shared data is unchanged, and no approval by A was needed. A change by B to the shared data or shared behaviour still goes to A's approval line.
9. Nothing rendered travels: what crosses between the three hosts and the gateway in rows 2 to 8 is data (tool results, candidates, requests), never one person's rendered page. The record names what crossed.

If row 8 cannot be done with what ships (per-person view shaping on an owner's shared app), it is recorded red with the cause; it is the designed behaviour, so it is a gap to file, not a row to drop.

## Owner direction, 2026-12-11

Each user has their own copy of the app, on their own outpost; the owner's copy is the upstream. The same workflow holds for bashy and the hosted services, with a different upstream. Shaping is one of two different feedback loops:

a) With an outpost: the member changes their local copy (the member's view), then promotes changes to the upstream, the owner's copy, where the owner approves.
b) Without an outpost or satellite (a member or guest on a phone): request only, to the owner.

What ships today runs a member's wish on the owner's host and produces a candidate there. That is loop (b) reached from a laptop. Loop (a), a local copy shaped first and then promoted, is not built (see b1ad7a71). The rows of this story record what ships: rows 2 to 6 as loop (b), row 8 as the state of loop (a). Designing loop (a) belongs to the shapeware epic, not to this story.

Data boundary (owner, same day): the member's copy carries the app, source and view; the shared data stays with the owner. To a member, the owner's app is two things: the initial app their copy starts from, and a backend service of data. Once a user changes anything, the app has its own lifecycle for that user.

## Sprint 840 run, part 1 (gate host, bashy 983cca28 on 525d4a47, fakes; evidence /srv/s840/team-a)

Six-starter table green (runner rc=0, 682 s, "PASS hosted starters across vendors"). Team rows: team/1-setup PASS; team/2a-wish-B (codex) PASS; team/2b-wish-C (agy) PASS; team/2c-owner-shapes (claude) PASS; team/3-parallel REFUSED with cause and fix (C's candidate is stale after B went live: "another change went live after this candidate was made ... make the same wish again on the live version"; B's change stays live, nothing overwritten); team/5a-outsider PASS (read 403, wish 401); team/5b-edit-scope PASS (C's wish became a request).

Finding on team/5a: the outsider's read refusal is HTTP 403 with an empty body, so no cause and no fix. Root cause (read at source): outpost internal/agent/apps.go, ProxyTo rule 1 (require_login) answered a signed-in caller whom no host grant admits with c.AbortWithStatus(403) and no body. Classified product defect (outpost). Fix: the body names the cause (not admitted to the app on this host) and the fix (ask the owner for an invitation, then `bashy member invitations` and `bashy member accept`). The wish's 401 is the site MCP sign-in challenge (challengeSiteMCP), protocol-correct, unchanged.

## Sprint 840 run, candidate 1 (gate host /srv/s840/cand1: bashy 8aafccd7, yoke 9ee8734e, outpost badeeac8; fakes)

Six-starter table green (65 sub-results PASS or not applicable). Rows: 1, 2a, 2b, 2c PASS; 3 REFUSED with cause and fix; 4-phones PASS by the gateway unit tests on the same candidate (TestGatewayShapeToolsListed, TestGatewayShapeTierAndGate, TestGatewayShapeRouteRules, TestGatewayShapeLedgerNamesClient, TestGatewayMemberShapeListView, TestGatewayMemberApproveFilesOwnerRequest: the designed guest result, a guest's wish may become a request and a guest's approve is a request on the owner's queue); 5a PASS, refusal now names cause and fix (outpost badeeac8); 5b PASS; 9-nothing-rendered PASS (rendered=0).
- team/6 RED, test defect: the row stopped only the owner's console while the app's site MCP process kept answering, so it was not "owner offline"; its nothing-lost check also counted a request filed during the outage. Round 2: stop the whole owner side, compare only what existed before.
- team/7 RED: one product defect, `bashy shape autonomy APP LEVEL --json` printed text (set form ignored --json; fixed, bashy 8c621c75, unit test added); two test defects, MCP JSON-RPC over the streamable-HTTP transport (text/event-stream) counted as non-JSON. Round 2 fixes the classification.
