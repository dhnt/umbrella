---
id: b8387fa71695
kind: requirement
title: 'Shapeware specs carry data/view separation: starter bar, starter contracts, shape lint, and the personal-view state'
seq: 4068
status: todo
priority: p1
labels:
    - shapeware
    - spec
created: 2026-12-11T07:43:03.024507Z
sprint: 828
sprint_id: 3366e1e5-b8be-5994-b795-63e20d3879c4
sprint_title: 'Shapeware: one shape state for people and agents (facet, surface, button)'
---

Owner requirement, 2026-12-10: data and view are separate, or separable, so only data travels across vendors, team members and outposts, and each member shapes their own view. "data/view separation should be in the shapeware specs."

The source text is R8 of docs/plan-shapeware-facets-surfaces-runtime.md (umbrella). This story carries it into the three places builders and judges read:

1. The starter bar, kb page create-a-shapeable-app-from-a-brief (bashy kb/defaults): one bar item, "Data and view are separate", saying: every operation yields data (items 6, 7 and 17 already say most of it); what crosses hosts, the gateway and vendors is data, never a rendered page; a member's personal view shape changes nobody else's view and needs no approval; a change to shared data or behaviour goes to the owner's approval line. (This item is being added now in Sprint 837; check it is there, do not duplicate it.)
2. Each starter's spec/CONTRACT.md (artisan, professional, storefront, household, club, and today): assertions that (a) every operation the pages offer answers as JSON from the CLI verb with no HTML in the output, and (b) the agent document and /today.json carry no markup.
3. `bashy shape lint`: a rule that flags an app whose manifest or contract declares an operation reachable only through a page, and an MCP tool result that carries rendered markup where structured data is expected.

Also for this epic: the shape-state document (story A1) reports for the caller whether a personal view shape is available on this app, since "each member shapes their own view" depends on it. If per-member personal view shaping of an owner's shared app does not exist yet (it ships for visitors of owner-enabled sites), say so in the state as unavailable with the cause, and file the gap.

Acceptance: the four R8 checks run in the hosted-starters e2e for at least one starter and pass or are recorded red with a root cause; conform contracts of all six starters carry the assertions and pass on the test host; shape lint has the rule with a test per case.

## Owner direction, 2026-12-11: fork and upstream

The plan now carries R9 (docs/plan-shapeware-facets-surfaces-runtime.md): every user's copy of an app is a fork on their own outpost and the owner's copy is the upstream, as with a hosted git repository (fork, run, pull request, pull). To a member the upstream is the initial app and a backend service of data. Two loops are kept apart: the fork loop (shape locally, promote, pull) and the request loop (no outpost: request to the owner). The specs this story edits state R9 beside R8, with the reuse table, and add no new workflow. What ships at Sprint 837 is the request loop; the fork loop's smallest first step is named in R9 and is a separate story to plan, not part of this one.
