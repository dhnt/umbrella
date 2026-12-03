---
id: f9b2b45e754f
kind: task
title: 'Hosted release train v0.18.88 contents and live checklist: Sprints 767, 772, 778 and 740 hosted changes on dev since v0.18.87 (security fix first); Sprint 777 in 66dc8fe6'
seq: 3494
status: done
priority: p0
labels:
    - release-train
created: 2026-12-03T16:22:11.110749Z
assignee: claude-opus5.5
sprint: 779
sprint_id: 0d57f46c-8e6a-5398-85a0-2ca1fdb75012
sprint_title: 'Share apps part 2a: production check of members who reach built-ins only through another app''s grant (release prerequisite)'
closed: 2026-12-03T21:56:17.052549Z
closed_by: claude-opus5.5
---

Consolidated release-train contents (conductor claude-opus5.5, 2026-12-03, operator: "reconcile/consolidate and file all of them in 779"). Reconciled from hosted dev v0.18.87..dev (origin/dev 2486952 at filing) by story; every hosted change merged to dev since the last release is listed here or in 66dc8fe6 (Sprint 777). Each item is merged to dev and verified on the gate host by its sprint, NOT live. Gaps found: Sprints 767, 772 and 778 ended without filing a train item (778 ended after this sprint existed; 767 and 772 before).

Contents by story (hosted dev commits):
1. Sprint 778 / 5c8abd0e7576 + follow-up (security, ship first): host self-grant reads bound to the paired host identity (3be2d4e) and legacy host token names bound to the host's owner (7180ab1). Production stays exposed until this train ships.
2. Sprint 778 / 88bfcf6108ea share apps part 2b (c821e80): suites without a '*' host (new '*' suite writes refused, legacy rows stay effective), app-first console, every share row shows its source with revoke/manage links. Outpost side is on outpost main 7ce984a (ships with the public release).
3. Sprint 767 / 411bf7cbd191 V16 anti-framing (7f64fa2, 9ed3992, dea8f25, b6bb79d): frame-ancestors on every response; none for sign-in/consent; shaping-mode exceptions for a developer id's registered origins.
4. Sprint 767 gateway: dce5e16afa36 V8 typed shape reply preserved on replay (8577678 + fleet-leg tests); 2258b42a1283 typed call to an older host settles instead of queuing forever (d9d6614); b5400669fe95 V14 room_brief and shape_handoff forwarded to the hosting outpost (0b2df4d); ed458cabd7f8 V12 fleet legs (tests only).
5. Sprint 767 / 96a726bcab59 V13 follow-up: landing install badges and OAuth install routes (1b9743c).
6. Sprint 772 / 64ab26cd9e7e shaping-only MCP profile at /mcp/shape (73d2497).
7. Sprint 740 / 9f1df0f63224 (hosted H1) usage ledger: POST /api/v1/usage/reports, GET /api/v1/usage/ledger (dhnt-usage-v1, scopes usage:write/usage:read), append-only table. SCHEMA CHANGE: run the -migrate image first; rollback needs migrate --allow-downgrade. Owner 2026-12-03: ALL of Sprint 740 ships in this train; the freeze waits for 740 G4 (no cutoff). H1's Linux-only server package tests run on the gate host before the freeze (S740 verification).
8. Sprint 777 (contact card, chat ticket): see 66dc8fe6; niwota.info DNS/domain is a prerequisite there.
Not features (no live check): release-gate approvals of bashy rc.43-rc.45 candidates, release skill notes, test fix 09335e2 (resetDB clears satellite_host_indices), todo records (8e6df1e, 34ccbd4, 8943883). Already live in v0.18.87: share apps part 1, K9c, Sprint 768 Gemini callback.

Pre-release gate (once, on the frozen dev commit, gate host): deploy gate (full container suite incl. the Linux-only server package for item 7) + release e2e E2E_AFFECTED=v0.18.87..candidate + E2E_SCENARIO=gateway-mvp; compare by test name with v0.18.87; carry pre-existing failures by name (UI 54bc2222; release e2e known BLOCKED door-by-member, llm-door; intermittent multi-attach as recorded in v0.18.87).

Live checklist (after deploy):
- [1] a token named after another owner's host cannot read that host's grant copy (refused); the owner's own paired host still reads it.
- [2] the console shows shares from apps and built-ins with source and revoke links; a new suite share with '*' is refused.
- [3] a sign-in page answers frame-ancestors 'none', an ordinary page 'self'; a registered developer origin can frame a shaping page.
- [4] gateway-mvp checks green on production through a real assistant (owner); V12 owner run follows the train (Sprint 767 acceptance).
- [5] the landing page shows the install badges; one install route opens its vendor flow.
- [6] /mcp/shape tools/list for a scoped token = exactly the 11 kept tools; an excluded tool is refused; /mcp unchanged.
- [7] /api/v1/usage/ledger without a token = 401; with an owner usage:read token = 200 schema dhnt-usage-ledger-v1; a report for a host the account does not own = 403.
- /version shows the new tag; /health 200; satellites follow.

Prerequisites before GO: the owner's decision on 03719a8a (see its 2026-12-03 reconcile note); 66dc8fe6 DNS/domain readiness.
Owner: release conductor with the owner, at the train; no worker. Closes when every checklist row passes or is recorded with its cause.


Owner 2026-12-03: bashy rc.46 ships in this train (story in this sprint); 03719a8a closed by the owner. Order at the train: freeze (after Sprint 740) → hosted gate and bashy gates in parallel on the gate host → bashy rc.46 -dev build + QA → hosted release gate approves rc.46 → owner GO (one form) → hosted deploy (migrate first) → promote rc.46 → live checklists (this story, 66dc8fe6).
